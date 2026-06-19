from utils.csv_writer import write_csv
from playwright.sync_api import TimeoutError
import re
class TANISHQ:
    def __init__(self,page):
        self.page=page
        self.search_input = page.locator('//div[@class="flex justify-center"]/input')
        self.store_detail = page.locator('//span[text()="STORE DETAILS"]').first
        self.get_location=page.locator('//button[text()="Get Directions"]:visible')



    def open(self):
        self.url='https://stores.tanishq.co.in'
        self.page.goto(self.url)
    def search_bars(self, city):
        try:
            self.search_input.click()
            self.search_input.press('Control+A')
            self.search_input.press('Backspace')
            self.search_input.fill(city)

            suggestion = self.page.locator(f'text="{city}"').first
            suggestion.wait_for(state="visible", timeout=8000)
            suggestion.click()

        except Exception as e:
            print(f"Search failed for {city}: {e}")
            self.page.reload()

            # optional: return False so caller knows failure
            return False

        return True
            

        

        
            
        # print("Current URL:", self.page.url)
        # self.page.reload()
        # raise




        

    

    def process_all_store(self):
        try:
            self.store_detail.wait_for(state="visible", timeout=30000)
        except TimeoutError:
            self.page.screenshot(path="store_detail_timeout.png", full_page=True)
            print("Screenshot captured")
            raise
        counts=self.store_detail.count()
        print(counts)
        for i in range(counts):
            try:
                data = self.process_single_data(i)
                if data:
                    write_csv(data)
            except Exception as e:
                print(f"Error: {e}")


                
    def scrap_data(self,lat,long):
        opening=self.page.locator('//*[@id="root"]/div[2]/section/div[4]/div[3]/p').inner_text()
        contact=self.page.locator('//*[@id="root"]/div[2]/section/div[4]/div[1]/a').get_attribute('href')
        branch=self.page.locator('//*[@id="root"]/div[2]/section/div[5]/div/div[1]/div[1]/div[1]/h1').inner_text()
        address=self.page.locator('//*[@id="root"]/div[2]/section/div[5]/div/div[1]/div[1]/div[1]/p[1]').inner_text()
        parking=self.page.locator('//*[@id="root"]/div[2]/section/div[5]/div/div[1]/div[1]/div[2]/div/div/div[1]/div[2]').inner_text()
        payments=self.page.locator('//*[@id="root"]/div[2]/section/div[5]/div/div[1]/div[1]/div[2]/div/div/div[2]/div[2]').inner_text()
        phone_number=self.page.locator('//*[@id="root"]/div[2]/section/div[5]/div/div[1]/div[1]/div[1]/p[2]').inner_text()
        return{
             "opening": opening,
            "contact": contact,
            "branch":branch,
            "address": address,
            "parking":parking,
            "payments" :payments,
            "phone_number":phone_number,
            "lat":lat,
            "long":long,


        }

    def process_single_data(self,index):
        single_store=self.store_detail.nth(index)
        try:
            single_store.click(timeout=2000)
            print("print jo gaya ji")
            with self.page.context.expect_page() as new_page:
                self.page.locator('//*[@id="root"]/div[2]/section/div[4]/div[1]/button[1]').click()
            child_page = new_page.value
            child_page.wait_for_load_state()

            
            lat = ''
            lng = ''
        
            try:
                url = child_page.url
                match = re.search(r'@([-0-9.]+),([-0-9.]+)', url)
                if match:
                    lat = match.group(1)
                    lng = match.group(2)
                    print("Latitude:", lat)
                    print("Longitude:", lng)
            except:url=''





            child_page.close()
            data=self.scrap_data(lat,lng)
            print(data)
            self.page.go_back()
            self.page.wait_for_timeout(2000)
            self.page.go_back()
            self.page.wait_for_timeout(2000)
            return data
        except:
            pass
        # pytest tests/test_tanishq.py -v -s --tb=long




        


