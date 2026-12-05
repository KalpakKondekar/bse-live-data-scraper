from datetime import datetime

from flask import Flask, render_template

from scraper import scrape_bse_gainers

app = Flask(__name__)
last_updated = None


@app.route("/", methods=["GET"])
def index():
    return render_template(
        "index.html",
        records=None,
        error=None,
        last_updated=last_updated,
    )


@app.route("/refresh", methods=["POST"])
def refresh():
    global last_updated

    try:
        records = scrape_bse_gainers()
        last_updated = datetime.now().strftime("%d %b %Y, %I:%M %p")
        return render_template(
            "index.html",
            records=records,
            error=None,
            last_updated=last_updated,
        )
    except Exception as exc:
        app.logger.exception("Failed to refresh BSE market data.")
        return render_template(
            "index.html",
            records=None,
            error=f"Could not refresh BSE data: {exc}",
            last_updated=last_updated,
        )


if __name__ == "__main__":
    app.run(debug=True, port=5000, use_reloader=False)
