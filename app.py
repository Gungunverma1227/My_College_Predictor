from flask import Flask, render_template, request

app = Flask(__name__)

colleges = [
    # IITs
    {"name": "IIT Bombay", "branch": "Computer Science", "cutoff": 500, "type": "IIT", "location": "Mumbai"},
    {"name": "IIT Delhi", "branch": "Computer Science", "cutoff": 600, "type": "IIT", "location": "Delhi"},
    {"name": "IIT Madras", "branch": "Computer Science", "cutoff": 700, "type": "IIT", "location": "Chennai"},
    {"name": "IIT Kanpur", "branch": "Computer Science", "cutoff": 900, "type": "IIT", "location": "Kanpur"},
    {"name": "IIT Kharagpur", "branch": "Computer Science", "cutoff": 1200, "type": "IIT", "location": "Kharagpur"},
    {"name": "IIT Roorkee", "branch": "Computer Science", "cutoff": 1500, "type": "IIT", "location": "Roorkee"},
    {"name": "IIT Hyderabad", "branch": "Computer Science", "cutoff": 3000, "type": "IIT", "location": "Hyderabad"},
    {"name": "IIT Guwahati", "branch": "Computer Science", "cutoff": 3500, "type": "IIT", "location": "Guwahati"},
    {"name": "IIT Indore", "branch": "Computer Science", "cutoff": 4500, "type": "IIT", "location": "Indore"},
    {"name": "IIT Gandhinagar", "branch": "Computer Science", "cutoff": 5500, "type": "IIT", "location": "Gandhinagar"},
    {"name": "IIT Jodhpur", "branch": "Computer Science", "cutoff": 7000, "type": "IIT", "location": "Jodhpur"},
    {"name": "IIT Patna", "branch": "Computer Science", "cutoff": 8500, "type": "IIT", "location": "Patna"},
    {"name": "IIT Ropar", "branch": "Computer Science", "cutoff": 9000, "type": "IIT", "location": "Ropar"},
    {"name": "IIT Mandi", "branch": "Computer Science", "cutoff": 10000, "type": "IIT", "location": "Mandi"},
    {"name": "IIT Bhubaneswar", "branch": "Computer Science", "cutoff": 11000, "type": "IIT", "location": "Bhubaneswar"},
    {"name": "IIT Tirupati", "branch": "Computer Science", "cutoff": 13000, "type": "IIT", "location": "Tirupati"},
    {"name": "IIT Jammu", "branch": "Computer Science", "cutoff": 15000, "type": "IIT", "location": "Jammu"},
    {"name": "IIT Dharwad", "branch": "Computer Science", "cutoff": 16000, "type": "IIT", "location": "Dharwad"},
    {"name": "IIT Palakkad", "branch": "Computer Science", "cutoff": 17000, "type": "IIT", "location": "Palakkad"},
    {"name": "IIT Bhilai", "branch": "Computer Science", "cutoff": 18000, "type": "IIT", "location": "Bhilai"},
    # NITs
    {"name": "NIT Trichy", "branch": "Computer Science", "cutoff": 5000, "type": "NIT", "location": "Trichy"},
    {"name": "NIT Warangal", "branch": "Computer Science", "cutoff": 6000, "type": "NIT", "location": "Warangal"},
    {"name": "NIT Surathkal", "branch": "Computer Science", "cutoff": 7000, "type": "NIT", "location": "Surathkal"},
    {"name": "NIT Calicut", "branch": "Computer Science", "cutoff": 8000, "type": "NIT", "location": "Calicut"},
    {"name": "NIT Allahabad", "branch": "Computer Science", "cutoff": 10000, "type": "NIT", "location": "Allahabad"},
    {"name": "NIT Jaipur", "branch": "Computer Science", "cutoff": 12000, "type": "NIT", "location": "Jaipur"},
    {"name": "NIT Bhopal", "branch": "Computer Science", "cutoff": 14000, "type": "NIT", "location": "Bhopal"},
    {"name": "NIT Kurukshetra", "branch": "Computer Science", "cutoff": 16000, "type": "NIT", "location": "Kurukshetra"},
    {"name": "NIT Nagpur", "branch": "Computer Science", "cutoff": 18000, "type": "NIT", "location": "Nagpur"},
    {"name": "NIT Rourkela", "branch": "Computer Science", "cutoff": 20000, "type": "NIT", "location": "Rourkela"},
    {"name": "NIT Silchar", "branch": "Computer Science", "cutoff": 22000, "type": "NIT", "location": "Silchar"},
    {"name": "NIT Durgapur", "branch": "Computer Science", "cutoff": 24000, "type": "NIT", "location": "Durgapur"},
    {"name": "NIT Goa", "branch": "Computer Science", "cutoff": 35000, "type": "NIT", "location": "Goa"},
    {"name": "NIT Agartala", "branch": "Computer Science", "cutoff": 40000, "type": "NIT", "location": "Agartala"},
    {"name": "NIT Raipur", "branch": "Computer Science", "cutoff": 45000, "type": "NIT", "location": "Raipur"},
    {"name": "NIT Manipur", "branch": "Computer Science", "cutoff": 55000, "type": "NIT", "location": "Manipur"},
    {"name": "NIT Meghalaya", "branch": "Computer Science", "cutoff": 60000, "type": "NIT", "location": "Meghalaya"},
    {"name": "NIT Mizoram", "branch": "Computer Science", "cutoff": 65000, "type": "NIT", "location": "Mizoram"},
    {"name": "NIT Sikkim", "branch": "Computer Science", "cutoff": 70000, "type": "NIT", "location": "Sikkim"},
    {"name": "NIT Arunachal Pradesh", "branch": "Computer Science", "cutoff": 75000, "type": "NIT", "location": "Arunachal Pradesh"},
    # IIITs
    {"name": "IIIT Hyderabad", "branch": "Computer Science", "cutoff": 4000, "type": "IIIT", "location": "Hyderabad"},
    {"name": "IIIT Allahabad", "branch": "Computer Science", "cutoff": 9000, "type": "IIIT", "location": "Allahabad"},
    {"name": "IIIT Bangalore", "branch": "Computer Science", "cutoff": 11000, "type": "IIIT", "location": "Bangalore"},
    {"name": "IIIT Gwalior", "branch": "Computer Science", "cutoff": 14000, "type": "IIIT", "location": "Gwalior"},
    {"name": "IIIT Jabalpur", "branch": "Computer Science", "cutoff": 18000, "type": "IIIT", "location": "Jabalpur"},
    {"name": "IIIT Pune", "branch": "Computer Science", "cutoff": 25000, "type": "IIIT", "location": "Pune"},
    {"name": "IIIT Vadodara", "branch": "Computer Science", "cutoff": 30000, "type": "IIIT", "location": "Vadodara"},
    {"name": "IIIT Lucknow", "branch": "Computer Science", "cutoff": 35000, "type": "IIIT", "location": "Lucknow"},
    {"name": "IIIT Dharwad", "branch": "Computer Science", "cutoff": 40000, "type": "IIIT", "location": "Dharwad"},
    {"name": "IIIT Kalyani", "branch": "Computer Science", "cutoff": 48000, "type": "IIIT", "location": "Kalyani"},
    {"name": "IIIT Kota", "branch": "Computer Science", "cutoff": 55000, "type": "IIIT", "location": "Kota"},
    {"name": "IIIT Una", "branch": "Computer Science", "cutoff": 62000, "type": "IIIT", "location": "Una"},
    {"name": "IIIT Nagpur", "branch": "Computer Science", "cutoff": 70000, "type": "IIIT", "location": "Nagpur"},
    {"name": "IIIT Manipur", "branch": "Computer Science", "cutoff": 80000, "type": "IIIT", "location": "Manipur"},
    # State
    {"name": "DTU Delhi", "branch": "Computer Science", "cutoff": 18000, "type": "State", "location": "Delhi"},
    {"name": "NSIT Delhi", "branch": "Computer Science", "cutoff": 20000, "type": "State", "location": "Delhi"},
    {"name": "Jadavpur University", "branch": "Computer Science", "cutoff": 30000, "type": "State", "location": "Kolkata"},
    {"name": "COEP Pune", "branch": "Computer Science", "cutoff": 35000, "type": "State", "location": "Pune"},
    {"name": "PEC Chandigarh", "branch": "Computer Science", "cutoff": 42000, "type": "State", "location": "Chandigarh"},
    {"name": "BIT Mesra", "branch": "Computer Science", "cutoff": 50000, "type": "State", "location": "Ranchi"},
    {"name": "HBTU Kanpur", "branch": "Computer Science", "cutoff": 60000, "type": "State", "location": "Kanpur"},
    {"name": "UIET Chandigarh", "branch": "Computer Science", "cutoff": 65000, "type": "State", "location": "Chandigarh"},
    {"name": "JSS Noida", "branch": "Computer Science", "cutoff": 75000, "type": "State", "location": "Noida"},
    {"name": "Tezpur University", "branch": "Computer Science", "cutoff": 85000, "type": "State", "location": "Assam"},
    {"name": "IIITM Kerala", "branch": "Computer Science", "cutoff": 90000, "type": "State", "location": "Kerala"},
    # Private
    {"name": "BITS Pilani", "branch": "Computer Science", "cutoff": 30000, "type": "Private", "location": "Pilani"},
    {"name": "Thapar University", "branch": "Computer Science", "cutoff": 45000, "type": "Private", "location": "Patiala"},
    {"name": "VIT Vellore", "branch": "Computer Science", "cutoff": 55000, "type": "Private", "location": "Vellore"},
    {"name": "Manipal Institute of Technology", "branch": "Computer Science", "cutoff": 65000, "type": "Private", "location": "Manipal"},
    {"name": "SRM Chennai", "branch": "Computer Science", "cutoff": 75000, "type": "Private", "location": "Chennai"},
    {"name": "Amity University Noida", "branch": "Computer Science", "cutoff": 85000, "type": "Private", "location": "Noida"},
    {"name": "LPU Jalandhar", "branch": "Computer Science", "cutoff": 92000, "type": "Private", "location": "Jalandhar"},
    {"name": "Chitkara University", "branch": "Computer Science", "cutoff": 96000, "type": "Private", "location": "Chandigarh"},
    {"name": "Chandigarh University", "branch": "Computer Science", "cutoff": 100000, "type": "Private", "location": "Chandigarh"},
]

@app.route("/", methods=["GET", "POST"])
def index():
    results = []
    rank = None
    category = None
    if request.method == "POST":
        rank = int(request.form.get("rank"))
        category = request.form.get("category")
        for college in colleges:
            if rank <= college["cutoff"]:
                results.append(college)
        results = sorted(results, key=lambda x: x["cutoff"])
    return render_template("index.html", results=results, rank=rank, category=category)

if __name__ == "__main__":
    app.run(debug=True)
