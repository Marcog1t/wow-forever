"""Dati del Paladino di WoW Forever.
Talenti: nomi, gradi e righe da guildorder.com e timesaver.gg (concordano), prerequisiti da allthings.how.
Le colonne non sono pubblicate da nessuna fonte: disposizione proposta, coerente con le frecce.
Maestro: conquestcapped.com. Build: ordine dei talenti di Method (Retribution, poi Holy)."""
ALBERI = [["Holy", "#f0d36c"], ["Protection", "#7aa7ff"], ["Retribution", "#e2574c"]]
T = [
["spf","Spiritual Focus",0,1,2,5,None,"eye","{70}% di probabilità che Flash of Light, Holy Light e Light's Vigil non perdano tempo di lancio quando subisci danni."],
["dst","Divine Strength",0,1,3,5,None,"hand","+{10}% di Forza."],
["hli","Healing Light",0,2,1,3,None,"drop","+{12}% alle cure di Holy Light, Flash of Light e Holy Shock."],
["rev","Reverence",0,2,2,2,None,"spiral","Il {30}% della rigenerazione del mana continua mentre lanci."],
["ise","Improved Seals",0,2,3,5,None,"rune","+{15}% ai danni di Seal e Judgement."],
["pup","Purifying Power",0,2,4,2,None,"star","Cleanse e Purify costano il {20}% di mana in meno; ricarica di Exorcism e Holy Wrath -{33}%."],
["dfa","Divine Favor",0,3,1,1,None,"star","Il prossimo Flash of Light, Holy Light o Holy Shock è un critico sicuro."],
["ill","Illumination",0,3,2,5,"rev","gem","I critici delle tue cure ti ridanno il {50}% del costo base in mana."],
["hco","Holy Conduit",0,3,3,2,None,"spiral","Consecration, Holy Wrath, Exorcism e Hammer of Wrath costano il {40}% di mana in meno."],
["dpr","Divine Precision",0,4,1,2,None,"eye","+{8}% di probabilità di colpire con le magie Holy; Silence su di te dura il {20}% in meno."],
["inl","Infusion of Light",0,4,2,2,None,"bolt","I critici di Holy Shock e Flash of Light accorciano di {1.0} s il prossimo Holy Light (entro 15 s)."],
["oat","Oath of Light",0,4,3,1,None,"shield","Giuramento protettivo su un alleato per 5 minuti: aumenta le cure che riceve."],
["cgr","Consecrated Ground",0,5,1,2,None,"flame","+{10}% di danni Holy contro i primi 4 nemici che entrano nella tua Consecration."],
["hsh","Holy Shock",0,5,2,1,None,"bolt","Colpo di luce: danni Holy a un nemico oppure cura un alleato."],
["bli","Boundless Light",0,5,3,2,"hsh","star","+{30}% di critico per Holy Shock sugli alleati che non hanno Oath of Light."],
["hpo","Holy Power",0,6,3,5,None,"star","+{50}% al bonus dei critici delle cure Holy."],
["lvi","Light's Vigil",0,7,2,1,"hsh","drop","Veglia su un alleato per 30 s: il prossimo Holy Shock su di lui non ha ricarica e cura tutto il gruppo."],
["din","Divine Intellect",1,1,2,5,None,"gem","+{10}% di Intelletto."],
["red","Redoubt",1,1,3,5,None,"shield","Quando ti colpiscono in mischia puoi ottenere +{30}% di probabilità di bloccare per 10 s o 5 blocchi."],
["pre","Precision",1,2,1,3,None,"eye","+{3}% di probabilità di colpire."],
["gfa","Guardian's Favor",1,2,2,2,None,"hand","Ricarica di Blessing of Protection -{2} min; Blessing of Freedom dura {6} s in più."],
["sdu","Sacred Duty",1,2,4,2,None,"shield","Ricarica di Divine Shield, Divine Protection e Templar's Bulwark -{60} s; Forbearance dura {10} s in meno."],
["tbu","Templar's Bulwark",1,3,1,1,None,"shield","Scudo che assorbe danni pari al 100% della tua salute massima per 8 s. Applica Forbearance."],
["ihj","Improved Hammer of Justice",1,3,2,3,None,"chain","Ricarica di Hammer of Justice -{15} s."],
["ssp","Shield Specialization",1,3,3,2,"red","shield","Lo scudo assorbe il {30}% di danni in più quando blocchi; ogni blocco ti ridà il {4}% del mana."],
["tou","Toughness",1,3,4,5,None,"shield","+{10}% all'armatura degli oggetti."],
["sju","Swift Judgement",1,4,1,1,"tbu","rune","Giudichi un nemico con l'energia del Seal senza consumarlo."],
["irf","Improved Righteous Fury",1,4,2,3,None,"flame","Con Righteous Fury attiva subisci il {9}% di danni in meno."],
["ant","Anticipation",1,4,3,5,None,"shield","+{20} alla Difesa."],
["sto","Stoicism",1,5,1,2,None,"chain","Stordimenti e charme su di te durano il {20}% in meno."],
["hsd","Holy Shield",1,5,2,1,None,"shield","+30% di probabilità di bloccare per 10 s; ogni blocco fa danni Holy all'attaccante. 4 cariche."],
["rec","Reckoning",1,5,3,5,None,"horn","Dopo un blocco o un critico subito puoi ottenere attacchi extra, fino a {4} accumulati."],
["icr","Iron Creed",1,6,3,3,None,"shield","+{30}% di minaccia con Holy Strike; con Righteous Fury attiva subisci il {6}% di danni in meno per 6 s."],
["shw","Shieldsworn",1,7,2,1,"hsd","shield","Holy Strike ha 4 s di ricarica in meno e usa lo scudo: attiva Holy Shield e Shield Specialization e ti fa bloccare anche le magie per 6 s."],
["dfl","Deflection",2,1,2,5,None,"shield","+{5}% di probabilità di parare."],
["ben","Benediction",2,1,3,5,None,"spiral","Magie istantanee e abilità costano il {10}% di mana in meno."],
["iju","Improved Judgement",2,2,1,2,None,"rune","Ricarica di Judgement -{2} s."],
["con","Conviction",2,2,2,3,None,"star","+{6}% di critico per magie e attacchi."],
["sjd","Sanctified Judgement",2,2,3,3,None,"rune","Judgement ti ridà sempre il {60}% del costo in mana del Seal giudicato."],
["vin","Vindication",2,3,1,3,None,"skull","I tuoi colpi in mischia possono ridurre il potere d'attacco del bersaglio per 30 s."],
["unf","Unyielding Faith",2,3,2,2,None,"moon","Paura e disorientamento su di te durano il {30}% in meno."],
["soc","Seal of Command",2,3,3,1,None,"rune","Seal che a volte infligge danni Holy extra pari al 70% del danno dell'arma; il suo Judgement fa il doppio contro bersagli storditi o inabili."],
["poj","Pursuit of Justice",2,3,4,2,None,"hand","+{15}% di velocità di movimento, anche in sella."],
["efe","Eye for an Eye",2,4,1,2,None,"eye","I critici che subisci rimandano all'attaccante il {10}% del danno (al massimo il 50% della tua salute)."],
["sar","Sacred Arbiter",2,4,2,1,None,"horn","+20% ai danni di Holy Strike, che rinnova anche gli effetti di Judgement sul bersaglio."],
["thw","Two-Handed Weapon Specialization",2,4,4,3,None,"horn","Con un'arma a due mani +{6}% di danni fisici e Holy e -{20}% di minaccia."],
["tev","Turn Evil",2,5,1,2,None,"skull","Turn Undead si lancia {1.0} s più in fretta, ha {10} s di ricarica in meno e funziona anche sui Demoni."],
["rep","Repentance",2,5,2,1,None,"moon","Rende inabile un Umanoide fino a 6 s; qualsiasi danno lo risveglia."],
["ven","Vengeance",2,5,3,3,"soc","flame","Dopo un critico non periodico +{3}% di danni fisici e Holy per 30 s, fino a 5 volte."],
["cot","Champion of the Light",2,6,3,5,None,"star","Danno magico aumentato fino al {60}% del tuo Intelletto; Hammer of Wrath si lancia {1.0} s più in fretta."],
["usw","Unsealed Wrath",2,7,2,1,"rep","rune","I tuoi attacchi in mischia accumulano il Seal attivo per 15 s, fino a 3 cariche."],
]
BUILD = "Benediction*5,Sanctified Judgement*3,Improved Judgement*2,Pursuit of Justice*2,Seal of Command,Conviction*3,Sacred Arbiter,Two-Handed Weapon Specialization*3,Vengeance*3,Repentance,Unyielding Faith,Champion of the Light*5,Unsealed Wrath,Divine Strength*5,Improved Seals*5,Holy Conduit*2,Deflection*5,Vindication*3"

