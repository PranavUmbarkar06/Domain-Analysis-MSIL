import glob
import os 
folder_path='DOMAINS'
maruti_keywords = [
    # Brand & Company
    "maruti", "suzuki", "marutisuzuki", "marutiu", "msl", "marutiauto", "maruticorp", "marutiglobal",
    
    # Car Models
    "alto", "swift", "dzire", "baleno", "wagonr", "celerio", "ignis", "brezza",
    "ertiga", "xl6", "frons", "invicto", "eeco",
    
    
    
    # Service & Parts
    "service", "warranty", "insurance", "accessories", "parts", "repair", "maintenance",
    "authorized", "workshop",
    
    # Locations & Showrooms
    "showroom", "dealership", "outlet", "center", "branch", "location", "near me"
    
    
]
suspiciousdomains=[]
for file_path in glob.glob(f'{folder_path}/*.txt'):
    tld = os.path.splitext(os.path.basename(file_path))[0]  # e.g., 'com' from 'com.txt'
    print(f'Opening {file_path}')
    
    with open(file_path, 'r') as file:
        for line in file:
            matches = [kw for kw in maruti_keywords if kw in line.lower()]
            if matches and '.'+tld in line:
                domain_prefix = line.split('.'+tld)[0]
                suspicious_domain = domain_prefix + '.' + tld
                suspiciousdomains.append(suspicious_domain)

                
