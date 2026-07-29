import os

REPORTS_DIR = "src/reporter/reports"
FILE_PATH = os.path.join(REPORTS_DIR, "report.html")

counter = 0


def generate_report(key: str, value: str):
    global counter

    if not os.path.exists(REPORTS_DIR):
        os.makedirs(REPORTS_DIR, exist_ok=True)
        print(f"Reports folder created at: {REPORTS_DIR}")

    if counter == 0:
        with open(FILE_PATH, "w", encoding="utf-8") as file:
            file.write(
                """<style>
  table { margin: 0 auto; width: 60%; border-collapse: collapse; }
</style>
<table border="1" style="border-collapse: collapse; font-family: sans-serif; width: 100%; max-width: 500px;">
  <thead>
    <tr style="background-color: #f2f2f2;">
      <th style="padding: 8px; text-align: left;">Metric</th>
      <th style="padding: 8px; text-align: left;">Value</th>
    </tr>
  </thead>
  <tbody>
"""
            )

    counter += 1

    with open(FILE_PATH, "a", encoding="utf-8") as file:
        if counter >= 14:
            file.write(
                f"""    <tr>
      <td style="padding: 8px; font-weight: bold;">{key}</td>
      <td style="padding: 8px;">{value}</td>
    </tr>
  </tbody>
</table>
<br>
"""
            )
            counter = 0
        else:
            file.write(
                f"""    <tr>
      <td style="padding: 8px; font-weight: bold;">{key}</td>
      <td style="padding: 8px;">{value}</td>
    </tr>
"""
            )