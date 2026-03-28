studentdata={
"id1":{"name":"sara", "class":"V","subject-intergration":"english ,math,science"},
"id2":{"name":"david", "class":"V","subject-intergration":"english ,math,science"},
"id3":{"name":"sara", "class":"V","subject-intergration":"english ,math,science"},
"id4":{"name":"david", "class":"V","subject-intergration":"english ,math,science"}
}
result={}
seen_keys=[]
for studentid,details in studentdata.items():
    uniquekey=(details["name"],details["class"], details["subject-intergration"])
    if uniquekey not in seen_keys:
        seen_keys.append(uniquekey)
        result[studentid]=details
for k,v in result.items():
    print(k,":",v)