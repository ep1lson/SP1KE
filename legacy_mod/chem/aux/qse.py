'''
Quick Search for Relative Molar Mass of an Element Command Line Module

Info based on Offline Element_Databases
Contents of the Databases are presented below:
[
(First 40 Elements included; Molar mass rounded to 2 decimal)
Discord Bot Module is based on discord and discord.ext module, please go to Main.py for more info
]

Program offered in English(Canada)

P.S.: For EST/Discord_bot use

Author: A1batr0z
Creation date: Feb. 3rd, 2023
Version: *
'''

MMdatabase = {
    "H":1.01,
    "He":'4.00',
    "Li":6.94,
    "Be":9.01,
    "B":10.81,
    "C":12.01,
    "N":14.01,
    "O":'16.00',
    "F":'19.00',
    "Ne":20.18,
    "Na":22.99,
    "Mg":'24.30',
    "Al":26.98,
    'Si':28.09,
    "P":30.97,
    "S":32.06,
    "Cl":35.45,
    "Ar":39.95,
    "K":39.10,
    "Ca":40.08,
    "Sc":44.96,
    "Ti":44.87,
    "V":50.94,
    "Cr":'52.00',
    "Mn":54.94,
    "Fe":55.85,
    "Co":58.93,
    "Ni":58.69,
    "Cu":63.55,
    "Zn":65.38,
    "Ga":69.72,
    "Ge":72.63,
    "As":74.92,
    "Se":78.91,
    "Br":'79.90',
    "Kr":'83.80',
    "Rb":85.47,
    "Sr":87.62,
    "Y":88.91,
    "Zr":91.22,
    "Nb":92.91,
    "Mo":95.95,
    "Tc":98,
    "Ru":101.07,
    "Rh":102.91,
    "Pd":106.42,
    "Ag":107.87,
    "Cd":112.41,
    "In":114.82,
    "Sn":118.71,
    "Sb":121.76,
    "Te":'127.60',
    "I":'126.90',
    "Xe":131.29,
    "Cs":132.91,
    "Ba":137.33,
    "La":138.91,
    "Ce":140.12,
    "Pr":140.91,
    "Nd":144.24}

Namedatabase = {
    "H":'Hydrogen',
    "He":'Hellium',
    "Li":'Lithium',
    "Be":'Beryllium',
    "B":'Boron',
    "C":'Carbon',
    "N":'Nitrogen',
    "O":'Oxygen',
    "F":'Flourine',
    "Ne":'Neon',
    "Na":'Sodium',
    "Mg":'Magnesium',
    "Al":'Aluminium',
    'Si':'Silicon',
    "P":'Phosphorus',
    "S":'Sulfur/Sulphur',
    "Cl":'Chlorine',
    "Ar":'Argon',
    "K":'Potassium',
    "Ca":'Calcium',
    "Sc":'Scandium',
    "Ti":'Titanium',
    "V":'Vanadium',
    "Cr":'Chromium',
    "Mn":'Manganese',
    "Fe":'Iron',
    "Co":'Coblat',
    "Ni":'Nickel',
    "Cu":'Copper',
    "Zn":'Zinc',
    "Ga":'Gallium',
    "Ge":'Germanium',
    "As":'Arsenic',
    "Se":'Selenium',
    "Br":'Bromine',
    "Kr":'Krpton',
    "Rb":'Rubidium',
    "Sr":'Strontium',
    "Y":'Yttrium',
    "Zr":'Zirconium',
    "Nb":'Nionium',
    "Mo":'Molybdenum',
    "Tc":'Technetium',
    "Ru":'Ruthenium',
    "Rh":'Rhodium',
    "Pd":'Palladium',
    "Ag":'Sliver',
    "Cd":'Cadmium',
    "In":'Indium',
    "Sn":'Tin',
    "Sb":'Antimony',
    "Te":'Tellurium',
    "I":'Iodine',
    "Xe":'Xenon',
    "Cs":'Caesium',
    "Ba":'Barium',
    "La":'Lanthanum',
    "Ce":'Cerium',
    "Pr":'Praseodymium',
    "Nd":'Neodymium'}

