import json
import shutil
import os


#---loading config, data---
with open("config.json") as f:
    data = json.load(f)
    file_db_path = data["file_db_path"]
    files_path = data["files_path"]
    tag_db_path = data["tag_db_path"]

with open(tag_db_path) as f:
    tag_data = json.load(f)
with open(file_db_path) as f:
    file_data = json.load(f)
if len(file_data["file_ids"]) == 0:
    current_file_id = 0
else:
    current_file_id = max(file_data["file_ids"]) + 1


#---error codes---
def inv_syntx(error=""):
    if len(error) > 0:
        print(f"invalid syntax: {error}")
    else:
        print(f"invalid syntax")


#---file managment---
source_file_path = ""
def set_source_path(path):
    global source_file_path
    source_file_path = path

def add_file(path, name=""):
    # get actual filename
    if "/" in path:
        filename = path.split("/")[-1]
    else:
        filename = path

    # copy file, rename according to file database current id
    global current_file_id
    if len(source_file_path) > 0:
        path = f"{source_file_path}"
    shutil.copy(path, files_path)
    os.rename(f"{files_path}/{filename}", f"{files_path}/{current_file_id}.{filename.split(".")[-1]}")

    file_data["files"][current_file_id] = {
        "name": name
    }
    file_data["file_ids"].append(current_file_id)
    with open(file_db_path, "w") as f:
        json.dump(file_data, f)
    current_file_id += 1

def list_files(in_name="", has_name=0, tag_number=-1, *tags):
    file_ids = []
    files_tags = {}

    # fetching matching file ids
    for file_id in file_data["file_ids"]:
        file_entry = file_data["files"][file_id]
        
        # check if file has name
        if has_name == 0 or (has_name == 1 and len(file_entry["name"]) == 0) or (has_name == 2 and len(file_entry["name"]) > 0):
            # get file tags including those by tag trails
            file_tags = file_entry["tags"]
            for file_tag in file_tags:  
                for trail_tag in tag_data["tags"][file_tag]["tag_trails"]:
                    file_tags.append(trail_tag)

            if len(file_tags) <= tag_number:
                for tag in tags:
                    if tag not in file_tags:
                        break
                else:
                    file_ids.append(file_id)
            files_tags[file_id] = file_tags

    # print out each files
    print(f"matching files by their id: {file_ids}")
    for file_id in file_ids:
        file_entry = file_data["files"][file_id]
        print(f"---file {file_id} - {file_entry["name"]}---")
        tag_output = "-tags:\n"
        for tag_field in tag_data["tag_fields"]:
            tag_output += f"\t-{tag_field}"
            for tag in file_tags:
                if tag_data["tags"][tag]["tag_field"] == tag_field:
                    


#---load commands syntax---
commands = {}
with open("commands.txt") as f:
    for line in f.readlines():
        if line[0] != "#":
            line = line.replace("\n", "")
            if len(line.replace(" ", "")) > 0:
                action, target, opt_args, mand_args, func = line.split(" ")
                if opt_args == "-":
                    opt_args = []
                else:
                    opt_args = opt_args.split("-")
                commands[f"{action}_{target}"] = [opt_args, int(mand_args), globals()[func]]

#---main method and loop---
def decode_input(cmd):
    # exit
    if cmd == "exit":
        return "exit"

    # split into command, parameters
    try:
        action, target, *args = cmd.split(" ") 
    except ValueError:
        inv_syntx()
        return 1
    
    # get syntax for used command
    command_key = f"{action}_{target}"
    if command_key in commands.keys():
        opt_keys, n_mand, func = commands[command_key]
    else:
        print(f"invalid command {action} {target}")
        return 1

    # proccess mandatory and optional parameters
    mand_args = []
    opt_args = {}
    for arg in args:
        if arg[0] == "-":
            if "=" not in arg:
                inv_syntx(error="missing '='")
                return 1
            try:
                arg_key, arg_val = arg[1:].split("=")
            except ValueError:
                inv_syntx(error="too many '='s")
                return 1
            if arg_key in opt_keys:
                opt_args[arg_key] = arg_val
            else:
                print(f"unkown optional parameter: {arg_key}")
                return 1
        else:
            mand_args.append(arg)
   
    if len(mand_args) != n_mand:
        print(f"too little/ many mandatory parameters")
        return 1
    
    # execute command
    func(*mand_args, **opt_args)

while True:
    if decode_input(input()) == "exit":
        break
