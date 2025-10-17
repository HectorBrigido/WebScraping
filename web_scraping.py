from selenium import webdriver
from bs4 import BeautifulSoup

driver = webdriver.Chrome()

def get_product_list():
    # Usar url de los productos que quieres
    url = "https://www.amazon.com.mx/s?k=bicicletas&__mk_es_MX=%C3%85M%C3%85%C5%BD%C3%95%C3%91&crid=24IWI0EUO5I6S&sprefix=bicicletas%2Caps%2C170&ref=nb_sb_noss_1"
    driver.get(url)

    soup = BeautifulSoup(driver.page_source, "lxml")
    a_class="a-link-normal s-line-clamp-4 s-link-style a-text-normal"
    a_tags = soup.find_all("a", class_=a_class)

    for a in a_tags:
        title = a.text.replace("\n", "")
        link = a.get("href")
        print("título: ", title)
        print("link: ",link)
        print("\n")

        detail_link = "https://www.amazon.com.mx" + link if "https" not in link else link
        get_details(detail_link)

def get_details(url):
    driver.get(url)
    soup = BeautifulSoup(driver.page_source, "lxml")
    
    price_element = soup.select_one('.a-price.a-text-price, .a-price[data-a-size="xl"] .a-offscreen, #corePrice_feature_div .a-price-whole')
    
    price = "No disponible"
    if price_element:
        
        price_text = price_element.get_text(strip=True).replace("$", "").replace(",", "")
        try:
            price = float(price_text)
        except (ValueError, TypeError):
            price = f"No se pudo convertir: '{price_text}'"
            
    print("Precio: ", price)
    
    description_id = "feature-bullets"
    description_element = soup.find("div", id=description_id)
    description = description_element.get_text(strip=True, separator='\n') if description_element else "Descripción no disponible."
    print("Descripción:\n", description)
    
get_product_list()

driver.close()