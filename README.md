# Typora 模板

为 Typora 提供 Word 导出模板和简洁的技术文章阅读主题。

- **[Word 导出模板](word/README.md)**：标准黑白、技术文档两套样式，包含标题、代码、列表、图表和页码。
- **[Quietype 阅读主题](themes/quietype/README.md)**：纯白背景、宽正文、紧凑间距，配套代码高亮、Mermaid 和公式样式。

两部分可以分别使用。Word 模板控制导出文档的排版，Quietype 控制编辑器里的阅读效果。

## 使用

在 [最新版本](https://github.com/taifuer/typora-template/releases/latest) 中按需下载，解压后即可安装。

| 内容 | 下载 | 包含文件 |
|---|---|---|
| Word 导出模板 | [typora-word-0.3.0.zip](https://github.com/taifuer/typora-template/releases/download/v0.3.0/typora-word-0.3.0.zip) | 标准黑白、技术文档两份 DOCX |
| Quietype 阅读主题 | [quietype-0.3.0.zip](https://github.com/taifuer/typora-template/releases/download/v0.3.0/quietype-0.3.0.zip) | 墨蓝、青绿、石板灰三份独立 CSS |

### 导出 Word

先安装 [Pandoc](https://support.typora.io/Install-and-Use-Pandoc/) 并重启 Typora。若未自动识别，在导出设置中指定 Pandoc 路径。

1. 将 `standard.docx` 或 `tech.docx` 保存到本地固定目录。
2. 在 Typora **偏好设置 → 导出 → Word (.docx) → 样式文件** 中选择该文件。
3. 执行 **文件 → 导出 → Word (.docx)**。

要复现演示中的满宽表格与紧凑列表，按[说明](word/README.md#可选设置)另存脚本并配置一次。

### 安装 Quietype

1. 在 Typora **偏好设置 → 外观 → 打开主题文件夹** 中放入选中的 CSS 文件。
2. 重启 Typora，在 **主题** 菜单中选择对应配色。

默认使用墨蓝（`quietype.css`）。喜欢原来的青绿可选 `quietype-teal.css`，偏好灰调可选 `quietype-slate.css`。

## 演示

### Word 导出模板

左侧用 Quietype 渲染 Markdown，右侧是同一段内容在 Word 中的第一页。两份样例均启用了[满宽表格和紧凑列表](word/README.md#可选设置)。

**标准黑白**

| Markdown | Word · 第 1 页 |
|:---:|:---:|
| [![标准黑白 Markdown 预览](word/previews/standard-markdown.png)](word/previews/standard-markdown.png) | [![标准黑白 Word 导出](word/previews/standard.png)](word/previews/standard.png) |

**技术文档**

| Markdown | Word · 第 1 页 |
|:---:|:---:|
| [![技术文档 Markdown 预览](word/previews/technical-blog-markdown.png)](word/previews/technical-blog-markdown.png) | [![技术文档 Word 导出](word/previews/technical-blog.png)](word/previews/technical-blog.png) |

### Quietype 阅读主题

以下预览用本机 Typora 渲染组件在浏览器中生成。更多图形和公式效果见[主题演示](themes/quietype/README.md#演示)。

| 正文与图表 | 代码与高亮 |
|:---:|:---:|
| [![Quietype 正文、引用与表格](themes/quietype/previews/quietype-reading.png)](themes/quietype/previews/quietype-reading.png) | [![Quietype 中英文代码与语法高亮](themes/quietype/previews/quietype-code.png)](themes/quietype/previews/quietype-code.png) |

## 开发者

Word 的资料和脚本位于 `word/`，主题位于 `themes/quietype/`。构建与验证见 [Word 文档](word/docs/validation.md)和 [Quietype 文档](themes/quietype/docs/development.md)；打包与发布见[发布流程](docs/releasing.md)。

上游参考文件、预览组件及字体说明见[来源与外部依赖](docs/third-party.md)。

## 许可证

本项目采用 [GPL-2.0-or-later](LICENSE)，即 GNU GPL 第 2 版或任何后续版本。上游内容保留原作者版权。
