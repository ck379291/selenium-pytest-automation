from pages.tanishq import TANISHQ
from utils.csv_writer import create_csv
from utils.csv_writer import write_csv
import csv
import os
output_file = "486701102_Tanishq_17-06-2026_chaitanya.csv"
os.chdir(r'D:\\chaitanya!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!@@@@\\Higher\\RETAILS_HEIGHER_18-05-2026\\fab_india')
def test_fabindia(page):
    create_csv()
    tanishq=TANISHQ(page)
    tanishq.open()
    with open('city_list.csv' ,'r',encoding='utf-8',newline='') as file:
        csv_reader=csv.reader(file)
        for row in csv_reader:
            city=row[0].strip()
            print(city)
            success = tanishq.search_bars(city)
            if not success:
                print("Skipping city due to search failure")
                continue
            tanishq.process_all_store()