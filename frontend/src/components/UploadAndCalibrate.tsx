import { useRef, useState, useEffect } from "react";

type Point = { x: number; y: number };
type Props = {
  onSubmit: (sport: string, file: File, corners: Point[]) => void;
};

const sports = ["tennis", "padel", "pickleball"] as const;

export default function UploadAndCalibrate({ onSubmit }: Props) {
  const [sport, setSport] = useState<typeof sports[number]>("tennis");
  const [file, setFile] = useState<File | null>(null);
  const [corners, setCorners] = useState<Point[]>([]);
  const [thumbnail, setThumbnail] = useState<string | null>(null);

  // ✅ Robust frame capture without leaking or revoking too early
  useEffect(() => {
    if (!file) {
      setThumbnail(null);
      return;
    }

    const url = URL.createObjectURL(file);
    const v = document.createElement("video");
    v.preload = "metadata";
    v.muted = true; // avoids autoplay restrictions
    v.crossOrigin = "anonymous"; // harmless for blob:, keeps canvas readable
    v.src = url;

    const onLoadedMeta = () => {
      console.log("[CHECKPOINT] loadedmetadata", { duration: v.duration, w: v.videoWidth, h: v.videoHeight });
      // Some encoders have no exact frame at 0; seek just after 0
      try {
        v.currentTime = Math.min(0.01, (isFinite(v.duration) && v.duration > 0) ? v.duration * 0.001 : 0.01);
      } catch (e) {
        // Fallback if immediate seek fails
        v.currentTime = 0;
      }
    };

    const onSeeked = () => {
      console.log("[CHECKPOINT] seeked – capturing poster frame");
      const canvas = document.createElement("canvas");
      canvas.width = v.videoWidth;
      canvas.height = v.videoHeight;
      const ctx = canvas.getContext("2d")!;
      ctx.drawImage(v, 0, 0);
      const dataUrl = canvas.toDataURL("image/png");
      setThumbnail(dataUrl);

      // 🔒 Properly release the video and revoke the blob URL AFTER capture
      try { v.pause(); } catch {}
      // Clearing the src stops the element from issuing further blob fetches
      v.removeAttribute("src");
      v.load();
      URL.revokeObjectURL(url);
      console.log("[CHECKPOINT] blob URL revoked");
    };

    const onError = (e: any) => {
      console.error("[CHECKPOINT] video error", e);
      // Cleanup even on error
      try { v.pause(); } catch {}
      v.removeAttribute("src");
      v.load();
      URL.revokeObjectURL(url);
    };

    v.addEventListener("loadedmetadata", onLoadedMeta, { once: true });
    v.addEventListener("seeked", onSeeked, { once: true });
    v.addEventListener("error", onError, { once: true });

    return () => {
      // Cleanup if the user changes the file quickly
      v.removeEventListener("loadedmetadata", onLoadedMeta);
      v.removeEventListener("seeked", onSeeked);
      v.removeEventListener("error", onError);
      try { v.pause(); } catch {}
      v.removeAttribute("src");
      v.load();
      URL.revokeObjectURL(url);
    };
  }, [file]);

  const onCanvasClick = (e: React.MouseEvent<HTMLCanvasElement>) => {
    const rect = e.currentTarget.getBoundingClientRect();
    const x = e.clientX - rect.left;
    const y = e.clientY - rect.top;
    if (!thumbnail) return;

    const img = new Image();
    img.onload = () => {
      const scaleX = img.width / rect.width;
      const scaleY = img.height / rect.height;
      const nx = x * scaleX, ny = y * scaleY;
      console.log("[CHECKPOINT] corner click (px in video space)", { nx, ny });
      setCorners(cs => [...cs, { x: nx, y: ny }].slice(0, 4));
    };
    img.src = thumbnail; // data: URL, not a blob:
  };

  const reset = () => {
    console.log("[CHECKPOINT] reset corners");
    setCorners([]);
  };

  const submit = () => {
    console.log("[CHECKPOINT] submitting", { sport, file, cornersLen: corners.length });
    if (!file || corners.length !== 4) return;
    onSubmit(sport, file, corners);
  };

  return (
    <div className="max-w-3xl mx-auto p-6 bg-white rounded-2xl shadow">
      <h1 className="text-2xl font-semibold mb-4">Upload & Calibrate</h1>
      <div className="flex gap-4 items-center mb-4">
        <label className="text-sm font-medium">Sport</label>
        <select className="border rounded px-2 py-1" value={sport} onChange={e=>setSport(e.target.value as any)}>
          {sports.map(s => <option key={s}>{s}</option>)}
        </select>
        <input type="file" accept="video/*" onChange={e=>setFile(e.target.files?.[0]||null)} />
      </div>

      {thumbnail && (
        <div>
          <p className="text-sm mb-2">Click the 4 court corners in order: TL → TR → BR → BL</p>
          <div className="relative">
            <canvas
              width={600}
              height={600 * 9/16}
              className="border rounded bg-black/5"
              style={{
                backgroundImage: `url(${thumbnail})`,
                backgroundSize: "contain",
                backgroundRepeat: "no-repeat",
                backgroundPosition: "center"
              }}
              onClick={onCanvasClick}
            />
            <div className="mt-2 text-sm">
              Points: {corners.map((p,i)=>`P${i+1}(${p.x.toFixed(1)},${p.y.toFixed(1)})`).join("  ")}
            </div>
          </div>
          <div className="flex gap-2 mt-3">
            <button className="px-3 py-1 bg-gray-200 rounded" onClick={reset}>Reset</button>
            <button
              className={`px-3 py-1 rounded ${file && corners.length===4?'bg-black text-white':'bg-gray-300'}`}
              onClick={submit}
              disabled={!file || corners.length!==4}
            >
              Process
            </button>
          </div>
        </div>
      )}
    </div>
  );
}
