# Quietype

适合中文技术文章阅读的 Typora 主题。纯白背景、深灰文字、宽正文和紧凑间距，让段落、代码与图形保持清楚的层次。

- 六级标题逐级缩小，二级标题下方用一条细线分隔章节。
- 表格默认铺满正文。引用使用浅底色，正文、引用和表格中的链接都有下划线。
- 参考式链接定义 `[标签]: URL` 紧凑排列，短标签后的网址对齐，长网址换行时保留缩进。
- 行内代码采用深灰文字与浅灰底，代码块保留语法高亮和等宽排版。
- 支持提示框、Mermaid、公式及常用 Markdown 标记。

## 使用

下载并解压 [Quietype 主题包](https://github.com/taifuer/typora-template/releases/download/v0.3.1/quietype-0.3.1.zip)，按需选择配色。三种配色使用相同的纯白背景、字号和布局。

| 主题 | 配色 | 文件 |
|---|---|---|
| Quietype | 墨蓝，默认 | `quietype.css` |
| Quietype Teal | 青绿 | `quietype-teal.css` |
| Quietype Slate | 石板灰 | `quietype-slate.css` |

1. 在 Typora **偏好设置 → 外观 → 打开主题文件夹** 中放入想用的 CSS。每个文件都能独立使用，也可以同时安装。
2. 重启 Typora，在 **主题** 菜单中选择对应配色。

### 说明

- 正文默认 17px，行距 1.65，阅读区最大宽度 1180px，窄窗口自动收缩。字号可在 Typora 外观设置中调整。
- Windows 中文正文使用微软雅黑，英文代码使用 Consolas，中文注释回退到无衬线字体。
- 独立图片居中，表格保留 Markdown 列对齐，超宽表格可在表内横向滚动。Mermaid 自定义节点配色仍可生效。
- 图题放在图下，表题放在表上。使用 HTML `figcaption` 和 `caption` 可显示居中的灰色小字，见[写法示例](examples/quietype-captions.md)。
- 导出 Word 时，排版由 [DOCX 模板](../../word/README.md)控制。切换主题不会改变 Word 样式。

## 演示

[试读文章](examples/quietype.md) · [元素样例](examples/quietype-elements.md)（下载试读时保留旁边的 `assets/` 文件夹）

以下预览使用本机 Typora 1.12.4 的渲染组件和 Windows 字体在浏览器中生成。点击图片查看大图。

| 正文与图表 | 代码与高亮 |
|:---:|:---:|
| [![Quietype 正文、引用与表格](previews/quietype-reading.png)](previews/quietype-reading.png) | [![Quietype 中英文代码与语法高亮](previews/quietype-code.png)](previews/quietype-code.png) |

<details>
<summary>查看 Mermaid、公式、引用、提示框和各级标题</summary>

| Mermaid 与公式 | 提示框与常用标记 |
|:---:|:---:|
| [![Mermaid 与公式](previews/quietype-diagrams.png)](previews/quietype-diagrams.png) | [![提示框与标记](previews/quietype-markers.png)](previews/quietype-markers.png) |

</details>

## 开发者

默认样式位于 [quietype.css](quietype.css)，其他配色由脚本[生成](docs/development.md#生成配色)。渲染环境、验证范围和预览生成方法见[开发与验证](docs/development.md)。
