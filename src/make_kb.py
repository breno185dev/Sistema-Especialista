#!usr/bin/env python3
import json

kb = (
    # Som
    {"category":"sound",
     "rule":"sem_som",
     "question":"Tem algum som saindo do computador? ",
     "expected_answer": ["nao", "n"],
     },

    {"category":"sound",
     "rule":"dispositivo_de_som_incorreto",
     "question":"O dispositivo correto esta selecionado nas Configuracoes de Som? ",
     "expected_answer": ["nao", "n"],
     },

    {"category":"sound",
     "rule":"dispositivo_de_som_mutado_ou_desconectado",
     "question":"O dispositivo de som esta desconectado, desligado ou mutado? ",
     "expected_answer": ["sim", "s"],
     },

    {"category":"sound",
     "rule":"problema_no_driver_de_audio",
     "question":"O dispositivo de som mostra algum aviso no Gerenciador de Dispositivos? ",
     "expected_answer": ["sim", "s"],
     },

    # Compartilhado
    {"category":"shared",
     "rule":"depois_da_atualizacao",
     "question":"O problema comecou apos uma atualizacao? ",
     "expected_answer": ["sim", "s"],
     },

    {"category":"shared",
     "rule":"pouco_espaco_no_disco",
     "question":"O seu HD/SSD esta quase cheio? ",
     "expected_answer": ["sim", "s"],
     },

    # Wi-Fi
    {"category":"wifi",
     "rule":"sem_wifi",
     "question":"Voce consegue se conectar a internet? ",
     "expected_answer": ["nao", "n"],
     },

    {"category":"wifi",
     "rule":"modo_aviao_ativo",
     "question":"O modo aviao esta ligado? ",
     "expected_answer": ["sim", "s"],
     },

    {"category":"wifi",
     "rule":"redes_salvas_falham",
     "question":"Outra rede wifi falha ao conectar? ",
     "expected_answer": ["sim", "s"],
     },

    {"category":"wifi",
     "rule":"sem_internet",
     "question":"Voce esta conectado ao Wi-Fi mas nao tem acesso a internet? ",
     "expected_answer": ["sim", "s"],
     },

    {"category":"wifi",
     "rule":"outros_dispositivos_falham",
     "question":"Outros dispositivos conectados ao mesmo Wi-Fi tem internet? ",
     "expected_answer": ["nao", "n"],
     },

)


def main():
    with open("../knowledge_base.json", "w", encoding="utf-8") as file:
        s = json.dumps(kb, indent=4)
        #print(s)
        file.write(s)


if __name__ == "__main__":
    main()



