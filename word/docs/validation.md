# 制作与验证记录

本次检查标准黑白和技术文档两套模板的标题层级、引用、链接、表宽与分页。

## 验证环境与结果

| 项目 | 实际使用或结果 |
|---|---|
| 制作环境 | WSL Ubuntu 24.04，Python 3.12 标准库 |
| 导出引擎 | Windows 已安装的 Pandoc 2.18 |
| Word 渲染 | Microsoft Word 16.0，Build 16.0.20527 |
| 标准文档预览 | 2 页，实际字体含 SimSun、SimHei、Times New Roman、Consolas |
| 技术文章预览 | 3 页，实际字体含 Microsoft YaHei、Times New Roman、Consolas、Cambria Math |
| 元素覆盖预览 | 4 页，检查各级标题、目录、嵌套列表、任务列表、引用、代码、表格、图片、公式、脚注、链接与分隔线 |
| 分页检查 | 标准版 4 页、技术版 5 页，70 行代码、45 行表格，续页表头和末尾标记完整 |
| 对齐检查 | 两套模板 × Markdown/native 输入 × 同时启用或关闭两项 Lua 配置，共 8 份导出。检查表宽、列对齐、引用中的文字与代码链接、题注、行内和独立图片 |
| 内容保真 | 逐块比较 Markdown 与 DOCX 的代码文本，保留空行、缩进、特殊符号和中文 |
| 文件结构 | DOCX ZIP/XML 可解析；图片内嵌；公式为 OMML；脚注与页码域存在；无字体文件或宏 |
| PDF 检查 | 检查实际使用的字体和文字横向边界，普通英文单词不在中间断开 |

使用 Pandoc 的 Markdown 输入和 Typora 导出所用的 native AST 输入。用带空格的 Windows 路径核对了参数分词与 Pandoc 执行。未操作 Typora 导出界面或修改其偏好设置。两项 Lua 配置对 HTML 输出无影响。

PDF 由本机 Word 生成。两份启用过滤器的 native 对齐样例均为 1 页，表格铺满正文，独立图片居中，行内图片跟随正文，显式指定正文样式的图片保持左对齐。未验证 WPS、macOS Word 或其他 Pandoc 版本。

## 两套样式的分工

标准版所有命名样式中的文字颜色都是 `000000`，链接保留下划线，代码保留等宽结构但不使用彩色高亮。标题通过字号和字重区分，无蓝色标题或装饰线。正文中文 12 pt 宋体、英文 Times New Roman，标题中文黑体。

技术版正文中文用 11 pt 微软雅黑，英文用 Times New Roman，代码用 9.5 pt Consolas，中文注释用微软雅黑。正文和标题保持黑色，引用使用浅灰蓝底纹和左侧标线，链接使用墨蓝色下划线。代码配色区分关键词、字符串、数字和注释。

两套均明确设置 Normal、Body Text、First Paragraph、Compact、Heading 1–9、Source Code、Verbatim Char、表格、脚注、题注、目录等相关样式，避免只改正文而漏掉标题后首段、列表或表格。列表由 Pandoc 输出为 Word 原生编号结构，不转换成手工符号。

## 关键实现依据

