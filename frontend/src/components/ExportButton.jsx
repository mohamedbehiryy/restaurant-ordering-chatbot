function ExportButton({ onExport }) {
  return (
    <button
      onClick={onExport}
      className="btn btn-outline-primary"
    >
      Export
    </button>
  );
}

export default ExportButton;
