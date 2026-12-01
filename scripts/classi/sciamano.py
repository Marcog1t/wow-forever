ALBERI = [["Elemental", "#69ccf0"], ["Enhancement", "#e0b85a"], ["Restoration", "#5fd35f"]]
T = [
["cnv","Convection",0,1,2,5,None,"spiral","Shock, Lightning Bolt e Chain Lightning costano il {10}% di mana in meno."],
["ccs","Concussion",0,1,3,5,None,"bolt","+{5}% ai danni di Lightning Bolt, Chain Lightning ed Earth Shock."],
["edv","Elemental Devastation",0,2,1,3,None,"star","I critici degli incantesimi danno +{9}% di critico in mischia per 10 s."],
["rev","Reverberation",0,2,2,5,None,"spiral","Ricarica degli Shock -{1} s."],
["eal","Elemental Alacrity",0,2,3,3,None,"bolt","Lightning Bolt e Chain Lightning si lanciano {0.5} s più in fretta."],
["cof","Call of Flame",0,2,4,3,None,"flame","+{15}% ai danni dei totem di Fuoco, Flame Shock e Fire Nova; Flame Shock dura {9} s in più."],
["efo","Elemental Focus",0,3,1,1,None,"star","10% di probabilità di Clearcasting dopo un incantesimo di danno: il prossimo costa zero mana."],
["ewa","Elemental Warding",0,3,2,3,None,"shield","-{10}% ai danni di Fuoco, Gelo e Natura subiti."],
["tbf","Trial by Fire",0,4,1,2,None,"flame","Fire Nova +{20}% di danni e {4} s di ricarica in meno; Magma Totem dura {20} s in più."],
["eys","Eye of the Storm",0,4,2,3,None,"eye","{70}% di probabilità che Lightning Bolt e Chain Lightning non perdano tempo di lancio quando subisci danni."],
["eab","Earthbound",0,4,4,1,None,"chain","Earthbind Totem blocca i nemici vicini per 5 s quando lo pianti."],
["ere","Elemental Reach",0,5,1,2,None,"hand","+{6} metri di gittata a Lightning Bolt, Chain Lightning e Fire Nova."],
["cot","Call of Thunder",0,5,2,1,None,"bolt","+5% di critico per Lightning Bolt e Chain Lightning."],
["lov","Lightning Overload",0,5,3,3,"eal","bolt","{30}% di probabilità che Lightning Bolt e Chain Lightning lancino un secondo colpo gratis a metà danno."],
["efu","Elemental Fury",0,6,3,5,"lov","star","+{100}% al bonus dei critici di totem Searing e Magma e degli incantesimi di Fuoco, Gelo e Natura."],
["lma","Lightning Mastery",0,7,2,1,"cot","bolt","Per 15 s Lightning Bolt si lancia 0,5 s più in fretta e Chain Lightning non ha ricarica."],
["egr","Earth's Grasp",1,1,1,2,None,"chain","+{50}% di salute a Stoneclaw Totem e +{20}% di raggio a Earthbind Totem."],
["tst","Thundering Strikes",1,1,2,5,None,"star","+{5}% di critico con tutti gli incantesimi e attacchi."],
["akn","Ancestral Knowledge",1,1,3,5,None,"gem","+{10}% di Intelletto."],
["gto","Guardian Totems",1,2,1,2,None,"shield","Stoneskin e Windwall Totem riducono il {20}% di danni in più; Grounding Totem -{2} s di ricarica."],
["mde","Mental Dexterity",1,2,2,3,None,"gem","Potenza d'attacco aumentata del {100}% del tuo Intelletto."],
["ils","Improved Lightning Shield",1,2,3,3,None,"bolt","+{15}% ai danni dei globi di Lightning Shield."],
["ewe","Elemental Weapons",1,3,1,3,None,"horn","Rockbiter +{20}%, Windfury +{40}%, Flametongue e Frostbrand +{15}% di danni."],
["sfo","Shamanistic Focus",1,3,3,1,None,"spiral","Shock e Lightning Shield costano il 45% di mana in meno."],
["ant","Anticipation",1,3,4,3,None,"shield","+{6}% di schivata."],
["tou","Toughness",1,4,1,5,None,"shield","+{10}% di Stamina."],
["flu","Flurry",1,4,2,5,"mde","bolt","Dopo un critico in mischia, +{30}% di velocità d'attacco per 3 colpi."],
["sst","Stormstrike",1,4,3,1,None,"bolt","Colpo istantaneo al 100% dell'arma; il prossimo Lightning Bolt, Chain Lightning o Earth Shock sul bersaglio fa +20%. Ricarica 8 s."],
["igw","Improved Ghost Wolf",1,4,4,2,None,"horn","Ghost Wolf si lancia {3} s più in fretta e funziona anche al chiuso."],
["swe","Spirit Weapons",1,5,1,1,None,"shield","Puoi parare; -30% di minaccia senza Rockbiter, +30% con Rockbiter."],
["mqu","Mental Quickness",1,5,2,2,None,"gem","Danni magici e cure aumentati fino al {30}% del tuo Intelletto."],
["iss","Improved Stormstrike",1,5,3,2,"sst","bolt","Stormstrike ti dà il 50% di rigenerazione del mana mentre lanci per 15 s ({100}%), e la sua ricarica si azzera quando schivi o pari."],
["mwe","Maelstrom Weapon",1,6,3,5,None,"spiral","Gli attacchi in mischia possono rendere il prossimo Lightning Bolt più veloce e meno costoso del 20%, fino a 5 volte."],
["rof","Rage of the Farseer",1,7,2,1,"mqu","flame","+30% di velocità d'attacco per 25 s."],
["ihw","Improved Healing Wave",2,1,2,5,None,"drop","Healing Wave si lancia {0.5} s più in fretta."],
["tfo","Tidal Focus",2,1,3,5,None,"drop","Cure -{5}% di mana e +{5}% di probabilità di colpire."],
["mfu","Mindfulness",2,2,1,3,None,"spiral","Il {50}% della rigenerazione del mana continua mentre lanci."],
["ngr","Natural Grace",2,2,2,3,None,"eye","-{15}% di minaccia dai tuoi incantesimi."],
["tot","Totemic Focus",2,2,3,5,None,"spiral","Totem -{25}% di mana."],
["irn","Improved Reincarnation",2,2,4,2,None,"gem","Reincarnation -{20} minuti di ricarica, +{4}% di salute massima e più salute e mana al ritorno."],
["ahe","Ancestral Healing",2,3,1,3,None,"shield","Dopo una cura critica, il bersaglio ha +{25}% di armatura per 15 s."],
["hfo","Healing Focus",2,3,2,3,None,"eye","{70}% di probabilità che le cure non perdano tempo di lancio quando subisci danni."],
["wsh","Water Shield",2,3,3,1,None,"drop","3 globi d'acqua: quando vieni colpito o fai un critico recuperi il 2% del mana massimo. Dura 10 minuti."],
["tma","Tidal Mastery",2,4,1,5,None,"star","+{5}% di critico per le cure."],
["rto","Restorative Totems",2,4,2,5,None,"drop","Mana Spring Totem +{25}%, Healing Stream Totem +{50}%."],
["mtt","Mana Tide Totem",2,4,3,1,None,"drop","Totem che per 12 s ridà 88 mana ogni 3 s al gruppo vicino."],
["hwa","Healing Way",2,5,2,3,None,"drop","+{25}% alle cure di Healing Wave."],
["nsw","Nature's Swiftness",2,5,3,1,None,"star","Il prossimo incantesimo di Natura diventa istantaneo."],
["pur","Purification",2,6,3,5,None,"drop","+{10}% all'efficacia delle cure."],
["rip","Riptide",2,7,2,1,"hwa","drop","Cura 445 in 15 s e rende Chain Heal più forte del 25% su quel bersaglio."],
]
BUILD = "Thundering Strikes*5,Mental Dexterity*3,Improved Lightning Shield*2,Elemental Weapons*3,Shamanistic Focus,Anticipation,Stormstrike,Improved Ghost Wolf*2,Flurry*2,Improved Stormstrike*2,Mental Quickness*2,Spirit Weapons,Concussion*5,Elemental Devastation*3,Call of Flame*3,Elemental Focus,Convection*3,Trial by Fire*2,Earthbound,Tidal Focus*5,Mindfulness*3"
TRAINER = """1|Lightning Bolt, Rockbiter Weapon, Healing Wave|
4|Earth Shock, Stoneskin Totem (missione)|
6|Earthbind Totem|Healing Wave 2
8|Stoneclaw Totem, Lightning Shield|Lightning Bolt 2, Earth Shock 2, Rockbiter Weapon 2
10|Flame Shock, Searing Totem (missione), Flametongue Weapon, Strength of Earth Totem|
12|Fire Nova, Purge, Ancestral Spirit|Healing Wave 3
14||Lightning Bolt 3, Earth Shock 3, Stoneskin Totem 2
16|Cure Poison|Rockbiter Weapon 3, Lightning Shield 2
18|Tremor Totem|Stoneclaw Totem 2, Flame Shock 2, Flametongue Weapon 2, Healing Wave 4
20|Call of the Elements, Frost Shock, Totemic Recall, Frostbrand Weapon, Ghost Wolf, Healing Stream Totem (missione), Lesser Healing Wave|Lightning Bolt 4, Searing Totem 2
22|Totemic Call, Water Breathing, Cure Disease, Poison Cleansing Totem|Fire Nova 2
24|Frost Resistance Totem|Earth Shock 4, Rockbiter Weapon 4, Stoneskin Totem 3, Lightning Shield 3, Strength of Earth Totem 2, Healing Wave 5, Ancestral Spirit 2
26|Magma Totem, Far Sight, Mana Spring Totem|Lightning Bolt 5, Flametongue Weapon 3
28|Fire Resistance Totem, Flametongue Totem, Water Walking|Stoneclaw Totem 3, Flame Shock 3, Frostbrand Weapon 2, Lesser Healing Wave 2
30|Call of the Ancestors, Astral Recall, Grounding Totem, Nature Resistance Totem, Windfury Weapon, Reincarnation|Searing Totem 3, Healing Stream Totem 2
32|Chain Lightning, Windfury Totem|Lightning Bolt 6, Fire Nova 3, Purge 2, Lightning Shield 4, Healing Wave 6
34|Sentry Totem|Frost Shock 2, Rockbiter Weapon 5, Stoneskin Totem 4
36|Windwall Totem|Earth Shock 5, Magma Totem 2, Flametongue Weapon 4, Ancestral Spirit 3, Lesser Healing Wave 3, Mana Spring Totem 2
38|Disease Cleansing Totem|Lightning Bolt 7, Stoneclaw Totem 4, Strength of Earth Totem 3, Frostbrand Weapon 3, Frost Resistance Totem 2, Flametongue Totem 2, Mana Tide Totem 2
40|Call of the Spirits, Chain Heal|Flame Shock 4, Searing Totem 4, Chain Lightning 2, Lightning Shield 5, Windfury Weapon 2, Healing Wave 7, Healing Stream Totem 3, Riptide
42|Grace of Air Totem|Fire Nova 4, Fire Resistance Totem 2, Windfury Totem 2
44||Lightning Bolt 8, Rockbiter Weapon 6, Stoneskin Totem 5, Nature Resistance Totem 2, Lesser Healing Wave 4
46||Frost Shock 3, Magma Totem 3, Flametongue Weapon 5, Windwall Totem 2, Mana Spring Totem 3, Chain Heal 2
48||Earth Shock 6, Stoneclaw Totem 5, Chain Lightning 3, Lightning Shield 6, Frostbrand Weapon 4, Flametongue Totem 3, Healing Wave 8, Ancestral Spirit 4, Mana Tide Totem 3
50||Lightning Bolt 9, Searing Totem 5, Windfury Weapon 3, Healing Stream Totem 4, Riptide 2
52||Flame Shock 5, Fire Nova 5, Strength of Earth Totem 4, Windfury Totem 3, Lesser Healing Wave 5
54||Rockbiter Weapon 7, Stoneskin Totem 6, Frost Resistance Totem 3, Chain Heal 3
56||Lightning Bolt 10, Magma Totem 4, Chain Lightning 4, Lightning Shield 7, Flametongue Weapon 6, Windwall Totem 3, Grace of Air Totem 2, Healing Wave 9, Mana Spring Totem 4
58||Stoneclaw Totem 6, Frost Shock 4, Frostbrand Weapon 5, Fire Resistance Totem 3, Flametongue Totem 4, Mana Tide Totem 4
60||Earth Shock 7, Flame Shock 6, Searing Totem 6, Strength of Earth Totem 5, Nature Resistance Totem 3, Windfury Weapon 4, Grace of Air Totem 3, Healing Wave 10, Ancestral Spirit 5, Healing Stream Totem 5, Lesser Healing Wave 6, Riptide 3"""
MAGIE = {
"Lightning Bolt":[0,"Fulmine sul bersaglio: la tua magia di danno principale."],"Chain Lightning":[0,"Fulmine che salta su più nemici."],
"Earth Shock":[0,"Danno istantaneo che interrompe un incantesimo."],"Flame Shock":[0,"Danno di Fuoco subito e nel tempo."],
"Frost Shock":[0,"Danno di Gelo che rallenta molto il bersaglio."],"Fire Nova":[0,"Esplosione di fuoco intorno a te."],
"Purge":[0,"Toglie effetti magici utili al nemico."],"Lightning Shield":[1,"Globi elettrici che colpiscono chi ti attacca."],
"Rockbiter Weapon":[1,"Incanta l'arma: più minaccia e più potenza."],"Flametongue Weapon":[1,"Incanta l'arma: i colpi fanno danni di Fuoco extra."],
"Frostbrand Weapon":[1,"Incanta l'arma: i colpi possono rallentare e fare danni di Gelo."],"Windfury Weapon":[1,"Incanta l'arma: probabilità di attacchi extra. Ottimo per Enhancement."],
"Ghost Wolf":[1,"Ti trasformi in lupo: corri più veloce."],"Healing Wave":[2,"Cura forte su un bersaglio."],"Lesser Healing Wave":[2,"Cura veloce."],
"Chain Heal":[2,"Cura che salta su più alleati."],"Ancestral Spirit":[2,"Riporta in vita un alleato fuori dal combattimento."],
"Reincarnation":[2,"Ti rialzi da solo dopo la morte (serve un Ankh)."],"Cure Poison":[2,"Rimuove un veleno."],"Cure Disease":[2,"Rimuove una malattia."],
"Water Breathing":[2,"Respiri sott'acqua."],"Water Walking":[2,"Cammini sull'acqua."],"Far Sight":[0,"Guardi lontano."],"Astral Recall":[2,"Ti riporta alla tua locanda."],
"Stoneskin Totem":[1,"Totem di Terra: meno danni fisici al gruppo."],"Earthbind Totem":[0,"Totem di Terra: rallenta i nemici vicini."],
"Stoneclaw Totem":[1,"Totem di Terra che attira i nemici su di sé."],"Strength of Earth Totem":[1,"Totem di Terra: più Forza al gruppo."],
"Tremor Totem":[2,"Totem di Terra: libera il gruppo da paura e sonno."],"Searing Totem":[0,"Totem di Fuoco che colpisce un nemico vicino."],
"Magma Totem":[0,"Totem di Fuoco che danneggia i nemici intorno."],"Flametongue Totem":[1,"Totem di Fuoco: incanta le armi del gruppo."],
"Frost Resistance Totem":[2,"Totem di Fuoco: resistenza al Gelo."],"Fire Resistance Totem":[2,"Totem d'Acqua: resistenza al Fuoco."],
"Healing Stream Totem":[2,"Totem d'Acqua che cura il gruppo nel tempo."],"Mana Spring Totem":[2,"Totem d'Acqua che ridà mana al gruppo."],
"Poison Cleansing Totem":[2,"Totem d'Acqua che toglie veleni."],"Disease Cleansing Totem":[2,"Totem d'Acqua che toglie malattie."],
"Grounding Totem":[1,"Totem d'Aria che assorbe un incantesimo nemico."],"Nature Resistance Totem":[2,"Totem d'Aria: resistenza alla Natura."],
"Windfury Totem":[1,"Totem d'Aria: attacchi extra per il gruppo in mischia."],"Grace of Air Totem":[1,"Totem d'Aria: più Agilità al gruppo."],
"Windwall Totem":[1,"Totem d'Aria: meno danni dagli attacchi a distanza."],"Sentry Totem":[0,"Totem d'Aria per guardare intorno."],
"Call of the Elements":[2,"Pianta più totem insieme."],"Call of the Ancestors":[2,"Pianta più totem insieme (seconda serie)."],
"Call of the Spirits":[2,"Pianta più totem insieme (terza serie)."],"Totemic Recall":[2,"Ritira i totem e recuperi parte del mana."],
"Totemic Call":[2,"Ritira i totem."],
}
TAL_MAGIE = ["Stormstrike","Mana Tide Totem","Riptide","Water Shield","Nature's Swiftness","Lightning Mastery","Rage of the Farseer","Elemental Focus"]
HINT = {
4: "Earth Shock interrompe gli incantesimi: usalo sui caster.",
8: "Lightning Shield e i primi totem di Terra.",
10: "Fai la missione del Totem di Fuoco per Searing Totem; Flametongue Weapon per più danni.",
12: "Purge toglie i buff ai nemici, Ancestral Spirit resuscita.",
18: "Tremor Totem: liberi il gruppo da paura e sonno, ottimo contro Warlock e Priest.",
20: "Livello chiave: Ghost Wolf per muoverti più in fretta, Frost Shock e la missione del Totem d'Acqua.",
26: "Mana Spring Totem e Magma Totem.",
28: "Flametongue Totem e Water Walking.",
30: "Windfury Weapon: il grande salto di danno per Enhancement. Reincarnation e Astral Recall.",
32: "Chain Lightning e Windfury Totem per il gruppo.",
40: "Chain Heal e cavalcatura: metti da parte l'oro.",
42: "Grace of Air Totem per i compagni in mischia.",
}
