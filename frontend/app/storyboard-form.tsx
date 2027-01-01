"use client";

import { FormEvent, useState } from "react";

type ApiError = { error?: { code?: string; message?: string } };
type StoryboardResult = { text: string; provider: "stub" | "anthropic" | string };

export default function StoryboardForm() {
  const [busy, setBusy] = useState(false);
  const [result, setResult] = useState<StoryboardResult | null>(null);
  const [error, setError] = useState("");

  async function onSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const data = new FormData(event.currentTarget);
    setBusy(true);
    setError("");
    setResult(null);
    try {
      const response = await fetch("/api/v1/storyboard", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          topic: data.get("topic"),
          language: data.get("language"),
          duration: Number(data.get("duration")),
        }),
      });
      const body = await response.json();
      if (!response.ok) {
        const apiError = body as ApiError;
        if (response.status === 422) {
          throw new Error("Check the topic, language and duration, then try again.");
        }
        if (apiError.error?.code === "provider_not_configured") {
          throw new Error("The selected AI provider is not configured yet.");
        }
        if (apiError.error?.code === "provider_incomplete") {
          throw new Error("The provider returned an incomplete script. Please try again.");
        }
        throw new Error("The script service is temporarily unavailable. Please try again later.");
      }
      setResult(body as StoryboardResult);
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Could not create the script. Please try again.");
    } finally {
      setBusy(false);
    }
  }

  return (
    <form className="form" onSubmit={onSubmit}>
      <label htmlFor="topic">Video topic</label>
      <textarea id="topic" name="topic" rows={3} maxLength={240} required />
      <label htmlFor="language">Language</label>
      <select id="language" name="language">
        <option value="English">English</option>
        <option value="Russian">Русский</option>
        <option value="Azerbaijani">Azərbaycanca</option>
      </select>
      <label htmlFor="duration">Length</label>
      <select id="duration" name="duration" defaultValue="45">
        <option value="30">30 seconds</option>
        <option value="45">45 seconds</option>
        <option value="60">60 seconds</option>
      </select>
      <button type="submit" disabled={busy}>{busy ? "Writing script…" : "Write script"}</button>
      {error && <p role="alert">{error}</p>}
      {result && (
        <section className="result" aria-live="polite">
          <p className="result-mode">{result.provider === "stub" ? "DEMO · SAMPLE OUTPUT" : "AI-GENERATED"}</p>
          <pre>{result.text}</pre>
        </section>
      )}
    </form>
  );
}
