import csv
import os
output_file = "486701102_Tanishq_17-06-2026_chaitanya.csv"
os.chdir(r'D:\\chaitanya!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!@@@@\\Higher\\RETAILS_HEIGHER_18-05-2026')
def create_csv():
    with open(output_file,'w',encoding='utf-8',newline='') as output:
        csv_writer=csv.writer(output)
        csv_writer.writerow([
            'SRC_ID','UNI_ID','NAME','BRAND','BRANCH','ADDRESS','PINCODE',
            'CITY','STATE','PHONE NO','MOBILE NO','EMAIL','WEB','OPENING',
            'LAT','LONG','SOURCE','GEO_LVL','REMARKS','TYPE','PERSON',
            'DATE','FLAG','Zone','BND_ID','MMI_ID','BATCH_LAT',
            'BATCH_LONG','PAGE_URL','PAYMENT','PARKING','LANDMARK','AMENITIES'
            ]
    )
def write_csv(data):

    with open(output_file, "a", encoding="utf-8", newline="") as f:

        writer = csv.writer(f)

        writer.writerow([
                    "",                     # SRC_ID
                    "Tanishq",                     # UNI_ID
                    "",      # NAME
                    "Tanishq",      # BRAND
                    data["branch"],                # BRANCH
                    data["address"],               # ADDRESS
                    "",                    # PINCODE
                    "",                  # CITY
                    "",                    # STATE
                    data["contact"],                 # PHONE NO
                    data["phone_number"],                # MOBILE NO
                    "",                    # EMAIL
                    "https://www.clarins.in/find-a-store-spa",                   # WEB
                    data["opening"],                    # OPENING
                    data["lat"],                    # LAT
                    data["long"],                    # LONG
                    "",          # SOURCE
                    "",                    # GEO_LVL
                    "",                    # REMARKS
                    "",                    # TYPE
                    "CHAITANYA",           # PERSON
                    "015-06-2026",          # DATE
                    "",                    # FLAG
                    "",                    # Zone
                    "486701102",           # BND_ID
                    "",                    # MMI_ID
                    "",                    # BATCH_LAT
                    "",                    # BATCH_LONG
                    "",            # PAGE_URL
                    data["payments"],                    # PAYMENT
                    data["parking"],                    # PARKING
                    "",                    # LANDMARK
                    ""                     # AMENITIES
                    ])