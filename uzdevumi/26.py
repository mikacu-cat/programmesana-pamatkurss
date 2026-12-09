"""
Lielais skaitļu duelītis.
Autors: Amanda Delvere, 2026-12-09
Mērķis: pēc varoņa spēka un veiksmes izrēķināt dueļa punktus un zvaigznes.
"""

# Ievade: input() vienmēr dod tekstu, tāpēc skaitļus pārveido
vards = input("Ievadi varoņa vārdu: ")
speks = int(input("Uzbrukuma spēks (vesels skaitlis, piem., 7): "))
veiksme = float(input("Veiksmes koeficients (piem., 1.5): "))

print(type(speks), type(veiksme))