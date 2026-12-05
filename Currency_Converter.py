import exchange_rates

#Function to convert USD to EUR
def convert_usd_to_eur(amount):
    return amount * exchange_rates.USD_TO_EUR
#Function to convert USD to GBP
def convert_usd_to_gbp(amount):
    return amount * exchange_rates.USD_TO_GBP
#Function to convert USD to JPY
def convert_usd_to_jpy(amount):
    return amount * exchange_rates.USD_TO_JPY

#Main function that calls the other fuctions to convert a number of USD
def main():
    #Varaibles to store amount of USD and converted amounts
    usd_amount = 100
    eur_amount = convert_usd_to_eur(usd_amount)
    gbp_amount = convert_usd_to_gbp(usd_amount)
    jpy_amount = convert_usd_to_jpy(usd_amount)
    #Print the variables
    print(f"{usd_amount} USD is equal to:")
    print(f"- EUR {eur_amount}")
    print(f"- GBP {gbp_amount}")
    print(f"- JPY {jpy_amount}")

if __name__ == "__main__":
    main()
#main()