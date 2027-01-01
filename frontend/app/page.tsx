export default function HomePage() {
  return (
    <main className="page">
      <nav className="nav">
        <a className="brand" href="/">QUBIQ</a>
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
        <p className="note">
          The platform foundation is under development. Creation tools will
          appear here as each module is implemented and tested.
        </p>
      </section>
    </main>
  );
}
