from internetspeedtest import SpeedTest
from pprint import pprint



def check_speed() -> dict[str, bool | float | str | None]:
    
    
    try:
        tester = SpeedTest(timeout = 5, secure = True)
        servers = tester.get_servers()

        if not servers:
            raise OSError("Speed test servers unavailable")

        best_server = tester.find_best_server(servers)


        if best_server is None:
            raise OSError("No reachable speed test servers found")

        download_results = tester.download(best_server, duration = 10)

        upload_results = tester.upload(best_server, duration = 10)

        download_speed = download_results[0]

        upload_speed = upload_results[0]

        
        return {
            "Success": True,
            "Download Speed (Mbps)": download_speed,
            "Upload Speed (Mbps)": upload_speed,
            "Message": "Internet speed successfully checked.",
            "Reason": None
        }
    
    except OSError as e:
        return {
            "Success": False,
            "Download Speed (Mbps)": None,
            "Upload Speed (Mbps)": None,
            "Message": "Internet speed failed.",
            "Reason": str(e)
        }

if __name__ == "__main__":
    pprint(check_speed())