Typora 官方提供 Word 的“Style Reference”入口，且允许建立多个导出预设，所以不需要安装 Typora 插件。[Typora 导出文档](https://support.typora.io/Export/)

参考 DOCX 的样式和页面属性会用于新文档，参考文件的正文不会复制进去；编辑器的 CSS 不是 Word 的排版样式。[Pandoc reference-doc](https://pandoc.org/MANUAL.html#option--reference-doc)

代码段落、行内代码和语法标记分别定义样式。配色预先写进参考文件的语法标记字符样式，实测 Pandoc 2.18 会保留这些定义，因此最终每套只分发一个 DOCX，不要求用户配置 `.theme` 文件。[Pandoc DOCX writer 源码](https://github.com/jgm/pandoc/blob/main/src/Text/Pandoc/Writers/Docx.hs)

本机 Word 对照实验发现，文档默认设置会影响实际字体选择，即使字体属性显示为 Consolas，PDF 中仍可能出现替代字体。最终将文档默认值保持中性，把中英文字体显式放到命名样式中，并用 PDF 字体列表验证了结果。该结论来自本机对照实验，不表示所有 Word/Pandoc 版本都会出现同一问题。

正文按单词边界换行，代码允许在字符层面视觉折行。DOCX 中的原始代码文本不变；同时避免将长代码块设置为整段不可分页。[Open XML WordWrap 定义](https://learn.microsoft.com/en-us/dotnet/api/documentformat.openxml.wordprocessing.wordwrap)

普通表格只使用模板时，Pandoc 2.18 直接写入 `tblW=auto`，窄表按 `Table` 样式居中。启用 [reading.lua](../filters/reading.lua) 后写入 `pct/5000`，即正文宽度的 100%。对照同一张三列窄表，首列文字起点从距页面左侧 250.73 pt 移到 62.42 pt，与正文齐平。显式设定不等列宽的测试表导出前后列宽相同。样例和分页测试默认启用该配置，单独使用模板时需按[说明](../README.md#表格铺满正文)另行配置。

带题注图片使用 `CaptionedFigure`，图题使用 `ImageCaption`。无题注独立图片可用 [center-images.lua](../filters/center-images.lua) 映射到 `Figure`。详见[排版与字体说明](style-decisions.md)。

## 重现验证

构建与结构检查需要 Python 3.9 或更新版本（本仓库使用 3.12）和 Pandoc，不需要额外 Python 包。当前模板已用 Pandoc 2.18 验证；其他版本需重新检查导出结果。

生成 Word PDF 需要 Windows 上安装 Microsoft Word 及模板使用的字体；PDF 字体、边界和分页检查需要 Poppler 的 `pdffonts`、`pdftotext`，预览截图还需要 `pdftoppm` 和 Chromium/Chrome。Word PDF 验证在 WSL 中运行，Microsoft Word 导出脚本在 Windows PowerShell 中运行。

先进入仓库的 `word/` 目录；以下命令和相对路径均以该目录为起点。

将 `/path/to/pandoc` 换成本机 Pandoc 可执行文件路径。WSL 可使用 Windows 的 `pandoc.exe` 路径；命令行中的路径含空格时需加引号。

```bash
python3 scripts/build.py --pandoc /path/to/pandoc
python3 scripts/validate.py
python3 scripts/check_layout.py --pandoc /path/to/pandoc
python3 scripts/check_pagination.py --pandoc /path/to/pandoc
```

在 Windows PowerShell 中，从 `word/` 目录运行以下命令。先对刚生成的样例执行与 Typora「导出后」相同的列表调整，再渲染 PDF。脚本仅改写 `word/numbering.xml`。Windows 对共享路径有执行限制时，将脚本保存到本机目录后使用其完整路径。

```powershell
Get-ChildItem -Path examples, build/pagination -Filter *.docx -File | ForEach-Object {
    .\filters\compact-lists.ps1 $_.FullName
}
.\scripts\render-word.ps1 -CheckAlignment
.\scripts\render-word.ps1 -Sources @('build/pagination/standard.docx', 'build/pagination/technical.docx') -OutputDirectory 'build/pagination/previews'
.\scripts\render-word.ps1 -Sources @('build/layout/standard-native-centered.docx', 'build/layout/tech-native-centered.docx') -OutputDirectory 'build/layout/previews' -CheckAlignment
```

然后在 WSL 中检查实际字体、换行和分页结果（需要 Poppler）：

```bash
python3 scripts/validate_render.py
python3 scripts/render_previews.py --pandoc /path/to/pandoc --browser /path/to/chromium
```

`-CheckAlignment` 通过 Word 对象模型检查表格、图片和题注的实际对齐。`validate_render.py` 在 Word PDF 中测量列表标记与正文位置，检查每级 24 磅缩进、标记后约 7 磅的间隙。`check_layout.py` 的无配置样例保留为对照。

`render_previews.py` 生成 README 的四张对照图，需要 Pandoc、Chromium/Chrome 和 Poppler。将 `--browser` 换成本机浏览器可执行文件路径；Pandoc 和 Chromium 均在 PATH 中时，可省略这两个参数。

- 左侧 `*-markdown.png` 由 Pandoc 将各样例开头至第一张表格的内容转为 HTML，浏览器加载仓库中的 Quietype 渲染。WSL 下可加 `--font-dir /mnt/c/Windows/Fonts` 使用本机字体。Word 导出本身无需主题 CSS。
- 右侧 PNG 由 `pdftoppm` 提取各自 Word PDF 的完整第一页。两张示例表格均完整显示在第一页。

预览图宽 1200 px，保留在仓库中。截图用的 HTML 和浏览器临时文件放在被 Git 忽略的 `build/` 中，浏览器截图不需要额外的 Python 包。

如需生成发布包，在完整仓库根目录运行 `python3 scripts/package.py --version 0.3.0`。两个独立 ZIP 和 `SHA256SUMS` 写入被 Git 忽略的 `dist/`，具体操作见[发布说明](https://github.com/taifuer/typora-template/blob/main/docs/releasing.md)。

模板只负责排版，不承诺将任意 Mermaid、复杂 HTML、特殊提示块或公式交叉引用转换为原生 Word 内容。宽表格仍受列数和内容长度影响。字体缺失或阅读器不同也可能改变分页。
