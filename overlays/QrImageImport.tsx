import { useRef, useState } from "react";
import jsQR from "jsqr";
import { ImagePlus, Loader2, QrCode } from "lucide-react";

type Props = { onDecoded: (value: string) => void };

export function QrImageImport({ onDecoded }: Props) {
  const inputRef = useRef<HTMLInputElement>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");

  const scan = async (file?: File) => {
    if (!file) return;
    setBusy(true);
    setError("");
    try {
      const url = URL.createObjectURL(file);
      const img = new Image();
      img.src = url;
      await new Promise<void>((resolve, reject) => {
        img.onload = () => resolve();
        img.onerror = () => reject(new Error("Не удалось открыть изображение"));
      });
      const canvas = document.createElement("canvas");
      canvas.width = img.naturalWidth;
      canvas.height = img.naturalHeight;
      const ctx = canvas.getContext("2d", { willReadFrequently: true });
      if (!ctx) throw new Error("Не удалось обработать изображение");
      ctx.drawImage(img, 0, 0);
      const pixels = ctx.getImageData(0, 0, canvas.width, canvas.height);
      const result = jsQR(pixels.data, pixels.width, pixels.height, { inversionAttempts: "attemptBoth" });
      URL.revokeObjectURL(url);
      if (!result?.data?.trim()) throw new Error("QR-код не найден. Попробуйте более чёткое изображение.");
      onDecoded(result.data.trim());
    } catch (e) {
      setError(e instanceof Error ? e.message : "Ошибка чтения QR-кода");
    } finally {
      setBusy(false);
      if (inputRef.current) inputRef.current.value = "";
    }
  };

  return (
    <div className="knot-qr-import">
      <input ref={inputRef} type="file" accept="image/*" hidden onChange={(e) => void scan(e.target.files?.[0])} />
      <button type="button" className="k-btn" disabled={busy} onClick={() => inputRef.current?.click()}>
        {busy ? <Loader2 size={16} className="animate-spin" /> : <QrCode size={16} />}
        {busy ? "Читаю QR…" : "Импорт QR-изображения"}
      </button>
      <span className="knot-qr-hint"><ImagePlus size={13} /> Выберите скриншот или фото QR-кода подписки</span>
      {error ? <span className="knot-qr-error" role="status">{error}</span> : null}
    </div>
  );
}