# Maestro (conquestcapped.com): nome, livello, gradi successivi "grado:livello"
_ABILITA = """Holy Light|1|2:6 3:14 4:22 5:30 6:38 7:46 8:54 9:60
Seal of Righteousness|1|2:10 3:18 4:26 5:34 6:42 7:50 8:58
Devotion Aura|1|2:10 3:20 4:30 5:40 6:50 7:60
Blessing of Might|4|2:12 3:22 4:32 5:42 6:52 7:60
Judgement|4|
Divine Protection|6|2:18
Holy Strike|6|2:12 3:20 4:28 5:36 6:44 7:52 8:60
Seal of the Crusader|6|2:12 3:22 4:32 5:42 6:52
Purify|8|
Hammer of Justice|8|2:24 3:40 4:54
Lay on Hands|10|2:30 3:50
Blessing of Protection|10|2:24 3:38
Righteous Fury|10|
Seal of Fury|10|2:18 3:26 4:34 5:42 6:50 7:58
Redemption|12|2:24 3:36 4:48 5:60
Blessing of Wisdom|14|2:24 3:34 4:44 5:54 6:60
Retribution Aura|16|2:26 3:36 4:46 5:56
Blessing of Freedom|18|
Consecration|20|2:30 3:40 4:50 5:60
Exorcism|20|2:28 3:36 4:44 5:52 6:60
Flash of Light|20|2:26 3:34 4:42 5:50 6:58
Voice of Truth|20|
Blessing of Kings|20|
Concentration Aura|22|
Seal of Justice|22|
Turn Undead|24|2:38 3:52
Shadow Resistance Aura|28|2:40 3:52
Seal of Light|30|2:40 3:50 4:60
Divine Intervention|30|
Frost Resistance Aura|32|2:44 3:56
Divine Shield|34|2:50
Fire Resistance Aura|36|2:48 3:60
Seal of Wisdom|38|2:48 3:58
Hammer of the Righteous|40|
Summon Warhorse (missione)|40|
Cleanse|42|
Hammer of Wrath|44|2:52 3:60
Blessing of Sacrifice|46|2:54
Holy Wrath|50|2:60
Greater Blessing of Might|52|2:60
Greater Blessing of Wisdom|54|2:60
Greater Blessing of Kings|60|"""
# Magie dei talenti: il grado 1 viene dal talento, i successivi dal maestro
_TALENTO = {"Seal of Command": (20, "2:30 3:40 4:50 5:60"), "Holy Shock": (30, "2:40 3:48 4:56"),
            "Holy Shield": (30, "2:40 3:50 4:60"), "Light's Vigil": (40, "2:50 3:60")}


