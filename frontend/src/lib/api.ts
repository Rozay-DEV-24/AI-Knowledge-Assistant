export async function uploadAndProcess(formData: FormData) {
  console.log("[CHECKPOINT] Sending FormData to backend...");
  const res = await fetch("http://localhost:8000/process", {
    method: "POST",
    body: formData
  });
   console.log("[CHECKPOINT] Backend responded with status", res.status);
  if (!res.ok) throw new Error(await res.text());
  const data = await res.json();
  console.log("[CHECKPOINT] Backend response data:", data);
  return data
}
