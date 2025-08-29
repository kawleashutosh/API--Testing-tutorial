import requests
import json
# import configparser
from utilities import configuration

# config = configparser.ConfigParser()
# config.read('C:/Users/lenovo/PycharmProjects/APIAutomation/utilities/properties.ini')
# base_url = configuration.strBaseUrl()  # 'http://216.10.245.166'

config = configuration.readProperties()
base_url = config.strBaseUrl()
resourceBookauthor = '/Library/GetBook.php?AuthorName=rahul'
print(base_url + resourceBookauthor)
response = requests.get(url=base_url + resourceBookauthor)
books_response = response.text
json_books_response = json.loads(books_response)
booknames = set()
print(len(json_books_response))
for book_info in json_books_response:
    booknames.add(book_info['book_name'])

print(len(booknames))
for book in booknames:
    print(book)
