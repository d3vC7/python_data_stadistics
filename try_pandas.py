import pandas as pd
 
lst = ['Geeks', 'For', 'Geeks', 'is', 
            'portal', 'for', 'Geeks']

df = pd.DataFrame(lst)
#print(df)


# 2. creating datafraome from a dict nf ndarray / lists
data = {
    'Name': ['tom', 'nick', 'krish', 'jack'],
    'age': [20, 21,19,18]
}
df = pd.DataFrame(data)
#print(df)


### working with rows and columns in panda dataframe

# 1. column selection
data = {
    'Name': ['jai','princi', 'gaurav', 'anuj' ],
    'age': [27, 24, 22, 32],
    'address': ['delphi', 'kanpur', 'allahabad', 'kannauj'],
    'qualification': ['msc', 'ma', 'mca', 'pdh']
}
df = pd.DataFrame(data)
#print(df[['Name', 'qualification']])

# 2. row selection
data = pd.read_csv("./data/nba.csv", index_col="Name")
first = data.loc["Avery Bradley"]
second = data.loc["R.J. Hunter"]
print(first, "\n\n\n", second)