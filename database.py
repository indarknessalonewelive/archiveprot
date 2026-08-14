import os 
import shutil
import json


#  database
class Database:
    def __int__(self):
        self.file_db_path = ""
        self.files_path = ""
        self.files_source_path = ""
        self.tag_db_path = ""

        self.tags = {}
        self.files = {}
        self.current_file_id = 0
    
    #---database management---
    def start(self):
        with open("config.json") as f:
            data = json.load(f)
            self.file_db_path = data["file_db_path"]
            self.files_path = data["files_path"]
            self.files_source_path["files_source_path"]
            self.tag_db_path = data["tag_db_path"]

        with open(self.tag_db_path) as f:
            self.tags = json.load(f)

        with open(self.file_db_path) as f:
            self.files = json.load(f)
        self.current_file_id = len(self.current_file_id) + 1

    def save_file_db(self):
        with open(self.file_db_path, "w") as f:
            self.tags = json.dump(self.files, f)

    def save_tag_db(self):
        with open(self.tag_db_path, "w") as f:
            self.tags = json.dump(self.tags, f)

    #---files management---
    def set_source_path(self, path):
        self.path = path
        with open("config.json", "w") as f:
            json.dump({
                "file_db_path": self.file_db_path,
                "tag_db_path": self.tag_db_path,
                "files_path": self.files_path,
                "source_path": self.files_source_path
            })

    def add_file(self, source="", name="", abstr=""):
        if "/" in source:
            filename = source.split("/")[-1]
        else:
            filename = source
        
        if len(self.source_file_path) > 0:
            path = f"{self.source_file_path}/{source}"

        filename = path
        shutil.copy(source, self.files_path)
        os.rename(f"{self.files_path}/{filename}", f"{self.files_path}/{self.current_file_id}.{filename.split(".")[-1]}")
        
        self.file_data["files"][self.current_file_id] = {
            "name": name,
            "abstr": abstr,
            "tags": []
        }
        
        self.current_file_id += 1



    def remove_file(self, file_id):
        pass

    def edit_file(self, file_id, **kwargs):
        pass

    def show_file(self, file_id):
        pass

    def add_filetag(self, file_id, tag):
        pass

    def remove_filetag(self, file_id, tag):
        pass

    def list_files(self, has_name=0, has_abstr=0, in_name="", in_abstr="", upper_tags=-1, group_by="", **tags):
        pass

    def get_file(self, file_id, deep_info=False):
        pass

    #---tags management---
    def add_tag(self, tag, tag_field="", name=""):
        pass

    def remove_tag(self, tag):
        pass

    def edit_tag(self, tag, **kwargs):
        pass

    def add_tag_trail(self, tag, tag_trails):
        pass

    def remove_tag_trail(self, tag, tag_trail):
        pass

    def add_tag_field(self, tag_field):
        pass

    def remove_tag_field(self, tag_field):
        pass
    