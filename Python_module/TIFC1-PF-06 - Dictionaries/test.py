cities = {
    'Paris':{
        'population': 9000000,
        'country':'France',
        'primary language':'French'
    },
    'London':{
        'population': 10000000,
        'country':'UK',
        'primary language':'English'
    },
    'Madrid':{
        'population': 7000000,
        'country':'Spain',
        'primary language':'Spanish'
    }
}


# # "[city name] is located in [country], it has a population of [population] and the primary language is [primary language]"

# for city_name, info in cities.items():
#     print(f"{city_name} is located in {info['country']}, it has a population of {info['population']} and the primary language is {info['primary language']}")



cakes = {
    'brownie' : {
        'flavour':'chocolate',
        'price':2.99,
        'servings':1,
        'ingredients':['wheat flour','eggs','butter','cocoa']
    },
    'cupcake':{
        'flavour':'vanilla',
        'price':2.99,
        'servings':1,
        'ingredients':['wheat flour','eggs','butter','vanilla extract']
    },
    'cheesecake':{
        'flavour':'strawberries',
        'price':12.99,
        'servings':8,
        'ingredients':['corflour','cream cheese','strawberry jam']
    },
    'black forest':{
        'flavour':'chocolate and cherry',
        'price':16.99,
        'servings':12,
        'ingredients':['wheat flour','chocolate','cherries','cream']
    },
    'flapjack':{
        'flavour':'syrup',
        'price':3.99,
        'servings':2,
        'ingredients':['oats','syrup']
    }
}

ingredient = input(f"If you would like to know more about an ingredient type it now\n>").lower()

for cake,info in cakes.items():
    for ing in info['ingredients']:
        if ing.lower() == ingredient:
            print(f"The {cake} has {ing.lower()}")


