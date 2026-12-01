ALBERI = [["Arcane", "#b46cf2"], ["Fire", "#e2574c"], ["Frost", "#69ccf0"]]
T = [
["wsp","Wand Specialization",0,1,1,2,None,"bolt","+{25}% di danni con le bacchette."],
["ich","Improved Channeling",0,1,2,5,None,"eye","Arcane Missiles non perde mai tempo di lancio quando subisci danni ({100}%); Arcane Blast e Arcane Wrath nel {70}% dei casi."],
["are","Arcane Resilience",0,1,3,3,None,"shield","Armatura aumentata del {75}% del tuo Intelletto."],
["asu","Arcane Subtlety",0,2,1,2,None,"eye","-{15} alle resistenze del bersaglio contro i tuoi incantesimi e -{30}% di minaccia Arcane."],
["mab","Magic Absorption",0,2,2,2,None,"shield","+{10} a tutte le resistenze; gli incantesimi che resisti del tutto ti ridanno il {2}% del mana."],
["aco","Arcane Concentration",0,2,3,5,None,"star","{10}% di probabilità di Clearcasting dopo un incantesimo di danno: il prossimo costa zero mana."],
["mba","Missile Barrage",0,2,4,2,None,"bolt","Arcane Blast ({40}%) e Arcane Wrath, Fireball, Frostbolt, Frostfire Bolt ({20}%) possono rendere il prossimo Arcane Missiles più veloce del 50% e gratis."],
["age","Arcane Geometry",0,3,1,2,None,"hand","+{6} metri di gittata agli incantesimi Arcane."],
["aim","Arcane Impact",0,3,2,3,None,"star","+{6}% di critico per gli incantesimi Arcane."],
["abl","Arcane Blast",0,3,4,1,None,"bolt","Da 34 a 38 danni Arcane. Ogni lancio ti dà il 12% dell'Intelletto come danno magico ma raddoppia il costo; fino a 4 volte, 18 s."],
["ash","Arcane Shielding",0,4,1,2,None,"shield","Mana Shield ti fa perdere il {33}% di mana in meno; +{50}% alle resistenze di Mage Armor."],
["ics","Improved Counterspell",0,4,2,2,None,"rune","Counterspell silenzia anche il bersaglio per {4} s."],
["ame","Arcane Meditation",0,4,3,3,"aco","spiral","Il {50}% della rigenerazione del mana continua mentre lanci."],
["awr","Arcane Wrath",0,4,4,1,"abl","bolt","Proiettile Arcane da 122 a 146 danni, più forte quanto più mana massimo hai."],
["pom","Presence of Mind",0,5,2,1,None,"star","Il prossimo incantesimo con lancio sotto i 10 s diventa istantaneo."],
["ami","Arcane Mind",0,5,3,5,None,"gem","+{10}% di Intelletto e +{100}% al bonus dei critici Arcane."],
["ain","Arcane Instability",0,6,3,3,None,"star","+{3}% di danni magici e +{3}% di critico."],
["apo","Arcane Power",0,7,2,1,"pom","star","Per 15 s i tuoi incantesimi fanno il 30% di danni in più ma costano il 30% di mana in più."],
["inc","Incineration",1,1,2,5,None,"flame","+{10}% di critico per Fire Blast, Ice Lance, Arcane Blast e Scorch."],
["acc","Accelerant",1,1,3,5,None,"flame","Fireball, Frostfire Bolt e Arcane Wrath si lanciano {0.5} s più in fretta."],
["ign","Ignite",1,2,1,5,None,"flame","I critici di Fuoco bruciano il bersaglio per un altro {40}% del danno in 4 s."],
["fth","Flame Throwing",1,2,2,2,None,"hand","+{6} metri di gittata agli incantesimi di Fuoco."],
["ipt","Impact",1,2,3,3,None,"star","{10}% di probabilità che gli incantesimi di Fuoco stordiscano per 2 s."],
["bso","Burning Soul",1,3,1,3,None,"eye","{70}% di probabilità di non perdere tempo di lancio con il Fuoco e -{30}% di minaccia."],
["ifs","Improved Flamestrike",1,3,2,3,None,"flame","+{15}% di critico per Flamestrike."],
["pyr","Pyroblast",1,3,3,1,None,"flame","Enorme masso infuocato: da 101 a 131 danni di Fuoco più 44 in 12 s."],
["ifb","Improved Fire Blast",1,3,4,2,None,"flame","Ricarica di Fire Blast -{2} s e +{15} metri di gittata."],
["isc","Improved Scorch",1,4,1,3,None,"flame","Scorch rende il bersaglio vulnerabile: +3% danni di Fuoco da te per 30 s, fino a 5 volte ({100}% di probabilità)."],
["ifw","Improved Fire Ward",1,4,2,2,None,"shield","Fire Ward ha il {20}% di probabilità di riflettere gli incantesimi di Fuoco."],
["hup","Heating Up",1,4,3,1,"pyr","flame","I critici di Fireball, Frostfire Bolt, Fire Blast e Scorch accorciano del 25% il prossimo Pyroblast (fino a 3 volte)."],
["moe","Master of Elements",1,4,4,3,None,"spiral","I critici di Fuoco e Gelo restituiscono il {30}% del costo in mana."],
["cma","Critical Mass",1,5,2,3,None,"star","+{6}% di critico per gli incantesimi di Fuoco."],
["bwa","Blast Wave",1,5,3,1,None,"flame","Onda di fuoco intorno a te: da 154 a 184 danni e nemici rallentati del 50% per 6 s."],
["fpo","Fire Power",1,6,3,3,None,"flame","+{3}% di danni di Fuoco per ogni tuo effetto di Fuoco sul bersaglio, fino a +{12}%."],
["com","Combustion",1,7,2,1,"cma","flame","Ogni colpo di Fuoco aumenta il critico di Fuoco del 10%, finché non fai 3 critici."],
["fwa","Frost Warding",2,1,1,2,None,"shield","+{30}% ad armatura e resistenze di Frost Armor e Ice Armor; Frost Ward e Ice Barrier più forti."],
["ifr","Improved Frostbolt",2,1,2,5,None,"bolt","Frostbolt si lancia {0.5} s più in fretta."],
["pre","Precision",2,1,3,3,None,"eye","+{6}% di probabilità di colpire con tutti gli incantesimi."],
["ish","Ice Shards",2,2,1,5,None,"star","+{100}% al bonus dei critici di Gelo."],
["fbi","Frostbite",2,2,2,3,None,"chain","I tuoi effetti di rallentamento hanno il {15}% di probabilità di congelare il bersaglio per 5 s."],
["ifn","Improved Frost Nova",2,2,3,2,None,"chain","Ricarica di Frost Nova -{4} s."],
["pfr","Permafrost",2,2,4,3,None,"chain","Rallentamenti più lunghi del {33}% e più forti del {10}%."],
["fch","Frost Channeling",2,3,1,3,None,"spiral","Incantesimi di Gelo: -{15}% di mana e -{30}% di minaccia."],
["ibz","Improved Blizzard",2,3,2,3,None,"chain","Blizzard rallenta i bersagli del {40}% per 1,5 s."],
["ila","Ice Lance",2,3,3,1,None,"bolt","Da 28 a 32 danni di Gelo; danni triplicati (+300%) contro bersagli congelati."],
["arc","Arctic Reach",2,4,1,2,None,"hand","+{20}% di gittata e raggio per Frostbolt, Ice Lance, Blizzard, Frost Nova e Cone of Cold."],
["ibk","Ice Block",2,4,2,1,None,"shield","Ti chiudi in un blocco di ghiaccio: immune a tutto per 10 s, ma non puoi fare nulla."],
["sha","Shatter",2,4,4,3,None,"star","+{50}% di critico contro i bersagli congelati."],
["icc","Improved Cone of Cold",2,5,1,3,None,"chain","+{35}% ai danni di Cone of Cold."],
["csn","Cold Snap",2,5,2,1,None,"spiral","Azzera le ricariche di tutti gli altri incantesimi di Gelo."],
["fof","Fingers of Frost",2,5,3,2,"ila","chain","I rallentamenti hanno il {15}% di probabilità di darti Fingers of Frost: i 2 incantesimi successivi trattano il bersaglio come congelato."],
["wch","Winter's Chill",2,6,3,5,None,"chain","Frostbolt e Ice Lance potenziati accumulano Winter's Chill: il prossimo Cone of Cold fa il {20}% di danni in più (fino a 5 volte)."],
["iba","Ice Barrier",2,7,2,1,"csn","shield","Scudo che assorbe 448 danni (più una parte del potere di Gelo) e +15% ai danni di Gelo per 1 minuto; intanto non perdi tempo di lancio."],
]
BUILD = "Improved Frostbolt*5,Ice Shards*5,Frost Channeling*3,Ice Lance,Permafrost*3,Ice Block,Shatter*3,Frostbite*3,Cold Snap,Fingers of Frost*2,Precision*3,Ice Barrier,Arctic Reach*2,Improved Channeling*5,Arcane Concentration*5,Arcane Subtlety*2,Missile Barrage*2,Arcane Blast,Arcane Meditation*3"
TRAINER = """1|Arcane Intellect, Fireball, Frost Armor|
4|Conjure Water, Frostbolt|
6|Conjure Food, Fire Blast, Comprehend Scroll, Study|Fireball 2
8|Arcane Missiles, Polymorph|Frostbolt 2
10|Frost Nova|Conjure Water 2, Frost Armor 2
12|Dampen Magic, Slow Fall|Conjure Food 2, Fireball 3
14|Arcane Explosion|Arcane Intellect 2, Fire Blast 2, Frostbolt 3
16|Flamestrike|Arcane Missiles 2
18|Amplify Magic, Remove Lesser Curse|Fireball 4
20|Blink, Evocation, Mana Shield, Teleport: Orgrimmar, Teleport: Undercity, Fire Ward, Blizzard|Conjure Water 3, Polymorph 2, Frost Armor 3, Frostbolt 4, Arcane Blast, Pyroblast, Ice Lance
22|Scorch, Frost Ward|Conjure Food 3, Arcane Explosion 2, Fire Blast 3
24|Counterspell|Arcane Missiles 3, Dampen Magic 2, Fireball 5, Flamestrike 2, Pyroblast 2
26|Cone of Cold|Frostbolt 5, Frost Nova 2
28|Conjure Mana Agate|Arcane Intellect 3, Mana Shield 2, Scorch 2, Blizzard 2, Ice Lance 2
30|Teleport: Thunder Bluff, Ice Armor|Conjure Water 4, Arcane Explosion 3, Amplify Magic 2, Arcane Blast 2, Fireball 6, Fire Blast 4, Fire Ward 2, Pyroblast 3, Blast Wave
32||Conjure Food 4, Arcane Missiles 4, Flamestrike 3, Frostbolt 6, Frost Ward 2
34|Mage Armor|Scorch 3, Ice Lance 3, Cone of Cold 2
36||Dampen Magic 3, Mana Shield 3, Arcane Wrath 2, Fireball 7, Pyroblast 4, Blast Wave 2, Blizzard 3
38|Conjure Mana Jade|Arcane Explosion 4, Fire Blast 5, Frostbolt 7
40|Portal: Orgrimmar, Portal: Undercity, Frostfire Bolt|Conjure Water 5, Arcane Missiles 5, Polymorph 3, Arcane Blast 3, Flamestrike 4, Fire Ward 3, Scorch 4, Frost Nova 3, Ice Armor 2, Ice Barrier
42||Arcane Intellect 4, Conjure Food 5, Amplify Magic 3, Fireball 8, Pyroblast 5, Ice Lance 4, Frost Ward 3, Cone of Cold 3
44||Mana Shield 4, Blast Wave 3, Frostbolt 8, Blizzard 4
46||Arcane Explosion 5, Mage Armor 2, Fire Blast 6, Scorch 5, Ice Barrier 2
48|Conjure Mana Citrine|Arcane Missiles 6, Dampen Magic 4, Arcane Wrath 3, Fireball 9, Flamestrike 5, Pyroblast 6, Ice Lance 5
50|Portal: Thunder Bluff, Teleport: Dalaran|Conjure Water 6, Arcane Blast 4, Fire Ward 4, Frostfire Bolt 2, Frostbolt 9, Cone of Cold 4, Ice Armor 3
52||Conjure Food 6, Mana Shield 5, Scorch 6, Blast Wave 4, Blizzard 5, Frost Ward 4, Ice Barrier 3
54||Arcane Explosion 6, Amplify Magic 4, Fireball 10, Fire Blast 7, Pyroblast 7, Frost Nova 4
56|Arcane Brilliance|Arcane Intellect 5, Arcane Missiles 7, Flamestrike 6, Frostbolt 10, Ice Lance 6
58|Conjure Mana Ruby|Mage Armor 3, Scorch 7, Cone of Cold 5, Ice Barrier 4
60|Polymorph: Cow, Felfire|Conjure Water 7, Conjure Food 7, Polymorph 4, Dampen Magic 5, Arcane Blast 5, Mana Shield 6, Arcane Wrath 4, Fireball 11, Fire Ward 5, Pyroblast 8, Blast Wave 5, Frostfire Bolt 3, Frostbolt 11, Blizzard 6, Frost Ward 5, Ice Armor 4"""
MAGIE = {
"Arcane Intellect":[0,"Aumenta l'Intelletto del bersaglio."],"Arcane Brilliance":[0,"Arcane Intellect su tutto il gruppo."],
"Fireball":[1,"Palla di fuoco: danni subito e un po' nel tempo. La tua magia principale di Fuoco."],"Frostbolt":[2,"Dardo di gelo: danni e bersaglio rallentato. Ottimo per il livellamento."],
"Frost Armor":[2,"Più armatura; chi ti colpisce in mischia viene rallentato."],"Ice Armor":[2,"Versione migliore di Frost Armor, con resistenza al Gelo."],
"Mage Armor":[0,"Più resistenze e più rigenerazione del mana mentre lanci."],"Conjure Water":[0,"Crea acqua per recuperare mana."],
"Conjure Food":[0,"Crea cibo per recuperare salute."],"Fire Blast":[1,"Danno di Fuoco istantaneo."],"Comprehend Scroll":[0,"Ti permette di leggere pergamene speciali."],
"Study":[0,"Abilità di WoW Forever per studiare e imparare."],"Arcane Missiles":[0,"Canalizzi una raffica di missili Arcane."],
"Polymorph":[0,"Trasforma il nemico in una pecora per un po'. Si rompe se lo colpisci."],"Polymorph: Cow":[0,"Polymorph, ma in mucca."],
"Frost Nova":[2,"Congela sul posto i nemici vicini."],"Dampen Magic":[0,"Il bersaglio subisce meno danni magici ma riceve meno cure."],
"Amplify Magic":[0,"Il bersaglio subisce più danni magici ma riceve più cure."],"Slow Fall":[0,"Cadi lentamente e senza danni."],
"Arcane Explosion":[0,"Esplosione Arcane intorno a te."],"Flamestrike":[1,"Colonna di fuoco su un'area, con danni nel tempo."],
"Remove Lesser Curse":[0,"Rimuove una maledizione."],"Blink":[0,"Ti teletrasporti in avanti di qualche metro e ti liberi da stordimenti e blocchi."],
"Evocation":[0,"Canalizzi per recuperare molto mana."],"Mana Shield":[0,"Assorbe danni usando il mana."],"Fire Ward":[1,"Assorbe danni di Fuoco."],
"Frost Ward":[2,"Assorbe danni di Gelo."],"Blizzard":[2,"Canalizzi una tempesta di ghiaccio su un'area."],"Scorch":[1,"Danno di Fuoco veloce da lanciare."],
"Counterspell":[0,"Interrompe un incantesimo e blocca quella scuola di magia."],"Cone of Cold":[2,"Cono di gelo davanti a te: danni e rallentamento."],
"Frostfire Bolt":[2,"Dardo di gelo e fuoco: danni, rallentamento e bruciatura."],"Felfire":[1,"Incantesimo nuovo di WoW Forever."],
"Conjure Mana Agate":[0,"Crea una gemma che ridà mana."],"Conjure Mana Jade":[0,"Crea una gemma che ridà mana."],
"Conjure Mana Citrine":[0,"Crea una gemma che ridà mana."],"Conjure Mana Ruby":[0,"Crea una gemma che ridà mana."],
"Teleport: Orgrimmar":[0,"Ti teletrasporta a Orgrimmar."],"Teleport: Undercity":[0,"Ti teletrasporta a Undercity."],
"Teleport: Thunder Bluff":[0,"Ti teletrasporta a Thunder Bluff."],"Teleport: Dalaran":[0,"Ti teletrasporta a Dalaran."],
"Portal: Orgrimmar":[0,"Apre un portale per Orgrimmar per il gruppo."],"Portal: Undercity":[0,"Apre un portale per Undercity per il gruppo."],
"Portal: Thunder Bluff":[0,"Apre un portale per Thunder Bluff per il gruppo."],
}
TAL_MAGIE = ["Arcane Blast","Arcane Wrath","Pyroblast","Blast Wave","Ice Lance","Ice Barrier","Ice Block","Cold Snap","Presence of Mind","Arcane Power","Combustion"]
HINT = {
4: "Frostbolt diventa la tua magia principale: rallenta e fa danni.",
6: "Conjure Food e Conjure Water: non comprare più acqua.",
8: "Polymorph: neutralizza un secondo nemico mentre uccidi il primo.",
10: "Frost Nova: blocca i nemici e allontanati per continuare a lanciare.",
20: "Livello chiave: Blink, Evocation, Mana Shield e Blizzard. Teletrasporti per le città.",
22: "Scorch è veloce da lanciare: utile per finire i nemici.",
24: "Counterspell interrompe i caster nemici, fondamentale in PvP.",
26: "Cone of Cold: dopo Frost Nova finisci i gruppi di nemici.",
28: "Conjure Mana Agate: una gemma di mana gratis per i combattimenti lunghi.",
30: "Ice Armor e nuovi gradi di Fireball e Frostbolt.",
40: "Frostfire Bolt e i portali: la cavalcatura costa, metti da parte l'oro.",
50: "Teleport: Dalaran e nuovi gradi di tutte le magie principali.",
}
