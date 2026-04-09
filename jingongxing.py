import re
import time
import sys
import os
import argparse
from graphviz import Digraph


class AggressionFSA:
    """
    Python 版进攻性状态机
    优化：DFA/NFA/Regex 只生成一次，语法树为每个样本生成
    """
    def __init__(self):
        self.pattern_str = r"(一点进攻性没有)"
        self.core_str = r"(他们)"
        self.output_dir = "."
        self.custom_font = None  # 自定义字体路径或字体名称
        self._static_graphs_rendered = False  # 标记静态图是否已生成

    def analyze(self, text: str, sample_idx: int = None, render_graph: bool = False):
        print(f"{'='*40}")
        print(f" Python 进攻性扫描仪 ".center(40, "#"))
        print(f"{'='*40}\n")

        # 预处理：去掉反引号和空格
        raw_content = text.replace("`", "").replace(" ", "").strip()

        # 使用正则查找所有重复项
        repeats = re.findall(self.pattern_str, raw_content)
        depth = len(repeats)

        # 检查是否以"他们"结尾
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

        color_code = "\033[32m"  # 绿色
        if aggression_index > 80:
            color_code = "\033[31m"  # 红色
        elif aggression_index > 40:
            color_code = "\033[33m"  # 黄色

        print(f" - 递归深度: {depth}")
        print(f" - 进攻性等级: {color_code}{aggression_index:.2f}\033[0m")

        self._print_syntax_tree(depth, has_core)
        self._print_verdict(aggression_index)

        # 图形渲染
        if render_graph:
            print(f"\n{'─'*40}")
            print(" 🎨 正在生成图形可视化... ".center(40))
            print(f"{'─'*40}\n")

            # 静态图只生成一次
            if not self._static_graphs_rendered:
                self.render_dfa(depth, has_core)
                self.render_nfa(depth, has_core)
                self.render_regex()
                self._static_graphs_rendered = True
                print("  ℹ️  DFA/NFA/Regex 为通用结构，已生成一次")

            # 语法树每个样本都生成
            if sample_idx is not None:
                self.render_syntax_tree_graph(depth, has_core, sample_idx)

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

    # ========== 图形渲染 ==========

    def _safe_filename(self, base: str, sample_idx: int = None) -> str:
        if sample_idx is not None:
            return os.path.join(self.output_dir, f"{base}_sample_{sample_idx}")
        return os.path.join(self.output_dir, base)

    def render_dfa(self, depth: int, has_core: bool):
        """渲染 DFA（确定性有限自动机）- 通用版本"""
        dot = Digraph(comment="DFA", format="png")
        
        # 设置字体
        font_name = self.custom_font if self.custom_font else "Microsoft YaHei"
        
        dot.attr(rankdir="LR", size="12,7.5", dpi="300", bgcolor="#1a1a2e", fontcolor="#eee", fontname=font_name)
        dot.attr("node", shape="circle", style="filled", fillcolor="#16213e", fontcolor="#e0e0e0", fontname=font_name, fontsize="18")
        dot.attr("edge", color="#0f3460", fontcolor="#a0a0a0", fontname=font_name, fontsize="15")

        dot.node("q0", "q₀", peripheries="1", fillcolor="#16213e")  # 起始状态
        dot.node("q1", "q₁", peripheries="2", fillcolor="#e94560")  # 接受状态

        # 自环：读取"一点进攻性没有"
        dot.edge("q0", "q0", label='"一点进攻性没有"*', color="#533483", fontcolor="#c0c0c0")
        # 转移到接受状态
        dot.edge("q0", "q1", label='"他们"', color="#e94560", fontcolor="#e94560", penwidth="2.0")

        # 起始箭头
        dot.node("start", "", shape="point", width="0.3", fillcolor="#eee")
        dot.edge("start", "q0", color="#eee")

        filepath = self._safe_filename("dfa")
        dot.render(filepath, cleanup=True)
        print(f"  ✓ DFA 图已保存: {filepath}.png")

    def render_nfa(self, depth: int, has_core: bool):
        """渲染 NFA（非确定性有限自动机）- 通用版本，带 ε 转移"""
        dot = Digraph(comment="NFA", format="png")
        
        # 设置字体
        font_name = self.custom_font if self.custom_font else "Microsoft YaHei"
        
        dot.attr(rankdir="LR", size="12,7.5", dpi="300", bgcolor="#1a1a2e", fontcolor="#eee", fontname=font_name)
        dot.attr("node", shape="circle", style="filled", fillcolor="#16213e", fontcolor="#e0e0e0", fontname=font_name, fontsize="16")
        dot.attr("edge", color="#0f3460", fontcolor="#a0a0a0", fontname=font_name, fontsize="14")

        # NFA 状态: q0(start) ->ε q1 ->phrase q2 ->ε q1(loop) / ->ε q3 ->他们 q4(accept)
        dot.node("q0", "q₀", peripheries="1", fillcolor="#16213e")
        dot.node("q1", "q₁", peripheries="1", fillcolor="#1a3a5c")
        dot.node("q2", "q₂", peripheries="1", fillcolor="#1a3a5c")
        dot.node("q3", "q₃", peripheries="1", fillcolor="#1a3a5c")
        dot.node("q4", "q₄", peripheries="2", fillcolor="#e94560")

        # ε 转移
        dot.edge("q0", "q1", label="ε", style="dashed", color="#533483", fontcolor="#a855f7")
        dot.edge("q2", "q1", label="ε", style="dashed", color="#533483", fontcolor="#a855f7")
        dot.edge("q2", "q3", label="ε", style="dashed", color="#533483", fontcolor="#a855f7")

        # 实转移
        dot.edge("q1", "q2", label='"一点进攻性没有"', color="#0ea5e9", fontcolor="#7dd3fc")
        dot.edge("q3", "q4", label='"他们"', color="#e94560", fontcolor="#e94560", penwidth="2.0")

        # 起始箭头
        dot.node("start", "", shape="point", width="0.3", fillcolor="#eee")
        dot.edge("start", "q0", color="#eee")

        filepath = self._safe_filename("nfa")
        dot.render(filepath, cleanup=True)
        print(f"  ✓ NFA 图已保存: {filepath}.png")

    def render_syntax_tree_graph(self, depth: int, has_core: bool, sample_idx: int):
        """渲染语法树为图片 - 每个样本不同"""
        dot = Digraph(comment="SyntaxTree", format="png")
        
        # 设置字体
        font_name = self.custom_font if self.custom_font else "Microsoft YaHei"
        
        dot.attr(rankdir="TB", size="12,9", dpi="300", bgcolor="#1a1a2e", fontcolor="#eee", fontname=font_name)
        dot.attr("node", style="filled", fontname=font_name, fontsize="16")
        dot.attr("edge", color="#334155", fontcolor="#94a3b8", fontname=font_name, fontsize="14")

        phrase = "一点进攻性没有"

        # 根节点 S
        dot.node("root", "S", shape="ellipse", fillcolor="#6366f1", fontcolor="#fff", fontsize="20")

        prev_id = "root"
        for i in range(depth):
            node_id = f"phrase_{i}"
            is_last = (i == depth - 1)

            dot.node(node_id, phrase, shape="box", fillcolor="#0ea5e9", fontcolor="#fff", rounded="true")
            dot.edge(prev_id, node_id, color="#475569")

            if is_last and has_core:
                core_id = "core"
                dot.node(core_id, "他们", shape="diamond", fillcolor="#e94560", fontcolor="#fff", fontsize="18")
                dot.edge(prev_id, core_id, color="#e94560", penwidth="2.0")
            elif not is_last:
                s_id = f"S_{i+1}"
                dot.node(s_id, "S", shape="ellipse", fillcolor="#6366f1", fontcolor="#fff")
                dot.edge(prev_id, s_id, color="#475569", style="dotted")
                prev_id = s_id

        filepath = self._safe_filename("syntax_tree", sample_idx)
        dot.render(filepath, cleanup=True)
        print(f"  ✓ 语法树图已保存: {filepath}.png")

    def render_regex(self):
        """渲染正则表达式结构图 - 通用版本"""
        dot = Digraph(comment="Regex", format="png")
        
        # 设置字体
        font_name = self.custom_font if self.custom_font else "Microsoft YaHei"
        
        dot.attr(rankdir="TB", size="9,7.5", dpi="300", bgcolor="#1a1a2e", fontcolor="#eee", fontname=font_name)
        dot.attr("node", style="filled", fontname=f"Consolas, {font_name}", fontsize="16")
        dot.attr("edge", color="#334155", fontcolor="#94a3b8", fontname=font_name, fontsize="14")

        # 正则: (一点进攻性没有)* 他们
        dot.node("regex", r"(一点进攻性没有)* 他们", shape="ellipse", fillcolor="#8b5cf6", fontcolor="#fff", fontsize="18")

        dot.node("group", "(...)*", shape="box", fillcolor="#0ea5e9", fontcolor="#fff", style="rounded")
        dot.node("literal", '"他们"', shape="diamond", fillcolor="#e94560", fontcolor="#fff")

        dot.node("star", "*", shape="circle", fillcolor="#f59e0b", fontcolor="#000", width="0.6")
        dot.node("phrase", '"一点进攻性没有"', shape="box", fillcolor="#10b981", fontcolor="#fff", style="rounded")

        dot.edge("regex", "group", color="#818cf8")
        dot.edge("regex", "literal", color="#f87171")
        dot.edge("group", "star", color="#fbbf24")
        dot.edge("group", "phrase", color="#34d399")

        filepath = self._safe_filename("regex")
        dot.render(filepath, cleanup=True)
        print(f"  ✓ 正则结构图已保存: {filepath}.png")


