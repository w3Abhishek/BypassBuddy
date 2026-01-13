import sys
from pathlib import Path
from urllib.parse import urlparse

from flask import Flask, jsonify, request

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
	sys.path.insert(0, str(BASE_DIR))

from extractors import ouo


app = Flask(__name__)


def _is_ouo_link(target: str) -> bool:
	try:
		host = urlparse(target).hostname or ""
	except ValueError:
		return False
	host = host.lower().lstrip("www.")
	return host in {"ouo.io", "ouo.press"}


@app.route("/health", methods=["GET"])
def health():
	return jsonify({"status": "ok"})


@app.route("/bypass", methods=["GET", "POST"])
def bypass():
	payload = request.get_json(silent=True) or {}
	target = request.args.get("url") or payload.get("url")

	if not target:
		return jsonify({"error": "missing url"}), 400
	if not _is_ouo_link(target):
		return jsonify({"error": "only ouo.io / ouo.press supported"}), 400

	try:
		resolved = ouo.bypass(target)
	except Exception as exc:  # ouo extractor is brittle; surface as 502
		return jsonify({"error": "bypass failed", "detail": str(exc)}), 502

	if not resolved:
		return jsonify({"error": "no redirect returned"}), 502

	return jsonify({"input": target, "resolved": resolved})


if __name__ == "__main__":
	app.run(host="0.0.0.0", port=8000, debug=True)