# 排版与字体说明

适用于 Windows Typora 导出的常规报告和技术文章。

## 标题、引用与链接

文档标题与 Markdown 的六级标题分别设定字号，单位为 pt。标题保留 Word 大纲级别并与下一段同页。

| 模板 | 文档标题 | 一级 | 二级 | 三级 | 四级 | 五级 | 六级 | 正文 |
|---|---|---|---|---|---|---|---|---|
| 标准黑白 | 24 | 20 | 16 | 14 | 13 | 12.5 | 12 | 12 |
| 技术文档 | 25 | 20 | 16 | 14 | 12.5 | 11.5 | 11 | 11 |

中文引用使用正体。技术版采用浅灰蓝底、灰蓝色标线和墨蓝链接，标准版采用灰色标线和黑色链接。正文链接和已访问链接保留下划线，黑白打印时也能辨认。链接文字为行内代码时，Pandoc 2.18 默认采用代码字符样式。[可选配置](../README.md#表格铺满正文)会为这种代码使用继承自 `Hyperlink` 的 `Linked Code`，普通代码保持原样。

## 列表间距

[Pandoc 2.18 的 DOCX 导出器](https://github.com/jgm/pandoc/blob/2.18/src/Text/Pandoc/Writers/Docx.hs#L643-L667)会重新生成列表定义。在标准版中，原本圆点和数字编号后的空隙分别约为 20 和 15 磅。[紧凑列表](../README.md#紧凑列表)将标记右对齐，每级正文缩进 24 磅，标记末端到正文为 7 磅。两位数编号向左扩展，换行和同一项的续段与文字起点对齐。

## 图表宽度与对齐

Pandoc 2.18 给未指定列宽的表格直接写入自动宽度，单靠模板不能让窄表铺满正文。启用 [reading.lua](../filters/reading.lua) 后，过滤器对没有任何指定宽度的表格设置等比例初始列宽，使导出宽度为正文的 100%。Word 仍会根据内容调整各列，超长单词可能撑宽表格。参见 [Microsoft 对首选表宽的说明](https://learn.microsoft.com/en-us/dotnet/api/documentformat.openxml.wordprocessing.tablewidth?view=openxml-3.0.1)。

| 对象 | 默认做法 | 理由 |
|---|---|---|
| 带题注图片、窄表 | 在正文区域居中 | 与居中的题注位置一致 |
| 表格中的说明文字 | 默认左对齐，尊重 Markdown 设置 | 多行说明容易从同一起点阅读 |
| 数值列 | 示例使用右对齐 | 方便按位比较；需要小数点对齐时可在 Word 中进一步设置 |
| 简短标签列 | 按需居中 | 标签长度较短时容易扫描 |
| 图题、表题 | 居中，保持整段；图下、表上 | 避免题注自身跨页；图与下方题注、表题与下方表格保持相邻 |
| 正文、行内图片 | 左对齐，行内图片随文字 | 保持连续阅读的起点 |

文字左对齐、数字右对齐，以及列标题与列内容保持一致，参考了澳大利亚政府 Style Manual。它也建议统一表格的字体、边线和配色，并以线条或隔行底色帮助阅读长表。[Style Manual：Tables](https://www.stylemanual.gov.au/structuring-content/tables)

标准版继续使用细网格表格；技术版保留较少的竖线、浅色表头和隔行底色。两者分别服务于常规文档和技术文章，没有统一改成论文式三线表。

## 图片识别的边界

参考 DOCX 控制命名样式，不能根据段落是否含图片来改变正文样式。Pandoc 的 `implicit_figures` 会把独占一段、带说明文字的图片变为带题注的图；空说明图片不属于这一规则。[Pandoc：图片与题注](https://pandoc.org/MANUAL.html#extension-implicit_figures)

在本次 Pandoc 2.18 验证中，前者使用 `CaptionedFigure`，后者使用 `BodyText`。所以模板保留 `Figure` / `CaptionedFigure` 居中，并提供可选的 `filters/center-images.lua`，将独立的普通图片段落映射到已有的 `Figure` 样式。文字、图片尺寸、链接和题注内容保持不变。该配置同时支持本次测试的 Markdown 和 native AST 输入；不处理表格单元格、紧凑列表中的 Plain 内容或显式设置了 `custom-style` 的容器。

这是导出前的样式映射，导出的 DOCX 不需要宏，也不需要再运行后处理脚本。Lua 由 Pandoc 内置运行。[Pandoc：自定义样式](https://pandoc.org/MANUAL.html#custom-styles)、[Lua filters](https://pandoc.org/lua-filters.html)

### 可选：无题注图片自动居中

日常使用直接选择 DOCX 模板即可。若希望无题注的 `![](flow.png)` 也自动居中，可进行一次性配置：

1. 将 [center-images.lua](../filters/center-images.lua) 复制到模板所在的固定目录。
2. 在 Typora 的 Word 导出设置中，将下方参数添加到“自定义参数”，并换成实际的绝对路径。若已配置 `reading.lua`，用空格隔开两组参数。

   ```text
   --lua-filter "C:\Users\你的用户名\Documents\Typora Word\center-images.lua"
   ```

Pandoc 自带 Lua，无需单独安装。该配置只对 Word 导出生效；与文字同行的图片、表格单元格和显式指定段落样式的内容保留原有对齐。也可不配置，导出后直接在 Word 中将图片所在段落居中。

## 代码、目录与导出范围

技术版代码块标注 `python`、`javascript`、`json` 等语言后使用语法配色，未标注语言的代码保留等宽排版。长代码允许自然跨页和视觉换行，不插入额外源码换行；相邻示例间加一句说明可分隔连续的浅色区域。

需要目录时，可在 Word 导出项的“自定义参数”中设置 `--toc --toc-depth=3`。导出后在 Word 中右键目录，选择“更新域/更新整个目录”。模板不会自动插入目录或给标题编号。

样式参考控制字体、颜色和版面，内容结构由 Typora/Pandoc 转换。超宽表格可能需要在 Word 中调整列宽；Mermaid、复杂 HTML、特殊提示块和公式编号不属于纯样式模板的能力。[Typora 导出说明](https://support.typora.io/Export/)、[Pandoc 样式参考](https://pandoc.org/MANUAL.html#option--reference-doc)

## 为什么保留 Consolas

Consolas 是微软为编程和等宽文本设计的字体，随 Windows Vista 至 Windows 11 的多个版本提供，Windows 11 字体清单列出了常规、粗体、斜体和粗斜体。因此，面向 Windows 用户时，没有必要因担心额外安装而更换。[Consolas 官方说明](https://learn.microsoft.com/en-us/typography/font-list/consolas)、[Windows 11 字体清单](https://learn.microsoft.com/en-us/typography/fonts/windows_11_font_list)

| 候选 | 本项目的取舍 |
|---|---|
| Consolas | 保留为代码字体。等宽、面向代码设计，已在本机 Word PDF 中验证实际使用。 |
| Courier New | Windows 11 也提供这一等宽字体，但更换它不能消除中文字体和跨系统分页差异；当前没有足够收益。 |
| Times New Roman / Arial | 适合普通文字；比例字宽不适合依靠等宽字符保持代码缩进和列对齐。 |

普通英文继续使用 Times New Roman。代码中文注释仍使用微软雅黑，公式保留数学字体。模板不嵌入或分发字体。对缺少字体的阅读环境，优先提供已经渲染好的 PDF，而不是承诺 DOCX 在所有系统上完全一致。

## 其他样式检查

- 保留正文与标题的纯黑色，以及技术版克制的代码高亮。
- 保留标题与后文同页、正文孤行控制、代码自然跨页和长表重复表头。
- 为题注补上段内不分页，避免长题注被截成两页；不将整篇代码或整张长表强制锁在一页。
- 保留正文字号、行距和 A4 页边距，收紧列表和表格的上下间距。三份 Word 样例分别为 2、3、4 页。
