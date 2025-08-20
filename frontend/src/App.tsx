import { useState } from "react";
import UploadAndCalibrate from "./components/UploadAndCalibrate";
import ResultsView from "./components/ResultsView";
import { uploadAndProcess } from "./lib/api";

export default function App() {
  const [result, setResult] = useState<any|null>(null);
  const onSubmit = async (sport: string, file: File, corners: {x:number;y:number}[]) => {
    const fd = new FormData();
    fd.append("video", file);
    fd.append("sport", sport);
    fd.append("corners_px_json", JSON.stringify(corners));
    setResult(null);
    const res = await uploadAndProcess(fd);
    setResult(res);
  };
  return (
    <div className="min-h-screen p-6">
      <UploadAndCalibrate onSubmit={onSubmit}/>
      <ResultsView result={result}/>
    </div>
  );
  
}
