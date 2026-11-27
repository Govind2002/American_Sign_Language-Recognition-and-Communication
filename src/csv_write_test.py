import pandas as pd

fields = ['Name', 'Branch', 'Year', 'CGPA']
df = pd.DataFrame(fields)
df.to_csv("c:\\Users\\91859\\Desktop\\GECB\\ML project\\vinayak\\dataset.csv")


# with open('dataset.csv', 'w') as f:
#     writer = csv.writer(f, delimiter=',', quotechar='"')
#     fields = ['Name', 'Branch', 'Year', 'CGPA']
#     writer.writerow(fields)  