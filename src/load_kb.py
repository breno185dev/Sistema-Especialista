#!/usr/bin/env python3

import json
import os

class KnowledgeBase():
    def __init__(self, filepath):
        this_dir = os.path.dirname(__file__)
        this_dir = os.path.split(this_dir)[0]
        abs_filepath = os.path.join(this_dir, filepath)
        self.filepath = abs_filepath

    def load_facts_from_file(self, error_message=None):
        try:
            with open(self.filepath, "r", encoding="utf-8") as json_file:
                data = json.load(json_file)
                json_file.close()
                return data
        except IOError:
            print("ERROR: Falha ao abrir o arquivo.")
            if error_message:
                print(error_message)
