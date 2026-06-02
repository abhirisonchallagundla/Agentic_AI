from openpyxl import Workbook
import random

wb = Workbook()
ws = wb.active
ws.title = "AgriIntel Dataset"

# Headers
headers = ["Pincode","State","Crop","Temperature","Rainfall","Humidity","Soil"]
ws.append(headers)

ap_prefixes = ["522", "520", "530", "515", "516", "517", "518"]
ts_prefixes = ["500", "501", "502", "503", "504", "505", "506", "507", "508", "509"]

soil_types = ["Sandy", "Loamy", "Clay", "Silty"]
humidity_levels = ["Low", "Medium", "High"]

crops = [
    ("Rice", (25, 35)),
    ("Cotton", (21, 30)),
    ("Groundnut", (20, 30)),
    ("Maize", (18, 27)),
    ("Red Gram", (26, 35)),
    ("Chilli", (20, 30)),
    ("Sugarcane", (25, 38)),
]

# Generate 10,000 rows
for _ in range(10000):
    if random.random() > 0.5:
        prefix = random.choice(ap_prefixes)
        state = "Andhra Pradesh"
    else:
        prefix = random.choice(ts_prefixes)
        state = "Telangana"
    
    pincode = prefix + str(random.randint(0,999)).zfill(3)
    crop = random.choice(crops)

    ws.append([
        pincode,
        state,
        crop[0],
        random.randint(crop[1][0], crop[1][1]),
        random.randint(500,2000),
        random.choice(humidity_levels),
        random.choice(soil_types)
    ])

# Save file
wb.save("agriintel_dataset.xlsx")

print("✅ Excel file created successfully!")