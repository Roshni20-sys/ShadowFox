# Web Scraper: Extract data from websites using libraries like
# Beautiful Soup or Scrapy

import requests
from bs4 import BeautifulSoup

url = "https://www.google.com"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")
print(soup.prettify())

# Extract data from the website
data = soup.find("title")
print(data.text)

# Save the data to a file
with open("Task2/1_scrapper_data.txt", "w") as file:
    file.write(data.text)

# Print the data
print(data.text)

# Save the data to a file
with open("Task2/1_scrapper_data.txt", "w") as file:
    file.write(data.text)

# Print the data
print(data.text)