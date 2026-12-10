export interface PredictResponse {
  label: number;
  probability: number;
  model: string;
}

export async function predict(features: number[]): Promise<PredictResponse> {
  const res = await fetch('/api/predict', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ features }),
  });
  if (!res.ok) {
    throw new Error(`Request failed (${res.status})`);
  }
  return (await res.json()) as PredictResponse;
}
