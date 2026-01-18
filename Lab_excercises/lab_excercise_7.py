data = "82914656273523:a4edFea2786DGex"

fields = data.split(":")
id = fields[0]
key = fields[1]

if len(id) == 14 and 10 <= len(key) <= 20:
    print('All is good with the ID and Key.')
else:
    print("There is a problem with the input credentials.")
