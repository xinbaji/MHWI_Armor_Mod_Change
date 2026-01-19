from FileRenamer import FileRenamer
'''
先安装依赖 在环境中安装：
pip install rarfile -i https://pypi.org/simple
pip install zipfile -i https://pypi.tuna.tsinghua.edu.cn/simple
pip install shutil -i https://pypi.tuna.tsinghua.edu.cn/simple

'''
filepath=input("请输入mod文件地址：")
'''准备修改怪猎外观mod的文件地址 支持rar和zip 例子："C:\\Users\cyh\PycharmProjects\MHWI_Armor_Mod_Change\芒星七实替换守护者.rar"'''
target_model_name=""
'''目标外观的名称 需要从armor.py中 复制完整的外观名称到这里 例子：【苍世武士】服装'''
FileRenamer(filepath,target_model_name).start()