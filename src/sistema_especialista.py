#!/usr/bin/env python3

from experta import *
from load_kb import KnowledgeBase
import os
import sys

class Sources():
    sources = {
        "audio": "https://support.microsoft.com/pt-br/windows/hardware/audio/fix-sound-or-audio-problems-in-windows",
        "wifi": "https://support.microsoft.com/pt-br/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows",
        "printer": "https://support.microsoft.com/pt-br/windows/hardware/printer/fix-printer-connection-and-printing-problems-in-windows",
        "blue_screen": "https://support.microsoft.com/pt-br/windows/experience/performance-optimization/troubleshooting-windows-unexpected-restarts-and-stop-code-errors",
        "blank_screen": "https://support.microsoft.com/pt-br/windows/hardware/display-graphics/troubleshooting-blank-screens-in-windows",
        "bluetooth": "https://support.microsoft.com/pt-br/windows/hardware/bluetooth/fix-bluetooth-problems-in-windows",
        "slow_pc": "https://support.microsoft.com/pt-br/windows/experience/performance-optimization/tips-to-improve-pc-performance-in-windows",
        "update_fails": "https://support.microsoft.com/pt-br/windows/deployment/updates-lifecycle/troubleshoot-problems-updating-windows",
        "low_disk_space": "https://support.microsoft.com/pt-br/windows/experience/storage-filemanagement/free-up-drive-space-in-windows",
    }


class Category(Fact):
    """O tipo do problema que deseja resolver. Ex: video, som, wi-fi, etc."""
    pass

class Question(Fact):
    """As perguntas feitas pelo sistema"""
    category = Field(str, mandatory=True)
    rule = Field(str, mandatory=True)
    question = Field(str, mandatory=True)
    expected_answer = Field([str], mandatory=True)
    pass

class Problem(Fact):
    pass

