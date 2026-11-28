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



