"use client";

import { FormEvent, useState } from "react";

export default function StoryboardForm() {
  const [busy, setBusy] = useState(false);
  const [result, setResult] = useState("");
  const [error, setError] = useState("");

  async function onSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const data = new FormData(event.currentTarget);
    setBusy(true);
    setError("");
    setResult("");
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
      if (!response.ok) throw new Error(body.error?.message);
      setResult(body.text);
    } catch {
      setError("Could not create a script. Check your topic and that the API is running, then try again.");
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
      {result && <pre aria-live="polite">{result}</pre>}
    </form>
  );
}
