# Quietype 开发与验证

## 验证方式

日常样式调整优先用浏览器模拟，无需启动 Typora 窗口：脚本把 Markdown 转换为对应的元素结构，加载本机 Typora 的基础 CSS、CodeMirror、Mermaid、MathJax 和 Quietype，生成预览并测量布局。涉及编辑交互、应用导出流程或 Typora 版本变化时，再补充实机检查。

浏览器检查包括：

- 420、860、1920px 下检查正文与样例，748px 下生成两张竖版预览，另在 420 和 1360px 下检查图形和标记。页面无横向溢出，图片加载正常，普通表格铺满正文并保留列对齐。
- 实际 CodeMirror 的 Python、JavaScript、JSON、SQL 和纯文本渲染；插入并撤销后，代码内容与空行保持一致。
- Mermaid 流程图与时序图；自定义节点及默认节点的 `classDef` 配色得到保留。
- MathJax 行内公式、分式、上下标、对齐公式、矩阵和较宽公式；没有数学语法错误。
- Markdown 标记的展开与隐藏、源码模式标题和粗体、代码换行开关、宽表格滚动及字号偏好。
- 检查参考式链接定义 `[标签]: URL` 的行间距、短标签后的网址对齐，以及编辑长网址时的换行效果。可在 Typora 中打开[样例](../examples/style-coverage.md#参考式链接)查看定义和可选标题。
- 17px、20px 两种字号，编辑与导出两种页面状态，屏幕与打印两种媒体，每种配色 8 组检查。六级标题字号递减，脚注大小随正文缩放，普通链接、参考式链接、自动链接和链接内的行内代码都有下划线。墨蓝主题中，嵌套引用文字与底色的对比度为 7.16∶1，引用内链接为 6.39∶1。屏幕宽表可滚动，打印时允许长单词换行。
- Chromium 模拟的 6 页 PDF：检查 80 行代码与超长代码行、六列跨页表格、2 张 Mermaid、4 个公式及脚注；文本完整、表头重复正常，并逐页查看了渲染结果。这项检查不经过 Typora 原生导出流程。
- HTML 图注与表注：经过本机 Typora HTML 过滤器后，在 420、860px 窗口和 17px、20px 字号下检查编辑/导出结构，共 8 组；标题字号与颜色一致、居中且无横向溢出，普通 Markdown 说明仍保持正文样式。

先前曾在 Windows Typora 1.12.4 中检查中文字体回退、图形、公式和表格工具条。当前 README 的四张预览均由浏览器生成。

模拟不能替代中文输入法组合输入、原生表格行列操作、专注模式的光标跟随和 Typora 原生 PDF 导出检查，这些项目尚未完成专项验证。打印规则检查也不代表任意宽表都能缩入纸张；过长且不可换行的内容仍需要调整。不同 Typora 版本的解析及图形布局可能略有差异。

## 生成配色

在 `themes/quietype/` 下执行 `python3 scripts/build_variants.py`，三份独立 CSS 会写入 `build/themes/`。墨蓝与共同排版维护在 `quietype.css`，青绿和石板灰只替换配色变量。打包时自动生成三份文件。

## 生成预览

在仓库的 `themes/quietype/` 目录运行以下命令重新生成预览，需要 Python 3.9 或更新版本（本仓库使用 3.12）、Pandoc、Chromium/Chrome，以及本机 Typora 的 `resources` 目录，不需要额外 Python 包：

```bash
python3 scripts/render_theme_preview.py \
  --pandoc /path/to/pandoc \
  --browser /path/to/chromium \
  --typora-resources /path/to/Typora/resources
```

在 WSL 中可额外传 `--font-dir /mnt/c/Windows/Fonts`，用本机微软雅黑与 Consolas 渲染预览。四张组件 PNG 写入 `previews/`，本地 HTML、渲染器副本与测量记录写入忽略的 `build/theme-preview/`。该脚本不会生成实机截图。Typora 自带的 CSS、字体和 JavaScript 只从本机读取，不打包分发；预览脚本目前适配本机 1.12.4 的资源布局。

## 阅读与打印回归检查

在 Linux 或 WSL 中运行，需要 Python 3.9 或更新版本、Chromium/Chrome 和本机 Typora 的资源目录，不需要额外 Python 包：

```bash
python3 scripts/check_theme_details.py \
  --browser /path/to/chromium \
  --typora-resources /path/to/Typora/resources
```

该检查通过浏览器调试协议切换屏幕和打印媒体。结果写入 `build/theme-details/check.json`，可传 `--theme /path/to/older.css` 比较旧样式。

## 设计约定

标题采用递减字号，短间距的相邻标题仍能看出层级，参考 [GOV.UK 标题排版](https://design-system.service.gov.uk/styles/headings/)。链接同时使用颜色和下划线，遵循 [W3C 对链接辨识的建议](https://www.w3.org/WAI/WCAG22/Techniques/failures/F73)。表格宽度交给主题，单元格的左右对齐由作者设置，见 [Typora 表格说明](https://support.typora.io/Table-Editing/)。

Quietype 的全部主题样式写在 `quietype.css` 中，不导入其他主题 CSS，不引用外部字体或图片。预览仅加载 Typora 核心编辑器 CSS、渲染组件和 Quietype；脚本会拒绝主题中的 CSS 导入或外部资源引用。主题接口与文件命名参考 [Typora 主题开发文档](https://theme.typora.io/doc/Write-Custom-Theme/)。

图表标题按需添加，见[写法示例](../examples/quietype-captions.md)。主题为标准 HTML `figcaption` 和 `caption` 提供样式；不从图片 `alt` 自动生成图注，也不将相邻斜体段落识别为标题。这样可以保留普通 Markdown 的含义，同时避免依赖 Typora 编辑预览会过滤的自定义类名。相关限制见 [Typora HTML 说明](https://support.typora.io/HTML/)。

排版参考我们自己的 [Quietype WordPress 主题](https://github.com/taifuer/quietype)与[技术文章实例](https://taifua.com/libvirt-event-handler-two.html)：使用清楚的标题层级、克制的行内代码与引用样式。Typora 版保留纯白背景和更紧凑的间距。
