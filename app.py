from flask import Flask, render_template, jsonify
from sniffer import PacketSniffer

app = Flask(__name__)
sniffer = PacketSniffer(max_packets=100)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/packets")
def packets():
    return jsonify(sniffer.get_packets())

@app.post("/api/start")
def start():
    return jsonify(sniffer.start())

@app.post("/api/stop")
def stop():
    return jsonify(sniffer.stop())

@app.post("/api/clear")
def clear():
    sniffer.clear()
    return jsonify({"status": "success", "message": "Packet list cleared"})

@app.get("/api/status")
def status():
    return jsonify({"running": sniffer.running, "count": len(sniffer.get_packets())})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
