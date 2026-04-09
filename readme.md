# 进攻性 (JingGongXing)

> 最有进攻性的一集。

## 📊 可视化效果展示

本项目通过形式化自动机理论，对文本中的"进攻性"进行递归分析和可视化。以下是生成的各类图表：

### DFA（确定性有限自动机）

![DFA](graph_image/dfa.png)

*DFA 展示了状态转换的确定性过程*

---

### NFA（非确定性有限自动机）

![NFA](graph_image/nfa.png)

*NFA 通过 ε-转移展示了非确定性的状态跳转*

---

### 正则表达式结构

![Regex](graph_image/regex.png)

*正则表达式的语法树结构分解*

---

### 语法树示例

#### Sample 1 - 基础递归

![Syntax Tree Sample 1](graph_image/syntax_tree_sample_1.png)

#### Sample 2 - 双层递归

![Syntax Tree Sample 2](graph_image/syntax_tree_sample_2.png)

#### Sample 3 - 四层递归

![Syntax Tree Sample 3](graph_image/syntax_tree_sample_3.png)

#### Sample 4 - 五层递归

![Syntax Tree Sample 4](graph_image/syntax_tree_sample_4.png)

#### Sample 5 - 十层深度递归

![Syntax Tree Sample 5](graph_image/syntax_tree_sample_5.png)

*随着递归深度增加，语法树的复杂度呈指数级增长*

---

## 🔧 技术实现

本项目基于以下核心技术：

- **形式语言与自动机理论**：DFA、NFA、正则表达式
- **递归下降分析**：语法树构建
- **Graphviz 可视化**：自动生成高质量图表
- **Python 实现**：简洁高效的扫描器

---

## 📦 环境要求

- Python 3.8+
- [Graphviz](https://graphviz.org/) - 用于图形可视化
- [uv](https://github.com/astral-sh/uv) - 快速的 Python 包管理器和项目工具

## 🚀 快速开始

### 1. 安装 Graphviz

Graphviz 是生成图表所必需的系统级依赖，需要根据你的操作系统进行安装：

#### Windows

**方法一：使用 Scoop（推荐）**
```powershell
scoop install graphviz
```

**方法二：使用 Chocolatey**
```powershell
choco install graphviz
```

**方法三：手动安装**
1. 访问 [Graphviz 官网](https://graphviz.org/download/)
2. 下载 Windows 安装包
3. 运行安装程序并按照提示完成安装
4. 确保将 Graphviz 添加到系统 PATH 环境变量中

#### macOS

**方法一：使用 Homebrew（推荐）**
```bash
brew install graphviz
```

**方法二：使用 MacPorts**
```bash
sudo port install graphviz
```

#### Linux

**Ubuntu / Debian 及其衍生版**
```bash
sudo apt-get update
sudo apt-get install graphviz graphviz-dev
```

**Fedora / RHEL / CentOS**
```bash
# Fedora
sudo dnf install graphviz graphviz-devel

# RHEL/CentOS 7
sudo yum install graphviz graphviz-devel

# RHEL/CentOS 8+
sudo dnf install graphviz graphviz-devel
```

**Arch Linux / Manjaro**
```bash
sudo pacman -S graphviz
```

**openSUSE**
```bash
sudo zypper install graphviz graphviz-devel
```

**验证安装**
安装完成后，在终端运行以下命令验证 Graphviz 是否正确安装：
```bash
dot -V
```
如果显示版本号信息，则说明安装成功。

### 2. 设置 Python 虚拟环境

本项目使用 `uv` 作为包管理器，它比传统的 pip 更快更高效。

**如果你还没有安装 uv：**

Windows (PowerShell):
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

macOS / Linux:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

或者通过包管理器安装：
```bash
# macOS
brew install uv

# Windows (Scoop)
scoop install uv
```

**🇨🇳 国内用户推荐：使用一键安装 + 自动换源脚本**

由于网络原因，国内用户从官方源安装 uv 可能较慢。推荐使用 [uv-custom](https://gitee.com/wangnov/uv-custom) 提供的一键安装脚本，该脚本会自动配置国内镜像源，大幅提升下载速度：

Windows (PowerShell):
```powershell
irm https://gitee.com/wangnov/uv-custom/releases/latest/download/install.ps1 | iex
```

macOS / Linux:
```bash
curl -fsSL https://gitee.com/wangnov/uv-custom/releases/latest/download/install.sh | bash
```

该脚本会自动：
- 从国内镜像源下载 uv
- 配置 pip 使用清华/阿里等国内镜像源
- 设置环境变量

**创建虚拟环境(可选):**
```bash
# 创建虚拟环境
uv venv

# 下面都是可选的激活步骤
# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1

# Windows (CMD)
.venv\Scripts\activate.bat

# macOS / Linux
source .venv/bin/activate
```

### 3. 安装 Python 依赖

```bash
uv pip install graphviz
```

或者直接从txt安装依赖：
```bash
uv pip install -r ./requirements.txt
```

### 4. （可选）安装自定义字体

为了获得更美观的输出效果，可以安装自定义中文字体（如霞鹜文楷）：

```bash
uv run python install_font.py "X:\字体\霞鹜文楷LXGW_WenKai\lxgw-wenkai-v1.520\LXGWWenKaiMono-Medium.ttf"
```

按照提示安装字体后，使用字体名称运行程序。

## ▶️ 运行程序

### 基础运行

使用 `uv run` 可以直接在虚拟环境中运行脚本，无需手动激活环境：

```bash
uv run python ./jingongxing.py --graph
```

### 使用自定义字体

```bash
uv run python .\jingongxing.py --graph --font "LXGW WenKai Mono Medium"
```

### 指定输出目录

```bash
uv run python .\jingongxing.py --graph --output-dir "my_images"
```

### 可用参数

- `--graph`: 生成 DFA/NFA/语法树/正则 的 PNG 图片
- `--output-dir <路径>`: 图片输出目录 (默认: graph_image)
- `--font <字体名称或路径>`: 自定义字体（需先安装到系统）

## ❓ 常见问题

### 1. 找不到 dot 命令

如果在运行时出现类似 "dot: command not found" 的错误，说明 Graphviz 没有正确安装或未添加到 PATH 环境变量中。请重新检查上述 Graphviz 安装步骤。

### 2. graphviz Python 包未安装

如果出现 "ModuleNotFoundError: No module named 'graphviz'"，请确保已执行：
```bash
uv pip install graphviz
```

### 3. 权限问题（Linux/macOS）

如果在 Linux 或 macOS 上遇到权限问题，尝试：
```bash
chmod +x jingongxing.py
uv run ./jingongxing.py --graph
```

### 4. 字体加载失败

如果使用自定义字体时出现 Pango WARNING，说明：
- 字体文件路径不正确，或
- 字体未安装到系统

解决方案：
1. 使用 `install_font.py` 脚本安装字体
2. 或手动双击 `.ttf` 文件选择"为所有用户安装"
3. 使用字体名称而非文件路径

## 💻 开发

如需贡献代码或进行开发，建议：

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'Add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 开启 Pull Request

## 📄 许可证

[在此添加许可证信息]

## 📬 联系方式

[在此添加联系方式]
