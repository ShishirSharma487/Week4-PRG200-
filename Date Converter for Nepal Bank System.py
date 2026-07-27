# Date Converter for Nepal Bank System (BS ↔ AD)

bs_months = ["Baisakh", "Jestha", "Ashadh", "Shrawan", "Bhadra", "Ashwin", 
             "Kartik", "Mangsir", "Poush", "Magh", "Falgun", "Chaitra"]

customers = [
    {"name": "Ramesh Thapa", "date": "1985-06-24", "cal": "AD", "need": "BS", "style": "full"},
    {"name": "Sunita Karki", "date": "2055-09-10", "cal": "BS", "need": "AD", "style": "iso"},
    {"name": "Bikash Rai", "date": "1998-11-30", "cal": "AD", "need": "BS", "style": "nepali"},
    {"name": "Anjali Gurung", "date": "2040-01-05", "cal": "BS", "need": "AD", "style": "full"}
]

def convert_date(date_str, from_cal, to_cal):
    year, month, day = date_str.split("-")
    year = int(year)
    month = int(month)
    day = int(day)
    
    if from_cal == to_cal:
        return f"{year:04d}-{month:02d}-{day:02d}"
    
    if from_cal == "AD" and to_cal == "BS":
        new_year = year + 56
        return f"{new_year:04d}-{month:02d}-{day:02d}"
    
    if from_cal == "BS" and to_cal == "AD":
        new_year = year - 56
        return f"{new_year:04d}-{month:02d}-{day:02d}"

for customer in customers:
    converted_date = convert_date(customer["date"], customer["cal"], customer["need"])
    
    if customer["need"] == "BS" and customer["style"] == "full":
        year, month, day = converted_date.split("-")
        month_index = int(month) - 1
        if 0 <= month_index < len(bs_months):
            month_name = bs_months[month_index]
        else:
            month_name = f"Month {month}"
        print(f"{customer['name']} | Original: {customer['date']} {customer['cal']} | Converted: {int(day)}th {month_name}, {year} BS")
    elif customer["need"] == "AD" and customer["style"] == "iso":
        print(f"{customer['name']} | Original: {customer['date']} {customer['cal']} | Converted: {converted_date} AD")
    elif customer["need"] == "BS" and customer["style"] == "nepali":
        year, month, day = converted_date.split("-")
        month_index = int(month) - 1
        if 0 <= month_index < len(bs_months):
            month_name = bs_months[month_index]
        else:
            month_name = f"Month {month}"
        print(f"{customer['name']} | Original: {customer['date']} {customer['cal']} | Converted: {int(day)} {month_name}, {year} BS")
    elif customer["need"] == "AD" and customer["style"] == "full":
        print(f"{customer['name']} | Original: {customer['date']} {customer['cal']} | Converted: {converted_date} AD")
    else:
        print(f"{customer['name']} | Original: {customer['date']} {customer['cal']} | Converted: {converted_date}")