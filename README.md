# MHWI 外观 Mod 修改工具

## 项目简介

这是一个为《怪物猎人世界》（Monster Hunter: World）的外观 Mod 进行修改和替换幻化装备的工具。通过本工具，用户可以轻松修改游戏中的外观 Mod 文件，实现装备的替换功能。

## 功能特性

- **支持多种压缩格式**：支持 `.rar` 和 `.zip` 格式的 Mod 文件。
- **简单易用**：通过指定目标外观名称和文件路径，即可完成替换操作。
- **自动化处理**：工具会自动完成文件的解压、修改和重新打包。

## 安装依赖

在运行本工具之前，请确保已安装以下依赖库：

```bash
pip install rarfile -i https://pypi.org/simple
pip install zipfile -i https://pypi.tuna.tsinghua.edu.cn/simple
pip install shutil -i https://pypi.tuna.tsinghua.edu.cn/simple
```

## 使用方法

1. **准备文件**：
   - 将需要修改的 Mod 文件（`.rar` 或 `.zip`）目录复制到MHWI_Armor_Mod_Change.py中的filepath。
   - 示例文件路径：`C:\Users\cyh\PycharmProjects\MHWI_Armor_Mod_Change\芒星七实替换守护者.rar`

2. **指定目标外观**：
   - 从 `armor.py` 文件中复制完整的外观名称到 `target_model_name` 变量中。
   - 示例外观名称：`【苍世武士】服装`

3. **运行工具**：
   - 在 `MHWI_Armor_Mod_Change.py` 中设置 `filepath` 和 `target_model_name` 后，运行脚本：
     ```python
     FileRenamer(filepath, target_model_name).start()
     ```

## 示例

```python
filepath = "C:\\Users\\cyh\\PycharmProjects\\MHWI_Armor_Mod_Change\\芒星七实替换守护者.rar"
target_model_name = "【苍世武士】服装"
FileRenamer(filepath, target_model_name).start()
```

## 注意事项

- 确保 Mod 文件的路径和名称正确。
- 目标外观名称必须与 `armor.py` 中的名称完全一致。
- 工具运行时会自动处理文件，请勿手动修改中间文件。
- 未来会准备写个简单的GUI方便使用
## 贡献与反馈

如有任何问题或建议，欢迎提交 Issue 或 Pull Request！

---

**Happy Hunting!**