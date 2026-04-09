"""
字体安装助手 - 帮助安装 .ttf 字体文件并获取字体名称
用法: python install_font.py <字体文件路径>
"""
import sys
import os
import subprocess
import winreg

def get_font_name_from_file(font_path):
    """从 TTF 文件中提取字体名称"""
    try:
        # 使用 fonttools 库（如果已安装）
        try:
            from fontTools.ttLib import TTFont
            font = TTFont(font_path)
            name_records = font['name'].names
            
            # 查找字体全名（nameID 4）
            for record in name_records:
                if record.nameID == 4 and record.platformID == 3:  # Windows Unicode
                    return str(record.toUnicode())
            
            # 备用：查找字体系列名（nameID 1）
            for record in name_records:
                if record.nameID == 1 and record.platformID == 3:
                    return str(record.toUnicode())
                    
            font.close()
        except ImportError:
            pass
        
        # 如果没有 fonttools，返回文件名作为备选
        return os.path.splitext(os.path.basename(font_path))[0]
        
    except Exception as e:
        print(f"⚠ 无法读取字体信息: {e}")
        return None

def install_font_windows(font_path):
    """在 Windows 上安装字体"""
    if not os.path.exists(font_path):
        print(f"❌ 错误: 字体文件不存在: {font_path}")
        return False
    
    # 获取系统字体目录
    fonts_dir = os.path.join(os.environ['WINDIR'], 'Fonts')
    font_name = os.path.basename(font_path)
    dest_path = os.path.join(fonts_dir, font_name)
    
    # 检查是否已安装
    if os.path.exists(dest_path):
        print(f"✓ 字体已安装: {font_name}")
        return True
    
    # 复制字体文件到系统字体目录
    try:
        import shutil
        shutil.copy2(font_path, dest_path)
        print(f"✓ 字体已复制到: {dest_path}")
        
        # 注册字体到系统
        try:
            key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, 
                                r"SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts",
                                0, winreg.KEY_SET_VALUE)
            winreg.SetValueEx(key, font_name, 0, winreg.REG_SZ, font_name)
            winreg.CloseKey(key)
            print(f"✓ 字体已注册到系统")
        except Exception as e:
            print(f"⚠ 注册字体时出错: {e}")
            print(f"  可能需要管理员权限，但字体文件已复制")
        
        return True
    except Exception as e:
        print(f"❌ 安装字体失败: {e}")
        print(f"  请以管理员身份运行此脚本")
        return False

def main():
    if len(sys.argv) < 2:
        print("用法: python install_font.py <字体文件路径>")
        print("\n示例:")
        print('  python install_font.py "X:\\字体\\霞鹜文楷\\LXGWWenKaiMono-Medium.ttf"')
        sys.exit(1)
    
    font_path = sys.argv[1]
    
    print("=" * 60)
    print("  字体安装助手".center(50))
    print("=" * 60)
    print(f"\n字体文件: {font_path}\n")
    
    # 提取字体名称
    font_name = get_font_name_from_file(font_path)
    if font_name:
        print(f"📝 检测到的字体名称: {font_name}")
    else:
        font_name = os.path.splitext(os.path.basename(font_path))[0]
        print(f"📝 使用文件名作为字体名称: {font_name}")
    
    print()
    
    # 询问是否安装
    response = input("是否要安装此字体到系统？(y/n): ").strip().lower()
    if response == 'y':
        print("\n正在安装字体...")
        if install_font_windows(font_path):
            print(f"\n✅ 安装成功！")
            print(f"\n现在可以使用以下命令生成图片:")
            print(f'  uv run python jingongxing.py --graph --font "{font_name}"')
        else:
            print(f"\n❌ 安装失败")
            print(f"\n你也可以手动安装:")
            print(f"  1. 右键点击字体文件")
            print(f"  2. 选择「为所有用户安装」")
            print(f"  3. 然后使用字体名称: {font_name}")
    else:
        print("\n取消安装。")
        print(f"\n如果字体已手动安装，可以使用:")
        print(f'  uv run python jingongxing.py --graph --font "{font_name}"')

if __name__ == "__main__":
    main()