class SistemaEspecialista(KnowledgeEngine):
    @DefFacts()
    def startup(self):
        self.sources = Sources()

        self.questions_asked = []

        self.rule_list = self.make_rule_list()

        self.rules_fired_new = []
        self.rules_fired_old = []

        self.rule_solved_problem_new = []
        self.rule_solved_problem_old = []

        self.conclusion_solved_new = []
        self.solution_solved_new = []

        self.conclusion_solved_old = []
        self.solution_solved_old = []

        self.conclusions_old = []
        self.solutions_old = []

        self.conclusions_new= []
        self.solutions_new= []

        kb = KnowledgeBase("../knowledge_base.json")
        facts = kb.load_facts_from_file("use 'build -b' para criar a base de dados e tente novamente")
        if facts:
            yield Fact(action="menu")
            for f in facts:
                yield Question(category=f['category'], rule=f['rule'],
                               question=f['question'], expected_answer=f['expected_answer'])


    @Rule(Fact(action="menu"), NOT(Fact(action="diagnosing")),
          salience=100)
    def menu(self):
        should_diagnose = False
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')

            print("="*80)
            print("Bem-vindo ao Sistema Especialista de Diagnostico de Computadores")
            print("="*80,"\n")
            print("1  - Problemas com audio.")
            print("2  - Problemas com internet / Wi-Fi")
            print("3  - Problemas com  impressora.")
            print("4  - Tela Azul.")
            print("5  - Tela preta ou sem imagem")
            print("6  - Problemas com bluetooth")
            print("7  - PC lento")
            print("8  - Problemas com atualizacao do Windows\n")

            print("9  - Explicar o ultimo diagnostico")
            print("10 - Mostrar todas as regras")
            print("11 - Mostrar as fontes das regras")
            print("0  - Sair")

            while True:
                self.option = input("Escolha uma opcao: ")
                match self.option:
                    case "0":
                        sys.exit("Saindo...")
                    case "1":
                        print("Digite 'sim'(s), 'nao' (n) ou 'explicar' (?)\n")
                        self.ask_sound()
                        should_diagnose = True
                    case "2":
                        print("Digite 'sim'(s), 'nao' (n) ou 'explicar' (?)\n")
                        self.ask_wifi()
                        should_diagnose = True
                    case "3":
                        print("Digite 'sim'(s), 'nao' (n) ou 'explicar' (?)\n")
                        self.ask_printer()
                        should_diagnose = True
                    case "4":
                        print("Digite 'sim'(s), 'nao' (n) ou 'explicar' (?)\n")
                        self.ask_blue_screen()
                        should_diagnose = True

                    case "5":
                        print("Digite 'sim'(s), 'nao' (n) ou 'explicar' (?)\n")
                        self.ask_blank_screen()
                        should_diagnose = True

                    case "6":
                        print("Digite 'sim'(s), 'nao' (n) ou 'explicar' (?)\n")
                        self.ask_bluetooth()
                        should_diagnose = True

                    case "7":
                        print("Digite 'sim'(s), 'nao' (n) ou 'explicar' (?)\n")
                        self.ask_slow_pc()
                        should_diagnose = True

                    case "8":
                        print("Digite 'sim'(s), 'nao' (n) ou 'explicar' (?)\n")
                        self.ask_windows_update()
                        should_diagnose = True

                    case "9":
                        self.show_old_answer()

                    case "10":
                        self.show_all_rules()

                    case "11":
                        self.show_sources()

                    case _:
                        print("\nOpcao invalida. Digite um numero inteiro")
                        continue

                break

            if should_diagnose:
                self.declare(Fact(action="diagnosing"))
                break

    def filter_questions(self, category, extra_questions=None):
        questions = self.facts.items()
        filtered_questions = []
        for k, q in questions:
            if isinstance(q, Question):
                if q['category'] == category:
                    filtered_questions.append(q)

        if extra_questions:
            for k, q in questions:
                if isinstance(q, Question) and q['rule'] in extra_questions:
                    filtered_questions.append(q)

        return filtered_questions

    def ask_question(self, question_filter, ignore_question, extra_questions):
        questions = self.filter_questions(question_filter, extra_questions=extra_questions)
        for f in questions:
            if f not in self.questions_asked:
                self.questions_asked.append(f)
                if self.eval_response(f) == 1 and f['rule'] != ignore_question:
                    break

    # Realiza as perguntas relacionadas a categoria 'sound'
    def ask_sound(self):
        extra_questions = ["depois_da_atualizacao"]
        question_filter = "sound"
        ignore_question = "sem_som"
        self.ask_question(question_filter, ignore_question, extra_questions)

    # Realiza as perguntas relacionadas a categoria 'wifi'
    def ask_wifi(self):
        extra_questions = ["depois_da_atualizacao"]
        question_filter = "wifi"
        ignore_question = "sem_wifi"
        self.ask_question(question_filter, ignore_question, extra_questions)

    # Realiza as perguntas relacionadas a categoria 'printer'
    def ask_printer(self):
        extra_questions = None
        question_filter = "printer"
        ignore_question = None
        self.ask_question(question_filter, ignore_question, extra_questions)

    # Realiza as perguntas relacionadas a categoria 'blue_screen'
    def ask_blue_screen(self):
        extra_questions = ['pouco_espaco_no_disco']
        question_filter = "blue_screen"
        ignore_question = "tela_azul"
        self.ask_question(question_filter, ignore_question, extra_questions)

    # Realiza as perguntas relacionadas a categoria 'blank_screen'
    def ask_blank_screen(self):
        extra_questions = ['depois_da_atualizacao']
        question_filter = "blank_screen"
        ignore_question = "tela_preta"
        self.ask_question(question_filter, ignore_question, extra_questions)

    # Realiza as perguntas relacionadas a categoria 'bluetooth'
    def ask_bluetooth(self):
        extra_questions = ['depois_da_atualizacao']
        question_filter = "bluetooth"
        ignore_question = "problema_no_bluetooth"
        self.ask_question(question_filter, ignore_question, extra_questions)

    # Realiza as perguntas relacionadas a categoria 'slow_pc'
    def ask_slow_pc(self):
        extra_questions = ['pouco_espaco_no_disco']
        question_filter = "slow_pc"
        ignore_question = "pc_lento"
        self.ask_question(question_filter, ignore_question, extra_questions)

    # Realiza as perguntas relacionadas a categoria 'windows_update'
    def ask_windows_update(self):
        extra_questions = ['pouco_espaco_no_disco']
        question_filter = "windows_update"
        ignore_question = "atualizacao_falha"
        self.ask_question(question_filter, ignore_question, extra_questions)

    # Regras de Audio
    # R01:
    @Rule(
        AS.p1 << Problem(rule=L("sem_som"), value=L(True)),
        AS.p2 << Problem(rule=L("dispositivo_de_som_incorreto"), value=L(True)),
        salience=-1)
    def audio_wrong_output_device(self, **ps):
        conclusion = "Dispositivo de saida de som esta mal configurado."
        solution = "Abra as Configuracoes > Sistema > Som e selecione o dispositivo de som padrao correto."
        rule = self.build_fired_rule(1, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_sound()


    # R02:
    @Rule(
        AS.p1 << Problem(rule=L("sem_som"), value=L(True)),
        AS.p2 << Problem(rule=L("dispositivo_de_som_mutado_ou_desconectado"), value=L(True)),
        salience=-2)
    def audio_volume_control(self, **ps):
        conclusion = "Dispositivo de audio esta com problema na conexao ou volume."
        solution = "Verifique os cabos do dispositivo de audio e controle de volume."
        rule = self.build_fired_rule(2, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_sound()

    # R03:
    @Rule(
        AS.p1 << Problem(rule=L("sem_som"), value=L(True)),
        AS.p2 << Problem(rule=L("depois_da_atualizacao"), value=L(True)),
        salience=-3)
    def audio_after_update(self, **ps):
        conclusion = "Driver de audio e incompativel depois da atualizacao do Windows."
        solution = "Volte para uma versao anterior do driver de audio no Gerenciador de Dispositivos."
        rule = self.build_fired_rule(3, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_sound()

    # R04:
    @Rule(
        AS.p1 << Problem(rule=L("sem_som"), value=L(True)),
        AS.p2 << Problem(rule=L("problema_no_driver_de_audio"), value=L(True)),
        salience=-4)
    def audio_driver_problem(self, **ps):
        conclusion = "Driver de audio esta desatualizado ou corrompido."
        solution = "Atualize ou desinstale e reinstale o driver de audio no Gerenciador de Dispositivos."
        rule = self.build_fired_rule(4, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_sound()

    # Regras de Wi-Fi
    # R05:
    @Rule(
        AS.p1 << Problem(rule=L("sem_wifi"), value=L(True)),
        AS.p2 << Problem(rule=L("modo_aviao_ativo"), value=L(True)),
        salience=-5)
    def wifi_airplane_mode(self, **ps):
        conclusion = "Conexao sem fio e desativado no modo aviao."
        solution = "Desative o modo aviao e ative a conexao Wi-Fi."
        rule = self.build_fired_rule(5, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_wifi()

    # R06:
    @Rule(
        AS.p1 << Problem(rule=L("sem_wifi"), value=L(True)),
        AS.p2 << Problem(rule=L("depois_da_atualizacao"), value=L(True)),
        salience=-6)
    def wifi_after_update(self, **ps):
        conclusion = "Problema no driver de Rede apos uma atualizacao recente."
        solution = "Desinstale o driver de Rede no Gerenciador de Dispositivos e reinicie o computador."
        rule = self.build_fired_rule(6, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_wifi()

    # R07:
    @Rule(
        AS.p1 << Problem(rule=L("sem_wifi"), value=L(True)),
        AS.p2 << Problem(rule=L("redes_salvas_falham"), value=L(True)),
        salience=-7)
    def wifi_saved_network_fails(self, **ps):
        conclusion = "Problema no perfil de rede Wi-Fi salvo."
        solution = "Clique em esquecer a rede Wi-Fi e tente reconectar com ela."
        rule = self.build_fired_rule(7, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_wifi()

    # R08:
    @Rule(
        AS.p1 << Problem(rule=L("sem_wifi"), value=L(True)),
        AS.p2 << Problem(rule=L("outros_dispositivos_falham"), value=L(True)),
        salience=-8)
    def wifi_other_device_fail(self, **ps):
        conclusion = "Problema no modem ou roteador Wi-Fi."
        solution = "Reinicie o modem e o roteador (tire da tomada e aguarde alguns minutos antes de ligar novamente)."
        rule = self.build_fired_rule(8, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_wifi()

    # R09:
    @Rule(
        AS.p1 << Problem(rule=L("sem_wifi"), value=L(True)),
        AS.p2 << Problem(rule=L("outros_dispositivos_falham"), value=L(False)),
        salience=-9)
    def wifi_other_device_ok(self, **ps):
        conclusion = "Problema de configuracao de rede nesse computador"
        solution = """Execute um Command Prompt (CMD) como admin e execute os seguintes comandos:\n
        netsh winsock reset\n
        netsh int ip\n
        ipconfig /release\n
        ipconfig /renew\n
        ipconfig /flushdns"""
        rule = self.build_fired_rule(9, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_wifi()

    # Regras de Impressora
    # R10:
    @Rule(
        AS.p1 << Problem(rule=L("impressora_nao_funciona"), value=L(True)),
        AS.p2 << Problem(rule=L("impressora_offline"), value=L(True)),
        salience=-10)
    def printer_offline(self, **ps):
        conclusion = "Impressora esta no modo offline."
        solution = "Mude o status da impressora para online em Configuracoes > Bluetooth & Outros Dispositivos > Impressoras."
        rule = self.build_fired_rule(10, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_printer()

    # R11:
    @Rule(
        AS.p1 << Problem(rule=L("impressora_nao_funciona"), value=L(True)),
        AS.p2 << Problem(rule=L("trabalhos_presos_na_fila"), value=L(True)),
        salience=-11)
    def printer_jobs_stuck_queue(self, **ps):
        conclusion = "Problema no spooler da impressora."
        solution = "Limpe e reinicie o servico spooler da impressora."
        rule = self.build_fired_rule(11, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_printer()

    # R12:
    @Rule(
        AS.p1 << Problem(rule=L("impressora_nao_funciona"), value=L(True)),
        AS.p2 << Problem(rule=L("problema_de_conexao_da_impressora"), value=L(True)),
        salience=-12)
    def printer_connection_problem(self, **ps):
        conclusion = "Problema de conexao da impressora."
        solution = "Verifique o cabo USB ou a conexao sem fio da impressora."
        rule = self.build_fired_rule(12, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_printer()

    # R13:
    @Rule(
        AS.p1 << Problem(rule=L("impressora_nao_funciona"), value=L(True)),
        salience=-13)
    def printer_not_working(self, **ps):
        conclusion = "Impressora esta travada."
        solution = "Desligue a impressora da tomada, espere 30 segundos, e ligue-a novamente."
        rule = self.build_fired_rule(13, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_printer()

    # Regras da Tela Azul
    # R14:
    @Rule(
        AS.p1 << Problem(rule=L("tela_azul"), value=L(True)),
        AS.p2 << Problem(rule=L("novo_componente_adicionado"), value=L(True)),
        salience=-14)
    def blue_screen_new_hardware(self, **ps):
        conclusion = "O componente recem instalado esta causando a tela azul."
        solution = "Remova o novo componente e reinicie o computador."
        rule = self.build_fired_rule(14, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_blue_screen()

    # R15:
    @Rule(
        AS.p1 << Problem(rule=L("tela_azul"), value=L(True)),
        AS.p2 << Problem(rule=L("nao_reinicia"), value=L(True)),
        salience=-15)
    def blue_screen_cannot_restart(self, **ps):
        conclusion = "Windows nao consegue iniciar normalmente."
        solution = "Inicie o computador no Modo de Seguranca para continuar a solucao do problema."
        rule = self.build_fired_rule(15, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_blue_screen()

    # R16:
    @Rule(
        AS.p1 << Problem(rule=L("tela_azul"), value=L(True)),
        AS.p2 << Problem(rule=L("aviso_no_gerenciador_de_dispositivos"), value=L(True)),
        salience=-16)
    def blue_screen_device_manager_warning(self, **ps):
        conclusion = "Driver de dispositivo com problema."
        solution = "Abra o Gerenciador de Dispositivos e atualize o driver com o simbolo (!)."
        rule = self.build_fired_rule(16, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_blue_screen()

    # R17:
    @Rule(
        AS.p1 << Problem(rule=L("tela_azul"), value=L(True)),
        AS.p2 << Problem(rule=L("pouco_espaco_no_disco"), value=L(True)),
        salience=-17)
    def blue_screen_low_disk_space(self, **ps):
        conclusion = "Espaco insuficiente no disco."
        solution = "Libere espaco no HD/SSD (Configuracoes > Sistema > Armazenamento)."
        rule = self.build_fired_rule(17, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_blue_screen()

    # R18:
    @Rule(
        AS.p1 << Problem(rule=L("tela_azul"), value=L(True)),
        AS.p2 << Problem(rule=L("passos_anteriores_falharam"), value=L(True)),
        salience=-18)
    def blue_screen_steps_failed(self, **ps):
        conclusion = "Problema de sistema persistente."
        solution = "Restaure Windows usando a Restauracao do Sistema ou opcoes de restauracao."
        rule = self.build_fired_rule(18, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_blue_screen()

    # Regras de tela preta
    # R19:
    @Rule(
        AS.p1 << Problem(rule=L("tela_preta"), value=L(True)),
        AS.p2 << Problem(rule=L("ponteiro_visivel"), value=L(True)),
        salience=-19)
    def blank_screen_cursor_visible(self, **ps):
        conclusion = "Windows Explorer stagnou."
        solution = "Pressione Ctrl+Shift+Esc, encontre Windows Explorer e selecione Reiniciar (ou execute explorer.exe)."
        rule = self.build_fired_rule(19, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_blank_screen()

    # R20:
    @Rule(
        AS.p1 << Problem(rule=L("tela_preta"), value=L(True)),
        AS.p2 << Problem(rule=L("monitor_externo"), value=L(True)),
        salience=-20)
    def blank_screen_external_display(self, **ps):
        conclusion = "Problema na conexao de exibicao."
        solution = "Verifique os cabos, tente outro monitor ou cabo. Em um laptop, disconecte os monitores externos."
        rule = self.build_fired_rule(20, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_blank_screen()

    # R21:
    @Rule(
        AS.p1 << Problem(rule=L("tela_preta"), value=L(True)),
        AS.p2 << Problem(rule=L("depois_da_atualizacao"), value=L(True)),
        salience=-21)
    def blank_screen_after_update(self, **ps):
        conclusion = "Problema no driver grafico apos atualizacao recente."
        solution = "Inicie o computador no Modo de Seguranca e faca um rollback do driver grafico no Gerenciador de Dispositivos."
        rule = self.build_fired_rule(21, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_blank_screen()

    # R22:
    @Rule(
        AS.p1 << Problem(rule=L("tela_preta"), value=L(True)),
        AS.p2 << Problem(rule=L("comecou_recentemente"), value=L(True)),
        salience=-22)
    def blank_screen_began_recently(self, **ps):
        conclusion = "Uma mudanca recente no sistema causou o problema."
        solution = "Faca uma Restauracao do Sistema para um ponto de restauracao antes do problema comecar."
        rule = self.build_fired_rule(22, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_blank_screen()

    # Regras Bluetooth
    # R23:
    @Rule(
        AS.p1 << Problem(rule=L("problema_no_bluetooth"), value=L(True)),
        AS.p2 << Problem(rule=L("bluetooth_desativado"), value=L(True)),
        salience=-23)
    def bluetooth_off(self, **ps):
        conclusion = "Bluetooth esta desativado no seu computador."
        solution = "Ative o Bluetooth (tambem verifique o botao fisico nos laptops)."
        rule = self.build_fired_rule(23, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_bluetooth()

    # R24:
    @Rule(
        AS.p1 << Problem(rule=L("problema_no_bluetooth"), value=L(True)),
        AS.p2 << Problem(rule=L("dispositivo_bluetooth_nao_esta_pronto"), value=L(True)),
        salience=-24)
    def bluetooth_device_not_ready(self, **ps):
        conclusion = "Dispositivo Bluetooth nao esta preparado."
        solution = "Ligue a carregue o dispositivo, coloque em modo de pareamento e aproxime ele do alcance do bluetooth."
        rule = self.build_fired_rule(24, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_bluetooth()

    # R25:
    @Rule(
        AS.p1 << Problem(rule=L("problema_no_bluetooth"), value=L(True)),
        AS.p2 << Problem(rule=L("dispositivo_bluetooth_nao_aparece_no_gerenciador_de_dispositivos"),
                         value=L(True)),
        salience=-25)
    def bluetooth_missing_but_ind_device_manager(self, **ps):
        conclusion = "Adaptador bluetooth nao esta carregado corretamente."
        solution = "Desinstale o adaptador Bluetooth no Gerenciador de Dispositivos e reinicie o computador."
        rule = self.build_fired_rule(25, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_bluetooth()

    # R26:
    @Rule(
        AS.p1 << Problem(rule=L("problema_no_bluetooth"), value=L(True)),
        AS.p2 << Problem(rule=L("depois_da_atualizacao"), value=L(True)),
        salience=-26)
    def bluetooth_after_update(self, **ps):
        conclusion = "Driver Bluetooth desatualizado ou incompativel."
        solution = "Instale o driver Bluetooth mais recente (Gerenciador de Dispositivos ou Atualizacao do Windows)."
        rule = self.build_fired_rule(26, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_bluetooth()

    # Regras para PC Lento
    # R27:
    @Rule(
        AS.p1 << Problem(rule=L("pc_lento"), value=L(True)),
        AS.p2 << Problem(rule=L("atividade_suspeita"), value=L(True)),
        salience=-27)
    def slow_pc_suspicious_activity(self, **ps):
        conclusion = "Possivel infeccao por malware."
        solution = "Faca um scan completo de malware (Windows Security) and remova qualquer ameaca."
        rule = self.build_fired_rule(27, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_slow_pc()
    # R28:
    @Rule(
        AS.p1 << Problem(rule=L("pc_lento"), value=L(True)),
        AS.p2 << Problem(rule=L("pouco_espaco_no_disco"), value=L(True)),
        salience=-28)
    def slow_pc_low_disk_space(self, **ps):
        conclusion = "Pouco espaco de armazenamento esta reduzindo o desempenho do computador."
        solution = "Libere espaco no disco usando Sensor de Armazenamento ou Recomendacoes de Limpeza."
        rule = self.build_fired_rule(28, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_slow_pc()

    # R29:
    @Rule(
        AS.p1 << Problem(rule=L("pc_lento"), value=L(True)),
        AS.p2 << Problem(rule=L("inicializacao_lenta"), value=L(True)),
        salience=-29)
    def slow_pc_slow_startup(self, **ps):
        conclusion = "Muitos aplicativos de inicializacao."
        solution = "Desative a inicializacao de aplicativos desnecessarios (Gerenciador de Tarefas > Inicializacao)."
        rule = self.build_fired_rule(29, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_slow_pc()

    # R30:
    @Rule(
        AS.p1 << Problem(rule=L("pc_lento"), value=L(True)),
        AS.p2 << Problem(rule=L("muitos_aplicativos_abertos"), value=L(True)),
        salience=-30)
    def slow_pc_many_apps_open(self, **ps):
        conclusion = "Muitos aplicativos estao utilizando os recursos do computador."
        solution = "Feche aplicativos e abas de navegador nao utilizados e reinicie o computador."
        rule = self.build_fired_rule(30, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_slow_pc()

    # Regras para Atualizacao do Windows
    # R31:
    @Rule(
        AS.p1 << Problem(rule=L("atualizacao_falha"), value=L(True)),
        AS.p2 << Problem(rule=L("conexao_instavel"), value=L(True)),
        salience=-31)
    def update_fails_no_stable_internet(self, **ps):
        conclusion = "A atualizacao nao pode ser baixada ou instalada."
        solution = "Conecte o dispositivo a energia e a uma conexao estavel de internet."
        rule = self.build_fired_rule(31, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_windows_update()

    # R32:
    @Rule(
        AS.p1 << Problem(rule=L("atualizacao_falha"), value=L(True)),
        AS.p2 << Problem(rule=L("pouco_espaco_no_disco"), value=L(True)),
        salience=-32)
    def update_fails_low_disk_space(self, **ps):
        conclusion = "Espaco de armazenamento insuficiente para a atualizacao."
        solution = "Libere espaco no HD/SSD (pelo menos 20GB no Windows 64-bit) e execute a Atualizacao do Windows novamente."
        rule = self.build_fired_rule(32, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_windows_update()

    # R33:
    @Rule(
        AS.p1 << Problem(rule=L("atualizacao_falha"), value=L(True)),
        AS.p2 << Problem(rule=L("data_e_hora_erradas"), value=L(True)),
        salience=-33)
    def update_fails_wrong_date_time(self, **ps):
        conclusion = "Configuracoes de data e hora incorretas."
        solution = "Configure a data e hora correta na Configuracoes > Hora & idioma."
        rule = self.build_fired_rule(33, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_windows_update()

    # R34:
    @Rule(
        AS.p1 << Problem(rule=L("atualizacao_falha"), value=L(True)),
        AS.p2 << Problem(rule=L("erro_de_atualizacao_persiste"), value=L(True)),
        salience=-34)
    def update_fails_update_error_persists(self, **ps):
        conclusion = "Arquivos de atualizacao corrompidos no cache de Atualizacao do Windows."
        solution = "Limpe o cache de Atualizacao do Windows e execute a atualizacao novamente."
        rule = self.build_fired_rule(34, conclusion, **ps)
        if not self.eval_solution(conclusion, solution, rule):
            self.ask_windows_update()
            
            def show_sources(self):
                print("\nFontes das regras")
                for k, s in self.sources.sources.items():
                    print(f"{k}: {s}")
                    os.system('pause')

    def make_rule_list(self, rule_filter=None):
        rules = self.get_rules()
        rule_list = []
        formatted_rules = []
        if rule_filter:
            for r in rules:
                p = str(r)
                if rule_filter in p:
                    rule_list.append(p)
        else:
            for r in rules:
                p = str(r)
                rule_list.append(p)

        for fr in rule_list:
            prev = fr.split()[:-5]
            after = " ".join(prev)
            formatted_rules.append(after)

        return formatted_rules

    def build_fired_rule(self, rule_num, conclusion, **kwargs):
        rule = f"R{rule_num}:"
        i = 0
        for k, p in kwargs.items():
            rule += " " if i < 1 else " + "
            rule += p['rule']
            i += 1
        rule += " -> " + conclusion
        return rule

    def show_all_rules(self):
        print("\nRegras\n")
        i = 1
        for r in self.rule_list:
            print(f"R{i}: {r}")
            i += 1
        os.system('pause')

    def show_why(self, question):
        filtered_rules = self.make_rule_list(question['rule'])
        print("\nEstou testando as seguintes regras:")
        for fr in filtered_rules:
            print(fr)
        print("")

    def ask_solution_fit(self):
        while True:
            response = input("O problema foi resolvido? ").lower()
            if response == "s" or response == "sim":
                return True
            elif response == "n" or response == "nao":
                return False
            else:
                print("Digite sim (s) ou nao (n).")


    def eval_response(self, question):
        while True:
            response = input(question['question']).lower()
            if response not in ["sim", "s", "nao", "n", "explicar", "?"]:
                continue
            if response in question["expected_answer"]:
                self.declare(Problem(rule=question['rule'], value=True))
                return 1
            elif response == "explicar" or response == "?":
                self.show_why(question)
            else:
                self.declare(Problem(rule=question['rule'], value=False))
                return 0

    def eval_solution(self, conclusion, solution, rule):
        print("\nConclusao: ", conclusion)
        print("Solucao: ", solution, "\n")
        self.conclusions_new.append(conclusion)
        self.solutions_new.append(solution)

        self.rules_fired_new.append(rule)
        if self.ask_solution_fit():
            self.rule_solved_problem_new.append(rule)
            self.conclusion_solved_new.append(conclusion)
            self.solution_solved_new.append(solution)
            return True
        else:
            return False

    def show_sources(self):
        print("\nFontes das regras")
        for k, s in self.sources.sources.items():
            print(f"{k}: {s}")
        os.system('pause')

    # Mostrar Solucao
    @Rule(AS.f << Fact(action="diagnosing"),
          salience=-99)
    def show_answer(self, f):
        if not self.conclusions_new and not self.solutions_new:
            conclusion = "Nao foi possivel chegar a uma conclusao com as informacoes adquiridas."
            solution = "E recomendado buscar ajuda de um profissional."
            self.conclusions_new.append(conclusion)
            self.solutions_new.append(solution)

        if not self.rule_solved_problem_new:
            argument = "Nenhuma regra foi capaz de resolver o seu problema."
            self.rule_solved_problem_new.append(argument)

        if not self.rules_fired_new:
            argument = "Nenhuma regra disparada"
            self.rules_fired_new.append(argument)

        if not self.conclusion_solved_new and not self.solution_solved_new:
            conclusion = "Nao foi possivel chegar a uma conclusao com as informacoes adquiridas."
            solution = "E recomendado buscar ajuda de um profissional."
            self.conclusion_solved_new.append(conclusion)
            self.solution_solved_new.append(solution)

        self.conclusions_old = self.conclusions_new.copy()
        self.solutions_old = self.solutions_new.copy()
        self.conclusions_new = []
        self.solutions_new = []

        self.conclusion_solved_old = self.conclusion_solved_new.copy()
        self.solution_solved_old = self.solution_solved_new.copy()
        self.conclusion_solved_new = []
        self.solution_solved_new = []

        self.rule_solved_problem_old = self.rule_solved_problem_new.copy()
        self.rules_fired_old = self.rules_fired_new.copy()
        self.rule_solved_problem_new = []
        self.rules_fired_new = []

        print("="*80)
        print("Resultado do Diagnostico")
        print("="*80,"\n")

        self.show_old_answer()

        self.retract(f)
        problems = self.facts.copy()
        for k, p in problems.items():
            if isinstance(p, Problem) or isinstance(p, Category):
                self.retract(p)

        self.questions_asked = []


    def show_rules(self):
        print("\nRegra que resolveu o problema\n")
        for r in self.rule_solved_problem_old:
            r = r.replace("_", " ")
            print(r)

        print("")
        for c, s in zip(self.conclusion_solved_old, self.solution_solved_old):
            print(f"Conclusao: {c}")
            print(f"Solucao: {s}")

        print("\nTodas as regras disparadas\n")
        for r in self.rules_fired_old:
            r.replace("_", " ")
            print (r)

        print("")

    def show_old_answer(self):
        if not self.conclusions_old or not self.solutions_old:
            print("\nNenhum diagnostico na memoria\n")
        else:
            self.show_rules()

            length = len(self.conclusions_old)
            for i in range(0, length):
                num = " " + str(i + 1) if (length != 1) else ""
                print(f"Conclusao{num}: {self.conclusions_old[i]}")
                print(f"Solucao  {num}: {self.solutions_old[i]}\n")

        os.system('pause')


if __name__ == "__main__":
    se = SistemaEspecialista()
    se.reset()
    se.run()