Typedatabase = {
    "H":'g',
    "He":'ng',
    "Li":'am',
    "Be":'aem',
    "B":'mt',
    "C":'nom',
    "N":'pg',
    "O":'cg',
    "F":'hg',
    "Ne":'ng',
    "Na":'am',
    "Mg":'aem',
    "Al":'m',
    'Si':'mt',
    "P":'pg',
    "S":'cg',
    "Cl":'hg',
    "Ar":'ng',
    "K":'am',
    "Ca":'aem',
    "Sc":'tm',
    "Ti":'tm',
    "V":'tm',
    "Cr":'tm',
    "Mn":'tm',
    "Fe":'tm',
    "Co":'tm',
    "Ni":'tm',
    "Cu":'tm',
    "Zn":'tm',
    "Ga":'m',
    "Ge":'mt',
    "As":'mt',
    "Se":'cg',
    "Br":'hg',
    "Kr":'ng',
    "Rb":'am',
    "Sr":'aem',
    "Y":'tm',
    "Zr":'tm',
    "Nb":'tm',
    "Mo":'tm',
    "Tc":'tm',
    "Ru":'tm',
    "Rh":'tm',
    "Pd":'tm',
    "Ag":'tm',
    "Cd":'tm',
    "In":'m',
    "Sn":'m',
    "Sb":'mt',
    "Te":'mt',
    "I":'hg',
    "Xe":'ng',
    "Cs":'am',
    "Ba":'aem',
    "La":'lt',
    "Ce":'lt',
    "Pr":'lt',
    "Nd":'lt'}

def quick_search_e(element):
    if element.title() in MMdatabase:
        re_list = []
        #If element can be founded
        re_list.append(str(element.title()))#Symbol of the Element
        re_list.append(str(Namedatabase[element.title()]))#Name of the Element
        re_list.append(str(MMdatabase[element.title()])+'g/mol')#Molar Mass of the Element
        
        #type of element
        re_list.append('NOT_DEFINED')
        if Typedatabase[element.title()] == 'g':
            re_list[3] = 'Nonmetal(Gas)'
        elif Typedatabase[element.title()] == 'ng':
            re_list[3] = 'Noble Gas'
        elif Typedatabase[element.title()] == 'am':
            re_list[3] = 'Metal(Alkali Metal)'
        elif Typedatabase[element.title()] == 'aem':
            re_list[3] = 'Metal(Alkaline Earth Metal)'
        elif Typedatabase[element.title()] == 'mt':
            re_list[3] = 'Metalloid'
        elif Typedatabase[element.title()] == 'pg':
            re_list[3] = 'Nonmetal(Pnictogen)'
        elif Typedatabase[element.title()] == 'cg':
            re_list[3] = 'Nonmetal(Chalcogen)'
        elif Typedatabase[element.title()] == 'hg':
            re_list[3] = 'Nonmetal(Halogen)'
        elif Typedatabase[element.title()] == 'tm':
            re_list[3] = 'Metal(Transition Metal)'
        elif Typedatabase[element.title()] == 'm':
            re_list[3] = 'Metal'
        elif Typedatabase[element.title()] == 'lt':
            re_list[3] = 'Lanthanoid'

    else:
        re_list = []
        #If element can not found
        re_list.append('ENF')

    #return list
    return re_list

def qsmg(element):
    if element.title() in MMdatabase:
        return float(MMdatabase[element.title()])#Molar Mass of the Element
    else:
        return 'ENF'#Return ENF for Element Not Found if element is not in database

def quick_search_m(molecule):
    moleclist = molecule.split('[')
    count = 0
    elelist = []
    mulist = []
    count = 1
    textlist = []
    for i in moleclist:
        if count > 1:
            x = 0
            for char in i:
                if char.isdigit() == True:
                    try:
                        mulist[count] = mulist[count]*10+float(char)
                        #print(mulist)
                        x+=1
                    except:
                        mulist.append(float(char))
                        x+=1
                else:
                    if qsmg(i) == 'ENF':
                        if qsmg(char) == 'ENF':
                            return 'ENF'
                        else:
                            elelist.append(float(qsmg(char)))
                            x += 1
                    else:
                        elelist.append(float(qsmg(i)))
                        x += 2

                if x == len(i):
                    #print(len(i))
                    break    
        else:        
            if qsmg(i) == 'ENF':
                return 'ENF'
            else:
                elelist.append(float(qsmg(i)))
        count += 1
    total = 0.00
    for h in range(len(elelist)):
        try:
            total += elelist[h]*mulist[h]
            #print('elelist[h]'+str(elelist))
            #print('mulist[h]'+str(mulist))
        except:
            total += elelist[h]
            #print('elelist[h]'+str(elelist))
            #print('mulist[h]'+str(mulist))

    return str(round(total,2))
        
