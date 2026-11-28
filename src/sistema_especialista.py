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




—--------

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





