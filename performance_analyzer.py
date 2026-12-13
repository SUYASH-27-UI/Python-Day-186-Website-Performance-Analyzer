
import csv
import time
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError

INPUT_FILE = "websites.txt"
OUTPUT_FILE = "performance_report.csv"


def analyze_website(url):
    start_time = time.perf_counter()

    try:
        request = Request(
            url,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        with urlopen(request, timeout=10) as response:
            status = response.status
            response.read(1024)

        elapsed = (time.perf_counter() - start_time) * 1000

        return status, round(elapsed, 2), "Online"

    except HTTPError as error:
        elapsed = (time.perf_counter() - start_time) * 1000
        return error.code, round(elapsed, 2), "HTTP Error"

    except (URLError, TimeoutError, OSError) as error:
        elapsed = (time.perf_counter() - start_time) * 1000
        return "N/A", round(elapsed, 2), "Offline"


def main():
    try:
        with open(INPUT_FILE, "r") as file:
            websites = [
                line.strip()
                for line in file
                if line.strip()
            ]

        if not websites:
            print("No websites found in input file.")
            return

        results = []

        print("\n===== WEBSITE PERFORMANCE ANALYZER =====")

        for url in websites:
            status, response_time, availability = analyze_website(url)

            results.append([
                url, status, response_time, availability
            ])

            print(f"\nWebsite: {url}")
            print(f"Status: {status}")
            print(f"Response Time: {response_time} ms")
            print(f"Availability: {availability}")

        with open(OUTPUT_FILE, "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                "Website",
                "HTTP Status",
                "Response Time (ms)",
                "Availability"
            ])

            writer.writerows(results)

        print(f"\nReport saved to {OUTPUT_FILE}")

    except FileNotFoundError:
        print(f"Error: {INPUT_FILE} not found.")


if __name__ == "__main__":
    main()
