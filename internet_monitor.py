import subprocess
import speedtest

def get_real_ping(host="8.8.8.8"):
    try:
        output = subprocess.check_output(["ping", "-c", "3", host], universal_newlines=True)
        lines = output.strip().split("\n")
        avg_ping = lines[-1].split("/")[4]
        return f"{float(avg_ping):.2f} ms"
    except Exception:
        return "N/A"

def check_internet():
    print("Testing connection, please wait...\n")
    
    real_ping = get_real_ping()
    print(f"Ping (Latency) : {real_ping}")
    
    try:
        st = speedtest.Speedtest(secure=True)
        st.get_best_server()
        
        print("Calculating download speed...")
        download_speed = st.download() / 1_000_000
        
        print("Calculating upload speed...")
        upload_speed = st.upload() / 1_000_000
        
        print("\n--- Final Results ---")
        print(f"Ping          : {real_ping}")
        print(f"Download Speed: {download_speed:.2f} Mbps")
        print(f"Upload Speed  : {upload_speed:.2f} Mbps")
    except Exception as e:
        print(f"\nSpeedtest Error: {e}")

if __name__ == "__main__":
    check_internet()
