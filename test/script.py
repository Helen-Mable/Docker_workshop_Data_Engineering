from pathlib import Path
current_dir=Path.cwd()   #当前工作目录的绝对路径.运行命令时所在目录,不是脚本所在目录
#current_dir=Path('./')   #当前目录的相对路径表示
#print (current_dir)
#current_dir=Path(__file__).parent
current_file=Path(__file__).name
print(f"Files in {current_dir}: ")
for filepath in current_dir.iterdir():
    if filepath.name==current_file:
        continue
    print(f"-{filepath.name}")

    if filepath.is_file() and filepath.suffix==".txt":
        content=filepath.read_text("utf-8")
        print(f" Content:{content}")


