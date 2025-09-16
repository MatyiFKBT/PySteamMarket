import requests

'''
TODO:
  * add all currencies supported by the Steam Marketplace to `curAbbrev`
  * create docstrings for all functions
  * listings parser; get total number of listings (`total_count` in JSON)
  * get price overview via http://steamcommunity.com/market/priceoverview/
'''

# Currency abbreviations
curAbbrev = {
    'USD': 1,   # US Dollar
    'GBP': 2,   # British Pound
    'EUR': 3,   # Euro
    'CHF': 4,   # Swiss Franc
    'RUB': 5,   # Russian Ruble
    'PLN': 6,   # Polish Złoty
    'BRL': 7,   # Brazilian Real
    'JPY': 8,   # Japanese Yen
    'NOK': 9,   # Norwegian Krone
    'IDR': 10,  # Indonesian Rupiah
    'MYR': 11,  # Malaysian Ringgit
    'PHP': 12,  # Philippine Peso
    'SGD': 13,  # Singapore Dollar
    'THB': 14,  # Thai Baht
    'VND': 15,  # Vietnamese Dong
    'KRW': 16,  # South Korean Won
    'TRY': 17,  # Turkish Lira
    'UAH': 18,  # Ukrainian Hryvnia
    'MXN': 19,  # Mexican Peso
    'CAD': 20,  # Canadian Dollar
    'AUD': 21,  # Australian Dollar
    'NZD': 22,  # New Zealand Dollar
    'CNY': 23,  # Chinese Yuan
    'INR': 24,  # Indian Rupee
    'CLP': 25,  # Chilean Peso
    'PEN': 26,  # Peruvian Sol
    'COP': 27,  # Colombian Peso
    'ZAR': 28,  # South African Rand
    'HKD': 29,  # Hong Kong Dollar
    'TWD': 30,  # New Taiwan Dollar
    'SAR': 31,  # Saudi Riyal
    'AED': 32,  # UAE Dirham
    'ARS': 34,  # Argentine Peso
    'ILS': 35,  # Israeli New Shekel
    'KZT': 37,  # Kazakhstani Tenge
    'KWD': 38,  # Kuwaiti Dinar
    'QAR': 39,  # Qatari Riyal
    'CRC': 40,  # Costa Rican Colón
    'UYU': 41,  # Uruguayan Peso
}

def get_item(appid, name, currency='EUR'):
    r"""
    Gets item listings from the `Steam Marketplace`.

    @appid ID of game item belongs to.

    @name: Name of item to lookup.
    
    @currency: Abbreviation of currency to return listing prices in.
    Accepted currencies:`USD,GBP,EUR,CHF,RUB,KRW,CAD`
    
    Defaults to `EUR`.
    Please lookup the proper abbreviation for your currency of choice.
    
    Returns a json object
    Example:
    ```
    {
        "success": true,
        "lowest_price": "0,92€",
        "volume": "15",
        "median_price": "0,80€"
    }
    ```
    """
    url = 'http://steamcommunity.com//market/priceoverview'
    market_item = requests.get(url,params={
        'appid': appid,
        'market_hash_name': name,
        'currency': curAbbrev[currency]        
    })
    return market_item.json()

def get_multiple(items,appid=440,currency='EUR'):
    """Fetch multiple items using get_item()."""
    result ={}
    for item in items:
        result[item] = get_item(appid,item,currency)
    return result
def get_tf2_item(item, currency='EUR'):
    """Fetches an item from TF2. (Defaults the `appid` to 440)"""
    return get_item('440', item, currency)
def get_csgo_item(item, currency='EUR'):
    """Fetches an item from CSGO. (Defaults the `appid` to 730)"""
    return get_item('730', item, currency)