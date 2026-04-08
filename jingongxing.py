import re
import time
import sys

class AggressionFSA:
    """
    Python 版进攻性状态机
    使用正则捕获组来模拟下推自动机的行为
    """
    def __init__(self):
        self.pattern_str = r"(一点进攻性没有)"
        self.core_str = r"(他们)"
        
    def analyze(self, text: str):
        print(f"{'='*40}")
        print(f" Python 进攻性扫描仪 (v1.0) ".center(40, "#"))
        print(f"{'='*40}\n")
        
        # 预处理：去掉反引号和空格
        raw_content = text.replace("`", "").replace(" ", "").strip()
        
        # 使用正则查找所有重复项
        repeats = re.findall(self.pattern_str, raw_content)
        depth = len(repeats)
        
        # 检查是否以“他们”结尾
        has_core = raw_content.endswith("他们")
        
        # 模拟扫描动画
        for i in range(depth):
            sys.stdout.write(f"\r正在处理第 {i+1}/{depth} 层嵌套... {'·' * (i % 4)}")
            sys.stdout.flush()
            time.sleep(0.1)
        
        print("\n\n扫描完成！结果公示：")
        
        if not has_core:
            print(" [!] 错误：未检测到终止符『他们』。")
            print(" 判定：这只是一段无意义的乱码。")
            return

        # 计算数值
        aggression_index = depth ** 1.5 * 10  # 使用幂函数增加非线性增长感
        
        color_code = "\033[32m" # 绿色
        if aggression_index > 80: color_code = "\033[31m" # 红色
        elif aggression_index > 40: color_code = "\033[33m" # 黄色

        print(f" - 递归深度: {depth}")
        print(f" - 进攻性等级: {color_code}{aggression_index:.2f}\033[0m")
        
        self._print_syntax_tree(depth, has_core)
        self._print_verdict(aggression_index)

    def _print_syntax_tree(self, depth: int, has_core: bool):
        """打印 ASCII 艺术风格的语法树"""
        if depth == 0:
            return
        
        print(f"\n{'─'*40}")
        print(" 🌳 语法树 (Parse Tree) ".center(40))
        print(f"{'─'*40}\n")
        
        phrase = "一点进攻性没有"
        # 构建每层的节点信息
        nodes = [("S", True)]  # (label, is_branch)
        for i in range(depth):
            nodes.append((f"phrase({phrase})", False))
        if has_core:
            nodes.append(("core(他们)", False))
        
        # ASCII 树形结构
        lines = []
        lines.append("S")
        
        if depth == 1 and has_core:
            lines.append("├── phrase(一点进攻性没有)")
            lines.append("└── core(他们)")
        elif depth >= 1:
            # 右递归结构: S -> phrase + S
            for i in range(depth):
                prefix = "│   " * i
                connector = "├──" if i < depth - 1 else "├──"
                if i < depth - 1:
                    lines.append(f"{prefix}├── phrase(一点进攻性没有)")
                    lines.append(f"{prefix}│   └── S")
                else:
                    # 最后一层
                    if has_core:
                        lines.append(f"{prefix}├── phrase(一点进攻性没有)")
                        lines.append(f"{prefix}└── core(他们)")
                    else:
                        lines.append(f"{prefix}└── phrase(一点进攻性没有)")
        
        for line in lines:
            print(f"  {line}")
        print()

    def _print_verdict(self, score):
        if score == 0:
            print(" 评语：这就是普通的代词，你想多了。")
        elif score < 30:
            print(" 评语：他在夸你礼貌。")
        elif score < 70:
            print(" 评语：这已经不是一般的文法了，这是在叠 Buff。")
        else:
            print(" 评语：防御！快防御！堆栈即将溢出，对方正在通过递归摧毁你的意志！")

# 测试运行
if __name__ == "__main__":
    scanner = AggressionFSA()
    
    samples = [
        "一点进攻性没有他们",
        "一点进攻性没有 `一点进攻性没有他们`",
        "一点进攻性没有`一点进攻性没有 `一点进攻性没有 `一点进攻性没有他们```",
        "一点进攻性没有 一点进攻性没有 一点进攻性没有 一点进攻性没有 一点进攻性没有 他们",
        "一点进攻性没有`一点进攻性没有 `一点进攻性没有 `一点进攻性没有 `一点进攻性没有 `一点进攻性没有 `一点进攻性没有 `一点进攻性没有 `一点进攻性没有 `一点进攻性没有他们``````````",
    ]
    
    for idx, sample in enumerate(samples, 1):
        print(f"\n{'#'*60}")
        print(f" # Sample {idx}/5 ".ljust(59) + "#")
        print(f"{'#'*60}")
        print(f" 输入: {sample}\n")
        scanner.analyze(sample)
        print()