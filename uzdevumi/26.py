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

# Aprēķins: spēks kvadrātā, lai stiprs varonis iegūst daudz vairāk
pamata_punkti = speks ** 2
punkti = pamata_punkti * veiksme
# Par katriem 10 pamata punktiem varonis saņem vienu zvaigzni
zvaigznes = pamata_punkti // 10
atlikums = pamata_punkti % 10
# Izvade
print(f"{vards} duelī iegūst {punkti:.1f} punktus!")
print(f"Zvaigznes: {zvaigznes}, pāri palikuši {atlikums} pamata punkti.")