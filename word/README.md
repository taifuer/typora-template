# Typora Word 导出模板

两套面向 Windows Typora 的 Word 样式。选择一个参考 DOCX，即可导出带标题、代码、列表、图表和页码的文档。

| 模板 | 适用场景 | 样式 |
|---|---|---|
| **标准黑白** | 常规文档、报告、打印 | 宋体正文、黑体标题、黑白代码、细网格表格 |
| **技术文档** | 技术文章、开发说明 | 微软雅黑正文、代码高亮、浅色引用与表格 |

## 使用

需要 Windows、Typora 和 [Pandoc](https://support.typora.io/Install-and-Use-Pandoc/)。安装 Pandoc 后重启 Typora。若未自动识别，在 **偏好设置 → 导出 → 通用** 中指定 Pandoc 路径。

下载并解压 [Word 模板包](https://github.com/taifuer/typora-template/releases/download/v0.3.0/typora-word-0.3.0.zip)，选择标准黑白（`standard.docx`）或技术文档（`tech.docx`）。

1. 将选中的 DOCX 放到 Windows 本地固定目录。
2. 在 Typora **偏好设置 → 导出 → Word (.docx) → 样式文件** 中选择模板。
3. 执行 **文件 → 导出 → Word (.docx)**。切换风格时更换样式文件即可。

参考文件里的介绍文字不会出现在导出文档中。

### 可选设置

压缩包只含两份模板。要复现演示中的列表间距或表格宽度，请将对应脚本另存到模板旁边，配置一次即可。以下路径请换成本机实际位置。

#### 紧凑列表

在 **偏好设置 → 导出 → Word (.docx) → 导出后** 勾选 **运行自定义命令**，填入 [compact-lists.ps1](filters/compact-lists.ps1) 的调用命令。

```text
powershell.exe -NoProfile -NonInteractive -File "C:\Users\你的用户名\Documents\Typora Word\compact-lists.ps1" "${outputPath}"
```

保留 `${outputPath}` 原样，Typora 会填入刚导出的文件路径。脚本只调整 Pandoc 生成的列表编号，每级缩进 24 磅，标记后留 7 磅，保留自动编号和换行对齐。只选 DOCX 时沿用 Pandoc 的列表间距。

#### 表格铺满正文

单独使用模板时，Word 会按内容调整表宽，窄表居中。要铺满正文，在 **偏好设置 → 导出 → Word (.docx) → 自定义参数** 中添加 [reading.lua](filters/reading.lua) 的调用参数。

```text
--lua-filter "C:\Users\你的用户名\Documents\Typora Word\reading.lua"
```

Pandoc 自带 Lua。该设置仅用于 Word 导出，保留已指定的列宽和列对齐，也让链接中的行内代码同时保留等宽字体和下划线。

### 说明

- 带题注的图片默认居中。无题注图片可在 Word 中居中，也可配置[自动居中过滤器](docs/style-decisions.md#可选无题注图片自动居中)。
- 标准版使用灰色引用边线和黑色下划线链接。技术版引用加浅灰蓝底色，链接用墨蓝和下划线标识。
- 技术版按代码块语言高亮，标准版保持黑白。代码可编辑，保留空行和缩进。
- 普通英文使用 Times New Roman，代码使用 Windows 自带的 Consolas。其他系统缺少字体时，分页可能变化。
- 两套模板都使用 A4 纸张，正文首行不缩进。需要固定版式时可分享 PDF。

图片、目录及字体设置见[排版说明](docs/style-decisions.md)。

## 演示

左侧是 Quietype 渲染的 Markdown，右侧是同一段内容在 Word 中的第一页。两份样例都启用了[紧凑列表与满宽表格](#可选设置)。

### 标准黑白

| Markdown | Word · 第 1 页 |
|:---:|:---:|
| [![标准黑白 Markdown 预览](previews/standard-markdown.png)](previews/standard-markdown.png) | [![标准黑白 Word 导出](previews/standard.png)](previews/standard.png) |

### 技术文档

| Markdown | Word · 第 1 页 |
|:---:|:---:|
| [![技术文档 Markdown 预览](previews/technical-blog-markdown.png)](previews/technical-blog-markdown.png) | [![技术文档 Word 导出](previews/technical-blog.png)](previews/technical-blog.png) |

完整样例：

- 标准黑白：[Markdown](examples/standard.md) · [Word](examples/standard.docx) · [PDF](previews/standard.pdf)
- 技术文档：[Markdown](examples/technical-blog.md) · [Word](examples/technical-blog.docx) · [PDF](previews/technical-blog.pdf)
- 元素覆盖：[Markdown](examples/style-coverage.md) · [Word](examples/style-coverage.docx) · [PDF](previews/style-coverage.pdf)

## 开发者

构建脚本位于 `scripts/`，环境和验证步骤见[构建与验证](docs/validation.md)。发布流程见[仓库发布文档](https://github.com/taifuer/typora-template/blob/main/docs/releasing.md)。
