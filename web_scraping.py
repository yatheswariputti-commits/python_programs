import requests
import pandas
from bs4 import BeautifulSoup
response=requests.get("https://www.flipkart.com/apple-tbbd-26-at-store?param=288021&ctx=eyJjYXJkQ29udGV4dCI6eyJhdHRyaWJ1dGVzIjp7InRpdGxlIjp7Im11bHRpVmFsdWVkQXR0cmlidXRlIjp7ImtlI6InRpdGxlIiwiaW5mZXJlbmNlVHlwZSI6IlRJVExFIiwidmFsdWVzIjpbImlQaG9uZSJdLCJ2YWx1ZVR5cGUiOiJNVUxUSV9WQUxVRUQifX19fX0%3D")
#print(response)
soup=BeautifulSoup(response.content,"html.parser")
#print(soup)
names=soup.find_all("div",class_="_4rR01T")
name=[]
for i in names[0:1]:
    d=i.get_text()
    name.append(d)
print(name)