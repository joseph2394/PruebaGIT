while True:
    meme_dict = {
                "CRINGE": "Algo excepcionalmente raro o embarazoso",
                "LOL": "Una respuesta común a algo gracioso",
                "XD": "una expresion de risa",
                "GG": "una expresion que se usa en los juegos para decir buen juego",
                "LAG": "bajo internet",
                "BUG": "error en un juego",
                "ROFL": "una respuesta a una broma",
                "SHEESH": "ligera desaprobación",
                "CREEPY":  "aterrador, siniestro",
                "AGGRO":  "ponerse agresivo/enojado"
                }
    print("                                                              ")
    print(meme_dict.keys())
    word = input("Escribe una palabra que no entiendas: ").upper()
    
    if word in meme_dict.keys():
        print("significado:", meme_dict[word])
    else:
        print("esa palabra no esta en el diccionario")
