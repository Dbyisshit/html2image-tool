"""
HTML 转高清图片工具
带 GUI 界面的桌面应用
"""
import os
import sys
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path

# 检查依赖
try:
    from html2image import Html2Image
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "html2image"])
    from html2image import Html2Image


class Html2ImageApp:
    def __init__(self, root):
        self.root = root
        self.root.title("HTML 转高清图片工具")
        self.root.geometry("600x580")
        self.root.resizable(False, False)
        
        # 设置窗口图标和样式
        self.root.configure(bg="#1a1a2e")
        
        # 变量
        self.html_path = tk.StringVar()
        self.output_dir = tk.StringVar(value=str(Path.home() / "Desktop"))
        self.output_name = tk.StringVar(value="output.png")
        self.width = tk.IntVar(value=1800)
        self.height = tk.IntVar(value=1400)
        self.scale = tk.DoubleVar(value=2.0)
        self.status = tk.StringVar(value="就绪")
        
        self.create_ui()
        
    def create_ui(self):
        # 主容器
        main_frame = tk.Frame(self.root, bg="#1a1a2e", padx=30, pady=20)
        main_frame.pack(fill="both", expand=True)
        
        # 标题
        title = tk.Label(
            main_frame, 
            text="🖼️ HTML 转高清图片",
            font=("Microsoft YaHei UI", 20, "bold"),
            fg="#eee",
            bg="#1a1a2e"
        )
        title.pack(pady=(0, 15))
        
        # 样式配置
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Custom.TButton", 
                       font=("Microsoft YaHei UI", 10),
                       padding=8)
        style.configure("Custom.TEntry",
                       font=("Microsoft YaHei UI", 10),
                       padding=5)
        style.configure("Custom.TLabel",
                       font=("Microsoft YaHei UI", 10),
                       background="#1a1a2e",
                       foreground="#ccc")
        
        # === 输入文件区域 ===
        self.create_section(main_frame, "📄 选择 HTML 文件", self.html_path, self.browse_html, "HTML 文件")
        
        # === 输出目录区域 ===
        self.create_section(main_frame, "📁 输出目录", self.output_dir, self.browse_output, "文件夹")
        
        # === 输出文件名 ===
        name_frame = tk.Frame(main_frame, bg="#1a1a2e")
        name_frame.pack(fill="x", pady=8)
        
        tk.Label(name_frame, text="📝 输出文件名", font=("Microsoft YaHei UI", 10), 
                fg="#ccc", bg="#1a1a2e").pack(anchor="w")
        
        name_entry = tk.Entry(name_frame, textvariable=self.output_name, 
                             font=("Microsoft YaHei UI", 10), bg="#16213e", fg="#eee",
                             insertbackground="#eee", relief="flat", bd=0)
        name_entry.pack(fill="x", pady=(5, 0), ipady=8)
        
        # === 参数设置区域 ===
        params_frame = tk.Frame(main_frame, bg="#1a1a2e")
        params_frame.pack(fill="x", pady=10)
        
        tk.Label(params_frame, text="⚙️ 图片参数", font=("Microsoft YaHei UI", 10, "bold"), 
                fg="#ccc", bg="#1a1a2e").pack(anchor="w")
        
        params_inner = tk.Frame(params_frame, bg="#16213e", padx=15, pady=12)
        params_inner.pack(fill="x", pady=(8, 0))
        
        # 宽度
        w_frame = tk.Frame(params_inner, bg="#16213e")
        w_frame.pack(side="left", padx=(0, 20))
        tk.Label(w_frame, text="宽度", font=("Microsoft YaHei UI", 9), 
                fg="#888", bg="#16213e").pack(anchor="w")
        w_entry = tk.Entry(w_frame, textvariable=self.width, width=8,
                          font=("Microsoft YaHei UI", 10), bg="#0f3460", fg="#eee",
                          insertbackground="#eee", relief="flat")
        w_entry.pack(ipady=4)
        
        # 高度
        h_frame = tk.Frame(params_inner, bg="#16213e")
        h_frame.pack(side="left", padx=(0, 20))
        tk.Label(h_frame, text="高度", font=("Microsoft YaHei UI", 9), 
                fg="#888", bg="#16213e").pack(anchor="w")
        h_entry = tk.Entry(h_frame, textvariable=self.height, width=8,
                          font=("Microsoft YaHei UI", 10), bg="#0f3460", fg="#eee",
                          insertbackground="#eee", relief="flat")
        h_entry.pack(ipady=4)
        
        # 缩放倍数
        s_frame = tk.Frame(params_inner, bg="#16213e")
        s_frame.pack(side="left")
        tk.Label(s_frame, text="缩放倍数 (高清)", font=("Microsoft YaHei UI", 9), 
                fg="#888", bg="#16213e").pack(anchor="w")
        scale_combo = ttk.Combobox(s_frame, textvariable=self.scale, width=10,
                                   values=["1.0", "1.5", "2.0", "2.5", "3.0"], state="readonly")
        scale_combo.pack(ipady=2)
        
        # === 转换按钮 ===
        btn_frame = tk.Frame(main_frame, bg="#1a1a2e")
        btn_frame.pack(fill="x", pady=20)
        
        self.convert_btn = tk.Button(
            btn_frame,
            text="🚀 开始转换",
            font=("Microsoft YaHei UI", 12, "bold"),
            bg="#e94560",
            fg="white",
            activebackground="#ff6b6b",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=self.start_convert
        )
        self.convert_btn.pack(fill="x", ipady=12)
        
        # === 状态栏 ===
        status_frame = tk.Frame(main_frame, bg="#0f3460", padx=10, pady=8)
        status_frame.pack(fill="x", side="bottom")
        
        self.status_label = tk.Label(
            status_frame,
            textvariable=self.status,
            font=("Microsoft YaHei UI", 9),
            fg="#4ecca3",
            bg="#0f3460"
        )
        self.status_label.pack(anchor="w")
        
    def create_section(self, parent, label_text, var, browse_cmd, btn_text):
        """创建文件选择区域"""
        frame = tk.Frame(parent, bg="#1a1a2e")
        frame.pack(fill="x", pady=8)
        
        tk.Label(frame, text=label_text, font=("Microsoft YaHei UI", 10), 
                fg="#ccc", bg="#1a1a2e").pack(anchor="w")
        
        entry_frame = tk.Frame(frame, bg="#16213e")
        entry_frame.pack(fill="x", pady=(5, 0))
        
        entry = tk.Entry(entry_frame, textvariable=var, 
                        font=("Microsoft YaHei UI", 10), bg="#16213e", fg="#eee",
                        insertbackground="#eee", relief="flat", bd=0)
        entry.pack(side="left", fill="x", expand=True, ipady=8, padx=(8, 0))
        
        btn = tk.Button(entry_frame, text=f"选择{btn_text}", 
                       font=("Microsoft YaHei UI", 9),
                       bg="#0f3460", fg="#eee", relief="flat",
                       activebackground="#1a1a2e", cursor="hand2",
                       command=browse_cmd)
        btn.pack(side="right", padx=5, pady=5)
        
    def browse_html(self):
        """选择 HTML 文件"""
        path = filedialog.askopenfilename(
            title="选择 HTML 文件",
            filetypes=[("HTML 文件", "*.html *.htm"), ("所有文件", "*.*")]
        )
        if path:
            self.html_path.set(path)
            # 自动设置输出文件名
            name = Path(path).stem + ".png"
            self.output_name.set(name)
            
    def browse_output(self):
        """选择输出目录"""
        path = filedialog.askdirectory(title="选择输出目录")
        if path:
            self.output_dir.set(path)
            
    def start_convert(self):
        """开始转换（在新线程中执行）"""
        if not self.html_path.get():
            messagebox.showerror("错误", "请先选择 HTML 文件！")
            return
            
        if not os.path.exists(self.html_path.get()):
            messagebox.showerror("错误", "HTML 文件不存在！")
            return
            
        # 禁用按钮，防止重复点击
        self.convert_btn.config(state="disabled", text="⏳ 转换中...")
        self.status.set("正在转换，请稍候...")
        
        # 在新线程中执行转换
        thread = threading.Thread(target=self.do_convert)
        thread.daemon = True
        thread.start()
        
    def do_convert(self):
        """执行转换"""
        try:
            # 读取 HTML
            with open(self.html_path.get(), 'r', encoding='utf-8') as f:
                html_content = f.read()
            
            # 创建截图器
            hti = Html2Image(
                output_path=self.output_dir.get(),
                size=(self.width.get(), self.height.get()),
                custom_flags=[
                    f'--force-device-scale-factor={self.scale.get()}',
                    '--hide-scrollbars',
                    '--default-background-color=ffffff'
                ]
            )
            
            # 执行截图
            output_name = self.output_name.get()
            if not output_name.endswith('.png'):
                output_name += '.png'
                
            hti.screenshot(html_str=html_content, save_as=output_name)
            
            output_path = os.path.join(self.output_dir.get(), output_name)
            
            # 检查文件
            if os.path.exists(output_path):
                size_kb = os.path.getsize(output_path) / 1024
                self.root.after(0, lambda: self.on_success(output_path, size_kb))
            else:
                self.root.after(0, lambda: self.on_error("生成文件失败"))
                
        except Exception as e:
            self.root.after(0, lambda: self.on_error(str(e)))
            
    def on_success(self, path, size_kb):
        """转换成功"""
        self.convert_btn.config(state="normal", text="🚀 开始转换")
        self.status.set(f"✅ 转换成功！大小: {size_kb:.1f} KB")
        
        result = messagebox.askyesno(
            "转换成功", 
            f"图片已保存到:\n{path}\n\n是否打开所在文件夹？"
        )
        if result:
            os.startfile(os.path.dirname(path))
            
    def on_error(self, msg):
        """转换失败"""
        self.convert_btn.config(state="normal", text="🚀 开始转换")
        self.status.set(f"❌ 转换失败: {msg}")
        messagebox.showerror("转换失败", msg)


def main():
    root = tk.Tk()
    app = Html2ImageApp(root)
    
    # 居中显示窗口
    root.update_idletasks()
    x = (root.winfo_screenwidth() - root.winfo_width()) // 2
    y = (root.winfo_screenheight() - root.winfo_height()) // 2
    root.geometry(f"+{x}+{y}")
    
    root.mainloop()


if __name__ == "__main__":
    main()
