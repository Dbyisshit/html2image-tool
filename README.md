# HTML 转高清图片工具

一个简单好用的桌面工具，将 HTML 文件转换为高清 PNG 图片。

![screenshot](screenshot.png)

## 功能特点

- **GUI 界面** - 可视化操作，无需命令行
- **高清渲染** - 支持 1x ~ 3x 缩放倍数，最高 3 倍 Retina 级别清晰度
- **自定义尺寸** - 自由设置画布宽高
- **自选输出路径** - 支持选择输出目录和文件名
- **独立 EXE** - 无需安装 Python，双击即用

## 下载使用

### 方法一：直接下载 EXE（推荐）

前往 [Releases](../../releases) 页面下载最新版 `Html2Image.exe`，双击运行即可。

### 方法二：Python 运行

```bash
# 安装依赖
pip install html2image

# 运行
python html2image_app.py
```

### 方法三：自行打包 EXE

```bash
pip install html2image pyinstaller
pyinstaller --onefile --windowed --name "Html2Image" html2image_app.py
```

打包后的文件在 `dist/Html2Image.exe`。

## 使用说明

1. **选择 HTML 文件** - 点击「选择HTML文件」按钮
2. **选择输出目录** - 默认为桌面，可自定义
3. **设置文件名** - 自动根据 HTML 文件名生成，可修改
4. **调整参数**（可选）：
   - 宽度 / 高度：画布尺寸（像素）
   - 缩放倍数：越大越清晰（推荐 2.0）
5. **点击「开始转换」**

### 缩放倍数说明

| 倍数 | 效果 | 适用场景 |
|------|------|----------|
| 1.0x | 标准 | 快速预览 |
| 2.0x | 高清 | 日常使用（推荐） |
| 3.0x | 超高清 | 打印 / 印刷 |

## 系统要求

- Windows 10 / 11
- 系统已安装 Chrome 或 Edge 浏览器

## 技术原理

利用 [html2image](https://github.com/vgalin/html2image) 库，调用系统已安装的 Chrome/Edge 浏览器的无头模式（headless），对 HTML 进行渲染截图。通过 `--force-device-scale-factor` 参数模拟 Retina 屏幕实现高清效果。

## License

MIT
