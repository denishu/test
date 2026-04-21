# Task: String Formatting
# Goal: Transform a raw SKU into a readable title.

def format_sku(sku_string):
    """
    Instructions: Convert 'engine-oil-10w30' to 'Engine Oil 10w30'.
    """
    # TODO: Implement logic
    ret = sku_string.split("-")
    
    for i in range(len(ret)): 
        ret[i] = ret[i].capitalize()

    return " ".join(ret)
    

# Test: format_sku("brake-pads-ceramic") -> "Brake Pads Ceramic"
print(format_sku("brake-pads-ceramic"))