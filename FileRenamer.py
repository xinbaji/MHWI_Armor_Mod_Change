import rarfile
import zipfile
from abc import ABC
import os
import re
from Log import Log
from armor import Armor
import shutil
class FileRenamer:
    def __init__(self,filepath:str,target_model_name):
        self.logger = Log("FileRenamer", "d").logger
        self.current_model_address = None
        self.current_model_name = None
        self.current_filelist = []
        self.filepath = filepath
        self.filename = self.get_file_name(filepath)
        self.filedir=filepath.replace(self.filename,"")
        self.unzip = self.check_file_format(self.filepath)


        self.current_work_location=os.getcwd()
        if not os.path.exists("armor"):
            os.makedirs("armor",exist_ok=True)
        if not os.path.exists("output"):
            os.makedirs("output",exist_ok=True)
        self.armor=Armor()
        self.armordir_location=os.path.join(os.getcwd(),"armor")
        self.target_model_name=target_model_name
        self.target_model_address:str=""
        self.target_filelist=[]
    def start(self):

        self.unzip.extract(self.filepath)

        self.target_model_address=self.get_target_model_address()
        self.current_filelist=self.get_file_list(self.armordir_location)
        self.current_model_address=self.get_current_model_address()
        self.current_model_name=self.get_current_model_name()
        self.target_filelist=self.get_target_filelist()
        self.file_rename()
        self.unzip.compress(self.filename,self.target_model_name)
        self.del_armor_temp_file()
    def del_armor_temp_file(self):
        shutil.rmtree(self.armordir_location)
    def get_file_name(self,path:str):
        self.logger.debug("filepath:"+path)
        for i in range(len(path)-1,0,-1):
            if path[i] == "/" or path[i] == "\\":
                self.logger.debug("filename:"+path[i+1:len(path)-4])
                return path[i+1:len(path)-4]
            else:
                continue
        self.logger.error("未找到文件名")
        return None

    def check_file_format(self,filepath):
        if ".zip" in filepath or ".ZIP" in filepath:
            return ZIP()
        elif ".rar" in filepath or ".RAR" in filepath:
            return RAR()
        else:
            self.logger.error("非法的文件格式，仅支持RAR或ZIP格式")
            return None
    def get_file_list(self,path):
        for path,dir,file in os.walk(path):
            if len(file) != 0:
                for i in file:
                    string=os.path.join(path, i)
                    self.current_filelist.append(string)
        self.logger.debug("current filelist:"+str(self.current_filelist))
        return self.current_filelist


    def get_current_model_address(self):
        ex="pl\\\\f_equip\\\\(.*?)\\\\arm"
        for i in self.current_filelist:
            match=re.findall(ex, i)
            if len(match) != 0:
                self.logger.debug("current model address:"+str(match[0]))
                return match[0]
            else:
                continue
        return None

    def get_current_model_name(self):
        name=self.armor.get_armor_name(self.current_model_address)
        self.logger.debug("current model name:"+name)
        return name

    def get_target_model_address(self):
        address=self.armor.get_model_address(self.target_model_name)
        self.logger.debug("target model address:"+address)
        self.logger.debug("target model name:"+self.target_model_name)
        return address

    def get_target_filelist(self):
        for i in self.current_filelist:
            self.target_filelist.append(i)
        current_model_address_num=self.current_model_address.replace("pl","")
        target_model_address_num=self.target_model_address.replace("pl","")
        self.logger.debug("current model address num:"+current_model_address_num)
        self.logger.debug("target model address num:" + target_model_address_num)
        for i in range(0,len(self.target_filelist),1):
            self.target_filelist[i]=self.target_filelist[i].replace(current_model_address_num,target_model_address_num)
        self.logger.debug("target filelist:"+str(self.target_filelist))
        return self.target_filelist
    def file_rename(self):
        ex="(.*?)\\\\arm\\\\mod\\\\"
        string=self.current_filelist[0]
        current_dir=re.findall(ex,string)
        current_model_address_num = self.current_model_address.replace("pl", "")
        target_model_address_num = self.target_model_address.replace("pl", "")
        if len(current_dir) !=0:
            target_dir=current_dir[0].replace(current_model_address_num,target_model_address_num)
            os.rename(current_dir[0], target_dir)
        for i in range(0,len(self.current_filelist),1):

            self.logger.info("renaming "+self.current_filelist[i]+" to "+self.target_filelist[i])
            self.current_filelist[i] = self.current_filelist[i].replace(self.current_model_address,
                                                                        self.target_model_address)
            os.rename(self.current_filelist[i],self.target_filelist[i])
        self.logger.info("file rename completed")

class CompressionStrategy(ABC):
    def __init__(self):
        pass
    def compress(self,filename,target_model_name):
        pass
    def extract(self,path):
        pass
class RAR(CompressionStrategy):
    def __init__(self):
        super().__init__()
        self.current_work_location=os.path.join(os.getcwd(),"armor")
        self.output_location=os.path.join(os.getcwd(),"output")
        self.UnRAR_location=os.path.join(os.getcwd(),"UnRAR.exe")
        rarfile.UNRAR_TOOL=self.UnRAR_location
    def compress(self,filename,target_model_name):
        zip = zipfile.ZipFile(self.output_location + "\\" + filename + "_" + target_model_name + ".zip", "w",
                              zipfile.ZIP_DEFLATED)
        for path, dirnames, filenames in os.walk(self.current_work_location):
            # 去掉目标跟路径，只对目标文件夹下边的文件及文件夹进行压缩
            fpath = path.replace(self.current_work_location, '')

            for filename in filenames:
                zip.write(os.path.join(path, filename), os.path.join(fpath, filename))
        zip.close()
    def extract(self,path):
        self.rf = rarfile.RarFile(path, mode='r')
        self.rf_list =self. rf.namelist()
        self.rf.extractall(self.current_work_location)
        self.rf.close()
class ZIP(CompressionStrategy):
    def __init__(self):
        super().__init__()
        self.current_work_location = os.path.join(os.getcwd(),"armor")
        self.output_location = os.path.join(os.getcwd(), "output")
    def compress(self,filename,target_model_name):
        zip = zipfile.ZipFile(self.output_location + "\\" + filename + "_" + target_model_name + ".zip", "w",
                              zipfile.ZIP_DEFLATED)
        for path, dirnames, filenames in os.walk(self.current_work_location):
            # 去掉目标跟路径，只对目标文件夹下边的文件及文件夹进行压缩
            fpath = path.replace(self.current_work_location, '')

            for filename in filenames:
                zip.write(os.path.join(path, filename), os.path.join(fpath, filename))
        zip.close()
        zip.close()
    def extract(self,path):
        self.zip_file = zipfile.ZipFile(path)
        self.zip_list = self.zip_file.namelist()  # 得到压缩包里所有文件  # 循环解压文件到指定目录
        self.zip_file.extractall(self.current_work_location)
        self.zip_file.close()


FileRenamer(f"C:\\Users\cyh\PycharmProjects\MHWI_Armor_Mod_Change\芒星七实替换守护者.rar","【苍世武士】服装").start()