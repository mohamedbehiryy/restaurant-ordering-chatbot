function ResetButton({ onReset }) {
  return (
    <button
      onClick={onReset}
      className="btn btn-outline-danger"
    >
      Reset
    </button>
  );
}

export default ResetButton;
