"""Local thumbnail layouts from user images. No network operations."""
import os
import time
from pathlib import Path
import tkinter as tk
from tkinter import ttk,filedialog,messagebox

def compose(files,headline,layout,accent,panel=False):
    from PIL import Image,ImageOps,ImageDraw,ImageFont
    if not 1<=len(files)<=4:
        raise ValueError('Select one to four images.')
    w,h=(1080,474) if panel else (1280,720)
    canvas=Image.new('RGB',(w,h),'#13141a')
    count=len(files)
    for i,path in enumerate(files):
        x,y,x2,y2=i*w//count,0,(i+1)*w//count,h
        if layout=='Spotlight' and count>1:
            edge=round(.62*w)
            if i==0:
                x2=edge
            else:
                x,x2=edge,w
                y,y2=(i-1)*h//(count-1),i*h//(count-1)
        elif layout=='Grid' and count>2:
            x,x2=(i%2)*w//2,(i%2+1)*w//2
            if count==3 and i==0:
                x,x2=0,w
            elif count==3:
                x,x2=(i-1)*w//2,i*w//2
            y,y2=(0,h//2) if i<count-2 else (h//2,h)
        with Image.open(path) as im:
            img=ImageOps.exif_transpose(im).convert('RGBA')
            pad=3 if count>1 else 0
            img=ImageOps.fit(img,(x2-x-2*pad,y2-y-2*pad),method=Image.Resampling.LANCZOS,centering=(.5,.4))
            canvas.paste(img,(x+pad,y+pad),img)
    text=' '.join(headline.split()).upper()
    if text:
        if len(text)>84: raise ValueError('Use a headline of 84 characters or less.')
        fonts=Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts'
        path=next((str(fonts/f) for f in ('impact.ttf','arialbd.ttf','segoeuib.ttf') if (fonts/f).exists()),'DejaVuSans-Bold.ttf')
        draw=ImageDraw.Draw(canvas,'RGBA')
        words=text.split()
        for size in range(int(h*.21),15,-2):
            font=ImageFont.truetype(path,size)
            lines=['']
            for word in words:
                full=(lines[-1]+' '+word).strip()
                if font.getlength(full)>w*.91 and lines[-1]: lines.append(word)
                else: lines[-1]=full
            if len(lines)<=2 and max(map(font.getlength,lines))<w*.92 and len(lines)*size<h*.39: break
        else: raise ValueError('Please shorten the headline.')
        for y in range(h//3,h):
            draw.line((0,y,w,y),fill=(0,0,0,int(226*((y-h/3)/(2*h/3))**1.4)))
        for i,line in enumerate(lines):
            y=h-int(.065*h)-(len(lines)-1-i)*size
            draw.text((w//2,y),line,font=font,anchor='mb',stroke_width=max(2,size//20),
                      stroke_fill='black',fill=accent if i==len(lines)-1 else 'white')
        draw.rectangle((0,h-8,w,h),fill=accent)
    return canvas


def build(app,parent,c):
    c._ensure_pkgs_on_path()
    from PIL import ImageTk
    files=[]
    title=tk.StringVar()
    layout=tk.StringVar(value='Spotlight')
    color=tk.StringVar(value='Gold')
    colors={'Gold':'#ffda31','White':'#ffffff','Lime':'#bfff20','Orange':'#ff7422'}
    status=tk.StringVar(value='Choose 1–4 images. The first image leads the Spotlight layout.')
    frame=tk.Frame(parent,bg=c.BG)
    frame.pack(fill='both',expand=True,padx=16,pady=12)
    controls=tk.Frame(frame,bg=c.BG2,width=c._ui_px(268))
    controls.pack(side='left',fill='y',padx=(0,16))
    controls.pack_propagate(False)
    stage=tk.Frame(frame,bg=c.BG)
    stage.pack(side='left',fill='both',expand=True)
    def row():
        r=tk.Frame(controls,bg=c.BG2)
        r.pack(fill='x',padx=14,pady=5)
        return r
    def heading(text):
        tk.Label(controls,text=text,bg=c.BG2,fg=c.FG2,font=('Segoe UI',9,'bold')).pack(anchor='w',padx=14,pady=(12,0))
    def btn(r,text,cmd,primary=False):
        tk.Button(r,text=text,command=cmd,bg=c.ACCENT if primary else c.BG4,
                  fg='black' if primary else c.FG,relief='flat',cursor='hand2',bd=0,
                  font=('Segoe UI',9,'bold'),padx=8,pady=7).pack(side='left',fill='x',expand=True,padx=2)
    panel_mode=tk.BooleanVar()
    pending=[None]
    def schedule(*_):
        if pending[0]: app.after_cancel(pending[0])
        pending[0]=app.after(260,preview)
    def make(panel=False):
        return compose(files,title.get(),layout.get(),colors[color.get()],panel)
    def preview(*_):
        pending[0]=None
        if not files: return
        try:
            image=make(panel_mode.get())
            image.thumbnail((max(240,view.winfo_width()-16),max(150,view.winfo_height()-16)))
            view.photo=ImageTk.PhotoImage(image)
            view.configure(image=view.photo,text='')
            status.set('  •  '.join(Path(f).name for f in files))
        except Exception as e: status.set(str(e))
    def choose():
        selected=filedialog.askopenfilenames(title='Choose images',filetypes=[('Images','*.png *.jpg *.jpeg *.webp *.bmp')])
        if not selected: return
        if len(selected)>4: return messagebox.showwarning('Thumbnail','Choose up to four images.')
        files[:]=selected
        preview()
    def rotate():
        files[:]=files[1:]+files[:1]
        preview()
    def save(panel):
        try:
            if panel and not app.story_editor.kick.get():
                raise ValueError('Enable Clipping mode in Story Edit to use a lower panel.')
            image=make(panel)
            if panel:
                folder=c.USER_DIR/'Story panels'
                folder.mkdir(parents=True,exist_ok=True)
                path=folder/f'panel-{time.time_ns()}.png'
            else:
                path=filedialog.asksaveasfilename(defaultextension='.png',filetypes=[('PNG','*.png'),('JPEG','*.jpg')])
                if not path: return
            image.save(path,quality=95)
            status.set('Saved '+str(path))
            if panel:
                app.story_editor.panel.set(str(path))
                app._switch_nb('story')
                app.story_editor.status.set('Custom lower panel selected. Create an edit or export changes.')
        except Exception as e: messagebox.showerror('Thumbnail',str(e))
    heading('SOURCE IMAGES')
    r=row()
    btn(r,'Choose images',choose,True)
    btn(r,'Rotate',rotate)
    heading('LAYOUT')
    ttk.Combobox(row(),textvariable=layout,values=['Spotlight','Columns','Grid'],state='readonly').pack(fill='x',ipady=3)
    heading('HEADLINE')
    entry=tk.Entry(row(),textvariable=title,bg=c.BG4,fg=c.FG,insertbackground=c.FG,font=('Segoe UI',11),relief='flat')
    entry.pack(fill='x',ipady=5)
    heading('TEXT COLOR')
    ttk.Combobox(row(),textvariable=color,values=list(colors),state='readonly').pack(fill='x',ipady=3)
    heading('EXPORT')
    btn(row(),'Save thumbnail   •   1280 × 720',lambda:save(False))
    btn(row(),'Use in Story Edit   →',lambda:save(True),True)
    top=tk.Frame(stage,bg=c.BG)
    top.pack(fill='x',pady=(0,12))
    tk.Label(top,text='PREVIEW',font=('Segoe UI',9,'bold'),bg=c.BG,fg=c.ACCENT).pack(side='left')
    for name,value in [('Story panel',True),('Thumbnail',False)]:
        tk.Radiobutton(top,text=name,variable=panel_mode,value=value,bg=c.BG,fg=c.FG,selectcolor=c.BG3,
                       activebackground=c.BG,activeforeground=c.FG).pack(side='right')
    tk.Label(stage,textvariable=status,anchor='w',bg=c.BG,fg=c.FG2).pack(side='bottom',fill='x',pady=8)
    view=tk.Label(stage,bg=c.BG2,fg=c.FG2,font=('Segoe UI',12),width=1,height=1,
                  text='Choose images to start your thumbnail',cursor='hand2')
    view.pack(fill='both',expand=True)
    view.bind('<Button-1>',lambda e:choose())
    view.bind('<Configure>',schedule)
    for var in (title,color,layout,panel_mode): var.trace_add('write',schedule)
