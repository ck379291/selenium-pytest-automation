from utils.csv_writer import write_csv
class FABINDIA:
    def __init__(self,page):
        self.page=page
        self.search_input = page.locator('//div[@class="flex justify-center"]/input')
        self.store_detail=page.locator('//span[text()="STORE DETAILS"]')
        self.get_location=page.locator('//button[text()="Get Directions"]:visible')



    def open(self):
        self.url='https://stores.tanishq.co.in'
        self.page.goto(self.url)
    def search_bars(self,city):

        self.search_input.click()
        self.search_input.press('Control+A')
        self.search_input.press('Backspace')

        self.search_input.fill(city)
        # self.page.keyboard.press("ArrowDown")
        # self.page.wait_for_timeout(500)
        # self.page.keyboard.press("Enter")
        suggestion = self.page.locator(f'text="{city}"').first
        suggestion.wait_for(state="visible")
        suggestion.click()


        

    

    def process_all_store(self):
        counts=self.store_detail.count()
        print(counts)
        for i in range(counts):
            data=self.process_single_data(i)
            write_csv(data)
    def scrap_data(self,url):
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
            "url":url

        }

    def process_single_data(self,index):
        single_store=self.store_detail.nth(index)
        single_store.click()
        print("print jo gaya ji")
        with self.page.context.expect_page() as new_page:
            self.page.locator('//*[@id="root"]/div[2]/section/div[4]/div[1]/button[1]').click()
        child_page = new_page.value
        child_page.wait_for_load_state()

        url = child_page.url
        child_page.close()
        data=self.scrap_data(url)
        print(data)
        self.page.go_back()
        self.page.go_back()
        return data




        


