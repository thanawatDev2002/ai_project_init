import { useState } from 'react';
import type { FormEvent } from 'react';
import { predict, type PredictResponse } from './api';

const EXPECTED_FEATURES = 30;

export default function App() {
  const [input, setInput] = useState('');
  const [result, setResult] = useState<PredictResponse | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  async function onSubmit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    setError(null);
    setResult(null);

    const features = input
      .split(',')
      .map((s) => s.trim())
      .filter(Boolean)
      .map(Number);

    if (features.length !== EXPECTED_FEATURES || features.some(Number.isNaN)) {
      setError(`Enter ${EXPECTED_FEATURES} comma-separated numbers.`);
      return;
    }

    setLoading(true);
    try {
      setResult(await predict(features));
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Unknown error');
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="container">
      <h1>AI Predictor</h1>
      <p className="muted">Paste {EXPECTED_FEATURES} feature values, separated by commas.</p>

      <form onSubmit={onSubmit}>
        <textarea
          rows={5}
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="0.1, 0.2, 0.3, ..."
        />
        <button type="submit" disabled={loading}>
          {loading ? 'Predicting…' : 'Predict'}
        </button>
      </form>

      {error && <p className="error">{error}</p>}

      {result && (
        <section className="result">
          <p>
            Label: <strong>{result.label}</strong>
          </p>
          <p>Probability: {(result.probability * 100).toFixed(2)}%</p>
          <p className="muted">Model: {result.model}</p>
        </section>
      )}
    </main>
  );
}
