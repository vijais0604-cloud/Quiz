questions=[{"question":"Who gave Jon Snow his Valyrian steel sword, Longclaw?","options":["Samwell Tarly","Jorah Mormont","Ned Stark","Tyrion Lannister"],"ans":"Jorah Mormont"},
           {"question":"What was Ser Davos Seaworth's nickname, given for his smuggling of onions during a siege?","options":["The Imp","The Lion Cub","The Onion Knight","The Halfman"],"ans":"The Onion Knight"},
           {"question":"Who was the first person in recent times to kill a White Walker?","options":["Jon Snow","Bran Stark","Samwell Tarly","Arya Stark"],"ans":"Samwell Tarly"},
           {"question":"Who was known as the 'Kingslayer'?","options":["Jaime Lannister","Tyrion Lannister","Robert Baratheon","Sandor Clegane"],"ans":"Jaime Lannister"},
           {"question":"What is the name of Jon Snow’s direwolf?","options":["Ghost","Nymeria","Grey Wind","Summer"],"ans":"Ghost"},
           {"question":"Which house has the sigil of a fiery heart?","options":["House Stark","House Baratheon","House Targaryen","House Bolton"],"ans":"House Baratheon"},
           {"question":"Who said the famous line, 'Chaos isn’t a pit. Chaos is a ladder'?","options":["Varys","Littlefinger","Tyrion Lannister","Tywin Lannister"],"ans":"Littlefinger"},
           {"question":"What is the ancestral sword of House Stark called?","options":["Ice","Needle","Oathkeeper","Widow’s Wail"],"ans":"Ice"},
           {"question":"Who was crowned the Three-Eyed Raven at the end of the series?","options":["Jon Snow","Bran Stark","Samwell Tarly","Tyrion Lannister"],"ans":"Bran Stark"},
           {"question":"Which dragon was killed by the Night King beyond the Wall?","options":["Drogon","Rhaegal","Viserion","Balerion"],"ans":"Viserion"},
           {"question":"What is the name of Arya Stark’s sword?","options":["Ice","Needle","Lion’s Tooth","Dark Sister"],"ans":"Needle"}]

score=0            
for q in questions:
    print(q["question"])
    for i,opt in enumerate(q["options"]):
        print(f"{i+1}){opt}")
    user=int(input("Enter option number:"))
    if q["options"][user-1]==q["ans"]:
        print("correct answer")
        score+=1
    else:
        print("wrong answer")    
        print(f"correct answer:{q["ans"]}")
print(f"{score}/{len(questions)}")        
