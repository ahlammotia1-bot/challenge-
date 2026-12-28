article = input("veuillez saisir un artice :")
quantite = int(input("saisirla quantite :"))
prix = float(input("donner le prix en dh :"))
remise = float(input("donner la remise :"))
total = quantite * prix
montant_remise = total * remise / 100
net_payer = total - montant_remise 
print(f"Article : {article}")
print(f"Quantite : {quantite}")
print(f"Prix : {prix}")
print(f"Remise : {remise}")
print(f"total : {total}")
print(f"net_payer : {net_payer}")
