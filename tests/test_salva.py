from salva import salva_testo
from carica import carica_file



def test_salva_testo_successo(tmp_path):
    
    test = "cartella temporanea"
    d = tmp_path / test
    componenti = [{"nome_componente": "resistenza", "quantità": 2, "prezzo": 2.5}]
    prova = salva_testo(componenti, d)
    file_json =list(d.glob("*.json"))
    print(file_json[0].read_text(encoding="utf-8"))
    verifica_creazione_file = len(file_json)
    scrittura_file = carica_file (file_json [0] )

     

    assert prova is True
    assert verifica_creazione_file == 1
    assert scrittura_file == componenti 
