import os




path = "src/reporter/reports/"


if not os.path.exists(path):
        os.makedirs(path, exist_ok=True)
        print(f"Reports folder created at: {path}")

file = open("src/reporter/reports/report.html", "w")



file.write(""" <style> table {margin: 0 auto;width: 60%; border-collapse: collapse; }</style>
             <table border="1" style="border-collapse: collapse; font-family: sans-serif; width: 100%; max-width: 500px;">
               <thead>
                 <tr style="background-color: #f2f2f2;">
                   <th style="padding: 8px; text-align: left;">Metric</th>
                   <th style="padding: 8px; text-align: left;">Value</th>
                 </tr>
               </thead>
               <tbody>
             """)
counter = 0 
def generate_report(key:str, value:str): 
        global counter
        counter += 1
        # weird way to close the table and file, but it works :D (the api call always return 14 json strings)
        if (counter >= 14): 
            file.write("""
                      </tbody>
                    </table>
                    <br>
                    
                    """)
            file.close()
        else: 
            file.write(f"""
          
            <tr>
              <td style="padding: 8px; font-weight: bold;">{key}</td>
              <td style="padding: 8px;">{value}</td>
          </tr>
        """)
         



