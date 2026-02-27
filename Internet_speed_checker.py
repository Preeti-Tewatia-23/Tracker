import speedtest
st = speedtest.Speedtest()
print("Testing Download Speed...")
download_speed = st.download()/1024/1024
print(f"Download Speed: {download_speed:.2f} Mbps")
print("Testing Upload Speed...")
upload_speed = st.upload()/1024/1024
print(f"Upload Speed: {upload_speed:.2f} Mbps")
ping = st.results.ping
print(f"ping: {ping} ms")