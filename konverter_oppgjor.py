#!/opt/homebrew/bin/python3
#
# Eit lite python-script som konverterer ei Kongsberg Leon stevneoppgjør XML-fil til ei kompakt CSV-fil
# enkle stemner med ein øvelse
# bruk "importer data frå fil" i Excel og ikkje "Fil->Åpne" for å få æøå rett.

import xml.etree.ElementTree as ET

#skyttarlag = dict(10616 = 'Sogndal' ,
#                    10615 ='Norum' ,
#                    10613 = 'Leikanger' ,
#                    10636 = 'Fjordane' )

alle_skyttarlag = {'10616': 'Sogndal' ,
                    '10615': 'Norum' ,
                    '10613':  'Leikanger' ,
                    '10636': 'Fjordane' }

tree = ET.parse('stevneoppgjoer.xml')
root = tree.getroot()

print("namn, skyttarlag, klasse, 35 skot, plassering")
for skyttar in root.findall('resultat'):
    namn       = skyttar.get("fornavn") + " " + skyttar.get("etternavn")
    klasse     = skyttar.find("ovelse").get("klasse")
    skyttarlag = alle_skyttarlag.get(str(skyttar.get("sklagnr")))
    sum35      = skyttar.find("./ovelse/serie[@id='IN_tot']").get("sum")
    plass      = skyttar.find("./ovelse/serie[@id='IN_tot']").get("rank-klasse")

    print(namn, ",", skyttarlag,",", klasse,",", sum35,",", plass)
