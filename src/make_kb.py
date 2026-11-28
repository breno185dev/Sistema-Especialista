#!usr/bin/env python3
import json



def main():
    with open("../knowledge_base.json", "w", encoding="utf-8") as file:
        s = json.dumps(kb, indent=4)
        #print(s)
        file.write(s)


if __name__ == "__main__":
    main()



