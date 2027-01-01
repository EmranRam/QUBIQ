import Link from "next/link";
import StoryboardForm from "./storyboard-form";

export default function HomePage() {
  return (
    <main className="page">
      <nav className="nav">
        <Link className="brand" href="/">QUBIQ</Link>
        <span className="status">PLATFORM FOUNDATION</span>
      </nav>

      <section className="hero">
        <p className="eyebrow">ONE WORKSPACE · THREE PLATFORMS</p>
        <h1>Make your next idea real.</h1>
        <p className="intro">
          QUBIQ is being built as one creative AI workspace for text, images,
          video, voice, editing, and translation.
        </p>
        <div className="platforms">
          <span>WEB</span><span>iOS</span><span>ANDROID</span>
        </div>
        <StoryboardForm />
      </section>
    </main>
  );
}