# 测试运行
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Python 进攻性扫描仪")
    parser.add_argument("--graph", action="store_true", help="生成 DFA/NFA/语法树/正则 的 PNG 图片")
    parser.add_argument("--output-dir", default="graph_image", help="图片输出目录 (默认: graph_image)")
    parser.add_argument("--font", default=None, help="自定义字体名称或.ttf文件绝对路径。建议使用已安装的字体名称（如 'LXGW WenKai Mono Medium'），或提供.ttf文件路径（需先安装到系统）")
    args = parser.parse_args()

    scanner = AggressionFSA()
    scanner.output_dir = args.output_dir
    
    # 设置自定义字体
    if args.font:
        # 检查是否是文件路径
        if os.path.exists(args.font) and args.font.lower().endswith(('.ttf', '.otf')):
            print(f"⚠ 检测到字体文件路径: {args.font}")
            print(f"💡 提示: Graphviz 需要使用已安装的字体名称，而非文件路径。")
            print(f"   请先双击安装该字体，然后使用字体名称，例如:")
            print(f"   --font \"LXGW WenKai Mono Medium\"")
            print(f"   或者忽略此提示继续尝试...\n")
            scanner.custom_font = args.font
        else:
            # 假设是字体名称
            scanner.custom_font = args.font
            print(f"✓ 使用自定义字体: {args.font}")
    
    if not os.path.exists(args.output_dir):
        os.makedirs(args.output_dir, exist_ok=True)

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
        scanner.analyze(sample, sample_idx=idx, render_graph=args.graph)
        print()
