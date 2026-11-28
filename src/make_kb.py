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

     # Impressora
    {"category":"printer",
     "rule":"impressora_nao_funciona",
     "question":"A sua impressora nao esta imprimindo ou respondendo? ",
     "expected_answer": ["sim", "s"],
     },

    {"category":"printer",
     "rule":"problema_de_conexao_da_impressora",
     "question":"O cabo da impressora esta mal conectado ou Wi-Fi nao esta funcionando? ",
     "expected_answer": ["sim", "s"],
     },

    {"category":"printer",
     "rule":"trabalhos_presos_na_fila",
     "question":"Os pedidos de impressao estra presos na fila? ",
     "expected_answer": ["sim", "s"],
     },

    {"category":"printer",
     "rule":"impressora_offline",
     "question":"A impressora mostra o status offline? ",
     "expected_answer": ["sim", "s"],
     },

    # Tela Azul
    {"category":"blue_screen",
     "rule":"tela_azul",
     "question":"Voce esta tendo um erro de Tela Azul? ",
     "expected_answer": ["sim", "s"],
     },

    {"category":"blue_screen",
     "rule":"novo_componente_adicionado",
     "question":"Voce adicionou algum componente antes do error acontecer? ",
     "expected_answer": ["sim", "s"],
     },

    {"category":"blue_screen",
     "rule":"nao_reinicia",
     "question":"O computador tem problemas ao reiniciar? ",
     "expected_answer": ["sim", "s"],
     },

    {"category":"blue_screen",
     "rule":"aviso_no_gerenciador_de_dispositivos",
     "question":"Algum dispositivo mostra um sinal de aviso (!) no Gerenciador de Dispositivos? ",
     "expected_answer": ["sim", "s"],
     },

    {"category":"blue_screen",
     "rule":"passos_anteriores_falharam",
     "question":"O problema persiste apos tentar os passos anteriores? ",
     "expected_answer": ["sim", "s"],
     },
    
 # Tela Preta
    {"category":"blank_screen",
     "rule":"tela_preta",
     "question":"A tela do monitor esta preta? ",
     "expected_answer": ["sim", "s"],
     },

    {"category":"blank_screen",
     "rule":"monitor_externo",
     "question":"Voce esta usando um monitor externo ou cabo de display de video? ",
     "expected_answer": ["sim", "s"],
     },

    {"category":"blank_screen",
     "rule":"ponteiro_visivel",
     "question":"Consegue ver o mouse na tela preta? ",
     "expected_answer": ["sim", "s"],
     },

    {"category":"blank_screen",
     "rule":"comecou_recentemente",
     "question":"O problema comecou recentemente (nao apos uma atualizacao)? ",
     "expected_answer": ["sim", "s"],
     },

    # Bluetooth
    {"category":"bluetooth",
     "rule":"problema_no_bluetooth",
     "question":"O dispositivo bluetooth nao esta conectando / funcionando? ",
     "expected_answer": ["sim", "s"],
     },

    {"category":"bluetooth",
     "rule":"bluetooth_desativado",
     "question":"Bluetooth esta desativado no seu computador? ",
     "expected_answer": ["sim", "s"],
     },
    
    {"category":"bluetooth",
     "rule":"dispositivo_bluetooth_nao_esta_pronto",
     "question":"O dispositivo bluetooth esta desligado, descarregado ou fora de alcance? ",
     "expected_answer": ["sim", "s"],
     },

    {"category":"bluetooth",
     "rule":"dispositivo_bluetooth_nao_aparece_no_gerenciador_de_dispositivos",
     "question":"O dispositivo Bluetooth nao aparece nas configuracoes mas aparece no Gerenciador de Dispositivos? ",
     "expected_answer": ["sim", "s"],
     },

)


def main():
    with open("../knowledge_base.json", "w", encoding="utf-8") as file:
        s = json.dumps(kb, indent=4)
        #print(s)
        file.write(s)


if __name__ == "__main__":
    main()

    # PC Lento
    {"category":"slow_pc",
     "rule":"pc_lento",
     "question":"O seu computador esta lento? ",
     "expected_answer": ["sim", "s"],
     },

    {"category":"slow_pc",
     "rule":"inicializacao_lenta",
     "question":"O seu computador demora muito tempo para iniciar? ",
     "expected_answer": ["sim", "s"],
     },

    {"category":"slow_pc",
     "rule":"muitos_aplicativos_abertos",
     "question":"Voce tem muitos aplicativos ou paginas de navegador abertos? ",
     "expected_answer": ["sim", "s"],
     },

    {"category":"slow_pc",
     "rule":"atividade_suspeita",
     "question":"Voce ve pop-ups ou programas desconhecidos rodando? ",
     "expected_answer": ["sim", "s"],
     },

    # Atualizacao do Windows
    {"category":"windows_update",
     "rule":"atualizacao_falha",
     "question":"O windows esta falhando ao atualizar? ",
     "expected_answer": ["sim", "s"],
     },

    {"category":"windows_update",
     "rule":"conexao_instavel",
     "question":"A sua conexao e instavel ou o computador nao esta conectado a fonte de energia? ",
     "expected_answer": ["sim", "s"],
     },

    {"category":"windows_update",
     "rule":"data_e_hora_erradas",
     "question":"A data e hora do seu computador estao erradas? ",
     "expected_answer": ["sim", "s"],
     },

    {"category":"windows_update",
     "rule":"erro_de_atualizacao_persiste",
     "question":"O erro de atualizacao persiste mesmo sem problemas com a internet, armazenamento e data/hora? ",
     "expected_answer": ["sim", "s"],
     },

    