def _trainer():
    t = {}
    def voce(l, i, x):
        t.setdefault(l, [[], []])[i].append(x)
    for riga in _ABILITA.splitlines():
        nome, l, gradi = riga.split('|')
        voce(int(l), 0, nome)
        for g in gradi.split():
            n, lv = g.split(':')
            voce(int(lv), 1, f"{nome} {n}")
    for nome, (l, gradi) in _TALENTO.items():
        voce(l, 1, nome)
        for g in gradi.split():
            n, lv = g.split(':')
            voce(int(lv), 1, f"{nome} {n}")
    return {l: [', '.join(a), ', '.join(b)] for l, (a, b) in sorted(t.items())}


TRAINER = _trainer()
MAGIE = {
"Holy Light":[0,"Cura lenta ma potente. La tua cura principale fuori dal combattimento."],
"Flash of Light":[0,"Cura veloce e poco costosa, per rabboccare la salute durante il combattimento."],
"Seal of Righteousness":[0,"Seal che aggiunge danni Holy a ogni colpo. Il Seal base per livellare."],
"Devotion Aura":[1,"Aura: più armatura per tutto il gruppo."],
"Blessing of Might":[2,"Benedizione: più potere d'attacco per 5 minuti."],
"Judgement":[2,"Scarica il Seal attivo sul nemico per un effetto o danni extra. Un solo Judgement attivo per Paladino."],
"Divine Protection":[1,"Per qualche secondo subisci molti meno danni. Applica Forbearance."],
"Holy Strike":[2,"Nuova in WoW Forever: colpo istantaneo con l'arma che fa anche danni Holy."],
"Seal of the Crusader":[2,"Seal che aumenta la velocità d'attacco e il potere d'attacco; il Judgement rende il nemico più vulnerabile al Sacro."],
"Purify":[0,"Rimuove un veleno e una malattia."],
"Hammer of Justice":[1,"Stordisce il nemico per qualche secondo. Ottimo anche per interrompere."],
"Lay on Hands":[0,"Ridà tutta la salute al bersaglio, ma consuma tutto il tuo mana. Lunga ricarica."],
"Blessing of Protection":[1,"Rende un alleato immune agli attacchi fisici per qualche secondo."],
"Righteous Fury":[1,"Più minaccia con le magie Holy: serve per fare da tank."],
"Seal of Fury":[1,"Nuovo in WoW Forever: Seal pensato per il tank, aumenta la minaccia."],
"Redemption":[0,"Riporta in vita un alleato morto, fuori dal combattimento."],
"Blessing of Wisdom":[0,"Benedizione: il bersaglio rigenera mana più in fretta."],
"Retribution Aura":[2,"Aura: chi colpisce in mischia te o il gruppo subisce danni Holy."],
"Blessing of Freedom":[1,"Libera dagli effetti di rallentamento e immobilizzazione."],
"Consecration":[0,"Consacra il terreno intorno a te: danni Holy nel tempo ai nemici vicini. In Forever non serve più il talento."],
"Exorcism":[0,"Grandi danni Holy contro Non morti e Demoni."],
"Voice of Truth":[0,"Nuova in WoW Forever."],
"Blessing of Kings":[1,"Benedizione: +10% a tutte le statistiche. In Forever si impara dal maestro."],
"Concentration Aura":[1,"Aura: meno interruzioni ai lanci quando subisci danni."],
"Seal of Justice":[1,"Seal che può impedire al nemico di fuggire."],
"Turn Undead":[0,"Fa fuggire un Non morto per qualche secondo."],
"Shadow Resistance Aura":[1,"Aura: resistenza all'Ombra per il gruppo."],
"Frost Resistance Aura":[1,"Aura: resistenza al Gelo per il gruppo."],
"Fire Resistance Aura":[1,"Aura: resistenza al Fuoco per il gruppo."],
"Seal of Light":[0,"Seal: i tuoi colpi possono curarti."],
"Seal of Wisdom":[0,"Seal: i tuoi colpi possono ridarti mana."],
"Divine Intervention":[1,"Sacrifichi te stesso per proteggere un alleato, che può poi riportarti in vita."],
"Divine Shield":[1,"Immune a tutti i danni per qualche secondo. Applica Forbearance."],
"Hammer of the Righteous":[1,"Nuovo in WoW Forever: colpo che fa danni anche ai nemici vicini. Utile da tank."],
"Summon Warhorse":[2,"Cavalcatura del Paladino, da una missione di classe al livello 40."],
"Cleanse":[0,"Rimuove un veleno, una malattia e un effetto magico."],
"Hammer of Wrath":[2,"Colpo a distanza contro nemici con poca salute: ottimo per finirli."],
"Blessing of Sacrifice":[1,"Trasferisci su di te parte dei danni subiti da un alleato."],
"Holy Wrath":[0,"Danni Holy a tutti i Non morti e Demoni vicini."],
"Greater Blessing of Might":[2,"Blessing of Might su tutti gli alleati della stessa classe, per 15 minuti."],
"Greater Blessing of Wisdom":[0,"Blessing of Wisdom su tutti gli alleati della stessa classe, per 15 minuti."],
"Greater Blessing of Kings":[1,"Blessing of Kings su tutti gli alleati della stessa classe, per 15 minuti."],
}
TAL_MAGIE = ["Seal of Command","Holy Shock","Holy Shield","Light's Vigil","Divine Favor","Oath of Light","Templar's Bulwark","Swift Judgement","Repentance"]
HINT = {
4: "Judgement e Blessing of Might: giudica il Seal all'inizio del combattimento.",
6: "Holy Strike, nuova in Forever: il tuo colpo principale.",
8: "Hammer of Justice: stordisci il nemico che scappa o che lancia una magia.",
10: "Lay on Hands, Righteous Fury e Seal of Fury. Primo talento.",
20: "Livello chiave: Consecration, Flash of Light, Exorcism e Blessing of Kings.",
22: "Seal of Justice e Concentration Aura.",
30: "Seal of Light per curarti mentre combatti.",
34: "Divine Shield: il tuo salvavita.",
40: "Summon Warhorse con una missione di classe e Hammer of the Righteous.",
44: "Hammer of Wrath: finisci i nemici con poca salute a distanza.",
50: "Holy Wrath e nuovi gradi di Consecration e Lay on Hands.",
}
