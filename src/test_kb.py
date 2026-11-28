#!/usr/bin/env python3

from sistema_especialista import *
from load_kb import *

succeeds_facts = []
fails_facts = []

succeeds_questions = []

problems = []
se = SistemaEspecialista()
se.reset()

lkb = KnowledgeBase("../knowledge_base.json")
data = lkb.load_facts_from_file()

for f in data:
    expected_answer =  True if f['expected_answer'][1] == "s" else False
    problem = Problem(rule=f['rule'], value=expected_answer)
    problems.append(problem)
    se.declare(problem)

used_facts = []
questions = se.facts.items()

problem = Problem(rule="teste", value=True)
problems.append(problem)

for p in problems:
    for f in used_facts:
        if f['rule'] == p['rule']:
            problems.remove(p)

used_questions = []

shared_problems = []
problem = Problem(rule="depois_da_atualizacao", value=True)
shared_problems.append(problem)
problem = Problem(rule="pouco_espaco_de_disco", value=True)
shared_problems.append(problem)

for p in problems:
    for k, f in questions:
        if isinstance(f, Question):
            if f['rule'] == p['rule'] and p not in used_facts:
                if p in shared_problems:
                    pass
                else:
                    used_facts.append(p)
                succeeds_facts.append(p)
                succeeds_questions.append(f)
    if p not in succeeds_facts:
            fails_facts.append(p)

print("="*80)
print(f"Fatos que possuem ao menos uma pergunta relacionada: {len(succeeds_facts)}")
print(f"Perguntas presente na base de dados: {len(data)}\n" )
for i in range(0, len(succeeds_facts)):
    print(f"Fato: {succeeds_facts[i]['rule']} => Pergunta: {succeeds_questions[i]['rule']}")

print("="*80)
print(f"Fatos que nao possuem nenhuma pergunta relacionada: {len(fails_facts)}\n")
for i in range(0, len(fails_facts)):
    print(f"Fato: {fails_facts[i]['rule']}")

# after_update
# no_sound
# no_wifi
# blank_screen
# bluetooth_problem

# low_disk_space
# blue_screen
# slow_pc
# update_fails
