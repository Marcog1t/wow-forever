ALBERI = [["Arms", "#c79c6e"], ["Fury", "#e2574c"], ["Protection", "#7aa7ff"]]
T = [
["ihs","Improved Heroic Strike",0,1,1,3,None,"horn","Heroic Strike costa {3} di Rage in meno."],
["dfl","Deflection",0,1,2,5,None,"shield","+{5}% di probabilità di parare."],
["ird","Improved Rend",0,1,3,3,None,"drop","+{35}% ai danni di sanguinamento di Rend."],
["ich","Improved Charge",0,2,1,2,None,"bolt","Charge genera {6} di Rage in più."],
["itm","Improved Tactical Mastery",0,2,2,3,None,"spiral","Cambiando postura conservi fino a {15} di Rage in più."],
["iop","Improved Overpower",0,2,4,2,None,"star","+{50}% di critico per Overpower."],
["ang","Anger Management",0,3,2,1,"itm","flame","+1 Rage ogni 3 s in combattimento e -30% di Rage persa fuori dal combattimento."],
["dwo","Deep Wounds",0,3,3,3,"ird","drop","I tuoi critici fanno sanguinare: {60}% del danno medio dell'arma in 12 s."],
["sps","Spearing Strike",0,4,1,1,None,"horn","Colpo brutale al 75% del danno dell'arma, +75% contro Giganti, Draghi e bersagli in sella (che vengono disarcionati)."],
["thw","Two-Handed Weapon Specialization",0,4,2,3,None,"horn","+{6}% di danni con le armi a due mani."],
["imp","Impale",0,4,3,2,"dwo","star","+{20}% al bonus dei critici delle tue abilità."],
["btr","Bloodthrill",0,5,1,2,None,"drop","Gli attacchi della mano principale contro chi ha Rend hanno il {20}% di probabilità di attivare Overpower."],
["sws","Sweeping Strikes",0,5,2,1,None,"spiral","I prossimi 5 attacchi in mischia colpiscono anche un nemico vicino."],
["wpm","Weaponmaster",0,5,3,5,None,"horn","Bonus secondo l'arma. Ascia/asta: +{5}% di critico. Mazza/bastone: ignori il {15}% dell'armatura. Spada: {5}% di probabilità di un attacco extra."],
["isl","Improved Slam",0,6,1,2,None,"bolt","Ricarica di Slam -{5} s, lancio -{0.5} s; Slam non interrompe più il colpo in mischia."],
["iha","Improved Hamstring",0,6,3,3,None,"chain","{15}% di probabilità che Hamstring blocchi il bersaglio per 5 s."],
["mst","Mortal Strike",0,7,2,1,"sws","skull","Colpo con il danno dell'arma più 85; le cure sul bersaglio sono ridotte del 50% per 10 s."],
["bvo","Booming Voice",1,1,2,5,None,"horn","Grida con area più ampia del {50}% e costo in Rage di Shout e Howl ridotto del {25}%."],
["cru","Cruelty",1,1,3,5,None,"star","+{5}% di critico in mischia."],
["lra","Lingering Rage",1,2,2,5,None,"flame","La Rage inizia a calare {10} s più tardi dopo il combattimento."],
["unw","Unbridled Wrath",1,2,3,5,None,"flame","{60}% di probabilità di 1 Rage in più quando colpisci in mischia."],
["fpr","Furious Precision",1,3,1,3,None,"eye","+{10}% di probabilità di colpire con la mano secondaria."],
["pho","Piercing Howl",1,3,2,1,None,"horn","Stordisce i nemici entro 10 metri: -50% di velocità per 6 s."],
["bcr","Blood Craze",1,3,3,3,None,"drop","Recuperi il {3}% della salute in 6 s dopo un critico subito o un colpo oltre il 20% della salute."],
["enr","Enrage",1,3,4,5,None,"flame","{30}% di probabilità, quando vieni colpito, di fare il 10% di danni fisici in più per 12 s."],
["dws","Dual Wield Specialization",1,4,1,5,None,"horn","+{25}% di danni con la mano secondaria e +{50}% di Rage dai suoi attacchi."],
["rsw","Reckless Swings",1,4,2,1,None,"flame","I prossimi 4 attacchi in mischia generano 5 Rage in più. Dura 8 s."],
["iex","Improved Execute",1,4,4,2,None,"skull","Execute costa {5} di Rage in meno."],
["ibr","Improved Berserker Rage",1,5,1,2,None,"flame","Berserker Rage dà subito {10} di Rage e ha il {100}% di probabilità di togliere i rallentamenti."],
["dwi","Death Wish",1,5,2,1,None,"skull","+20% di danni fisici e immunità alla paura, ma subisci il 5% di danni in più. Dura 30 s."],
["gdr","Gore Drinker",1,5,3,2,"bcr","drop","Enrage, Berserker Rage, Bloodrage, Death Wish e Bloodthirst: i 3 attacchi successivi ti curano del {1}% della salute massima."],
["iin","Improved Intercept",1,5,4,2,None,"bolt","Ricarica di Intercept -{10} s."],
["iww","Improved Whirlwind",1,6,1,2,None,"spiral","Ricarica di Whirlwind -{2} s e +{30}% di danni al nemico più vicino."],
["flu","Flurry",1,6,3,3,None,"bolt","Dopo un critico in mischia, +{30}% di velocità d'attacco per 3 colpi."],
["bth","Bloodthirst",1,7,2,1,"dwi","drop","Attacco istantaneo: 45% della potenza d'attacco più 30, e +10% di velocità di movimento per 10 s."],
["ibl","Improved Bloodrage",2,1,1,2,None,"flame","+{50}% alla Rage generata da Bloodrage."],
["shs","Shield Specialization",2,1,2,5,None,"shield","+{5}% di probabilità di bloccare con lo scudo e 5 Rage ogni volta che blocchi."],
["iwi","Iron Will",2,1,3,5,None,"shield","Stordimenti e paure durano il {15}% in meno su di te."],
["ant","Anticipation",2,2,1,5,None,"shield","+{20} alla Difesa."],
["irv","Improved Revenge",2,2,3,3,None,"horn","+{60}% ai danni di Revenge."],
["itc","Improved Thunder Clap",2,2,4,3,None,"bolt","Thunder Clap costa {6} di Rage in meno."],
["lst","Last Stand",2,3,1,1,None,"gem","Ottieni per 20 s il 30% della salute massima; poi la perdi."],
["mod","Master of Defense",2,3,2,2,"shs","shield","Con lo scudo: {100}% di probabilità di 5 Rage quando schivi o pari."],
["idi","Improved Disarm",2,3,3,3,None,"hand","Ricarica di Disarm -{20} s."],
["dfi","Defiance",2,3,4,3,None,"eye","In Defensive Stance con lo scudo generi il {20}% di minaccia in più."],
["isa","Improved Sunder Armor",2,4,1,3,None,"horn","Sunder Armor costa {3} di Rage in meno."],
["vgd","Vanguard",2,4,2,1,None,"bolt","Puoi usare Charge in Defensive Stance."],
["isb","Improved Shield Bash",2,4,3,2,None,"shield","Shield Bash silenzia il bersaglio per 3 s ({100}% di probabilità)."],
["isw","Improved Shield Wall",2,5,1,2,None,"shield","Ricarica di Shield Wall -{11} minuti."],
["cbl","Concussion Blow",2,5,2,1,None,"star","Stordisce il bersaglio per 5 s."],
["fra","Focused Rage",2,5,3,3,None,"flame","Le abilità offensive costano {3} di Rage in meno."],
["bas","Bastion",2,6,3,5,None,"shield","Con lo scudo fai il {10}% di danni in più."],
["ssl","Shield Slam",2,7,2,1,"cbl","shield","Colpo di scudo da 421 a 439 danni (più il valore di blocco), 50% di probabilità di togliere un effetto magico, tanta minaccia."],
]
BUILD = "Improved Rend*3,Deflection*2,Improved Overpower*2,Improved Tactical Mastery*3,Anger Management,Deep Wounds*3,Improved Charge,Two-Handed Weapon Specialization*3,Spearing Strike,Improved Charge,Sweeping Strikes,Bloodthrill*2,Weaponmaster*2,Improved Slam*2,Weaponmaster*3,Mortal Strike,Cruelty*5,Lingering Rage*5,Enrage*5,Deflection*3,Improved Bloodrage*2"
TRAINER = """1|Battle Stance, Heroic Strike, Battle Shout|
4|Charge, Rend|
6|Thunder Clap|
8|Hamstring|Heroic Strike 2
10|Bloodrage, Defensive Stance (missione), Sunder Armor, Taunt|Rend 2
12|Overpower, Shield Bash|Battle Shout 2
14|Tactical Mastery, Demoralizing Shout, Revenge|
16|Mocking Blow, Shield Block|Heroic Strike 3
18|Disarm|Thunder Clap 2
20|Retaliation, Victory Rush, Cleave, Slam|Rend 3
22|Intimidating Shout|Battle Shout 3, Sunder Armor 2
24|Execute|Heroic Strike 4, Demoralizing Shout 2, Revenge 2
26|Challenging Shout|Charge 2, Mocking Blow 2
28|Shield Wall|Thunder Clap 3, Overpower 2
30|Berserker Rage, Berserker Stance, Intercept|Rend 4, Cleave 2, Slam 2
32||Heroic Strike 5, Hamstring 2, Battle Shout 4, Execute 2, Shield Bash 2
34||Demoralizing Shout 3, Sunder Armor 3, Revenge 3
36|Whirlwind|Mocking Blow 3
38|Pummel|Thunder Clap 4, Slam 3
40||Heroic Strike 6, Rend 5, Mortal Strike, Cleave 3, Execute 3, Bloodthirst, Shield Slam
42||Battle Shout 5, Intercept 2
44||Overpower 3, Demoralizing Shout 4, Revenge 4
46||Charge 3, Mocking Blow 4, Slam 4, Sunder Armor 4
48||Heroic Strike 7, Thunder Clap 5, Mortal Strike 2, Execute 4, Bloodthirst 2, Shield Slam 2
50|Recklessness|Rend 6, Cleave 4
52||Battle Shout 6, Intercept 3, Shield Bash 3
54||Hamstring 3, Mortal Strike 3, Demoralizing Shout 5, Slam 5, Bloodthirst 3, Revenge 5, Shield Slam 3
56||Heroic Strike 8, Mocking Blow 5, Execute 5
58||Thunder Clap 6, Pummel 2, Sunder Armor 5
60||Heroic Strike 9, Rend 7, Overpower 4, Mortal Strike 4, Battle Shout 7, Cleave 5, Bloodthirst 4, Revenge 6, Shield Slam 4"""
MAGIE = {
"Battle Stance":[0,"Postura d'attacco equilibrata: sblocca Overpower, Charge e altre abilità offensive."],
"Defensive Stance":[2,"Postura difensiva: subisci meno danni e generi più minaccia. Per fare da tank."],
"Berserker Stance":[1,"Postura furiosa: più critico ma subisci più danni."],
"Heroic Strike":[0,"Il prossimo colpo fa più danni. Costa Rage."],"Battle Shout":[1,"Aumenta la potenza d'attacco del gruppo."],
"Charge":[0,"Carichi il nemico da lontano, lo stordisci e guadagni Rage. Solo fuori dal combattimento."],
"Rend":[0,"Ferita che sanguina nel tempo."],"Thunder Clap":[2,"Danneggia i nemici vicini e rallenta i loro attacchi."],
"Hamstring":[0,"Rallenta molto il bersaglio. Utile in PvP."],"Bloodrage":[1,"Genera Rage subito e nel tempo, a costo di un po' di salute."],
"Sunder Armor":[2,"Riduce l'armatura del bersaglio, si accumula. Genera molta minaccia."],"Taunt":[2,"Costringe il bersaglio ad attaccarti."],
"Overpower":[0,"Colpo che non si può schivare, disponibile dopo che il nemico ha schivato."],"Shield Bash":[2,"Colpo di scudo che interrompe un incantesimo."],
"Tactical Mastery":[0,"Conservi parte della Rage quando cambi postura."],"Demoralizing Shout":[1,"Riduce la potenza d'attacco dei nemici vicini."],
"Revenge":[2,"Contrattacco forte dopo aver bloccato, schivato o parato."],"Mocking Blow":[2,"Colpo che costringe il bersaglio ad attaccarti per qualche secondo."],
"Shield Block":[2,"Aumenta molto la probabilità di bloccare per qualche secondo."],"Disarm":[2,"Disarma il nemico per qualche secondo."],
"Retaliation":[0,"Per un po' contrattacchi chi ti colpisce in mischia."],"Victory Rush":[0,"Dopo aver ucciso un nemico: colpo che ti cura."],
"Cleave":[0,"Il prossimo colpo prende anche un secondo nemico."],"Slam":[0,"Colpo potente con un breve tempo di lancio."],
"Intimidating Shout":[1,"Spaventa i nemici vicini e fa fuggire il bersaglio."],"Execute":[1,"Colpo finale fortissimo su un bersaglio sotto il 20% di salute."],
"Challenging Shout":[2,"Costringe tutti i nemici vicini ad attaccarti."],"Shield Wall":[2,"Riduci molto i danni subiti per qualche secondo."],
"Berserker Rage":[1,"Immune alla paura per un po' e generi più Rage."],"Intercept":[1,"Carichi un nemico anche in combattimento e lo stordisci."],
"Whirlwind":[1,"Colpisci tutti i nemici intorno a te."],"Pummel":[1,"Interrompe un incantesimo."],"Recklessness":[1,"Tutti i colpi diventano critici per qualche secondo, ma subisci più danni."],
}
TAL_MAGIE = ["Mortal Strike","Bloodthirst","Shield Slam","Sweeping Strikes","Death Wish","Last Stand","Concussion Blow","Piercing Howl","Spearing Strike","Reckless Swings"]
HINT = {
4: "Charge e Rend: apri sempre con Charge per partire con la Rage.",
6: "Thunder Clap per i gruppi di nemici.",
8: "Hamstring: indispensabile contro chi scappa e in PvP.",
10: "Fai la missione di Defensive Stance: ti servirà nei dungeon e quando le cose vanno male.",
12: "Overpower: usalo ogni volta che il nemico schiva.",
20: "Livello importante: Cleave, Slam e Victory Rush, che ti cura dopo ogni uccisione.",
24: "Execute: il colpo finale contro i nemici sotto il 20% di salute.",
30: "Berserker Stance e Intercept: più danno e più mobilità.",
36: "Whirlwind: colpisce tutti i nemici intorno, ottimo per livellare a gruppi.",
38: "Pummel interrompe gli incantesimi anche in Berserker Stance.",
40: "Mortal Strike (se Arms) e cavalcatura: metti da parte l'oro.",
50: "Recklessness: cooldown forte per i combattimenti difficili.",
}
