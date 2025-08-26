from flask import Flask, request, redirect
import datetime
import requests

app = Flask(__name__)

def get_ip_info(ip):
    try:
        url = f"http://ip-api.com/json/{ip}"
        response = requests.get(url)
        data = response.json()
        if data["status"] == "success":
            return f"{data['city']}, {data['regionName']}, {data['country']} (lat: {data['lat']}, lon: {data['lon']})"
        else:
            return "Lokasi tidak ditemukan"
    except:
        return "Error mendapatkan lokasi"

@app.route('/')
def track():
    user_agent = request.headers.get('User-Agent')
    ip_address = request.remote_addr
    waktu = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    lokasi = get_ip_info(ip_address)

    log_line = f"[{waktu}] IP: {ip_address}, Lokasi: {lokasi}, User-Agent: {user_agent}\n"
    print(log_line)

    with open("tracking_log.txt", "a", encoding="utf-8") as f:
        f.write(log_line)

    return redirect("https://www.google.com")

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)
