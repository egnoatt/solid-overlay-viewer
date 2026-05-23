import SyntheticOverlayViewer from "@/components/SyntheticOverlayViewer";

export default function Home() {
  return (
    <main className="page-shell">
      <header className="topbar">
        <div className="brand">
          <h1>solid-overlay-viewer</h1>
          <p>Synthetic mesh and point-cloud overlay</p>
        </div>
      </header>
      <SyntheticOverlayViewer />
    </main>
  );
}
