import tkinter as tk
from tkinter import ttk
import random

WEATHER={
 "Sun":("☀","Sunny and bright",["Sun hat","Sunglasses","Water bottle","Sunscreen"]),
 "Wind":("🌬","Windy conditions",["Windbreaker","Secure tent pegs","Warm layer","Goggles"]),
 "Rain":("🌧","Rain expected",["Rain jacket","Dry bag","Waterproof boots","Pack cover"])
}

class WeatherChecklist:
    def __init__(self,root):
        self.root=root;root.title("Expedition Checklist Weather Cards");root.geometry("780x650");root.minsize(650,550)
        ttk.Label(root,text="Expedition Checklist Weather Cards",font=("Segoe UI",18,"bold")).pack(pady=(12,2))
        ttk.Label(root,text="Reveal a fictional forecast card and prepare the matching gear checklist.").pack()
        bar=ttk.Frame(root,padding=12);bar.pack()
        ttk.Button(bar,text="Reveal weather card",command=self.reveal).pack(side="left",padx=5)
        ttk.Button(bar,text="New trip / reset",command=self.reset).pack(side="left",padx=5)
        self.card=tk.LabelFrame(root,text="Weather card",padx=20,pady=14);self.card.pack(fill="x",padx=18,pady=8)
        self.icon=ttk.Label(self.card,text="?",font=("Segoe UI",34));self.icon.pack(side="left",padx=14)
        self.description=ttk.Label(self.card,text="Reveal a card to begin.",font=("Segoe UI",12,"bold"));self.description.pack(side="left")
        self.checkframe=ttk.LabelFrame(root,text="Packing checklist",padding=14);self.checkframe.pack(fill="both",expand=True,padx=18,pady=8)
        self.vars={};self.checks=[]
        self.progress=ttk.Progressbar(root,length=350,maximum=4);self.progress.pack(pady=8)
        self.status=ttk.Label(root,text="Checklist completion: 0 / 4",font=("Segoe UI",10,"bold"));self.status.pack(pady=(0,12))
        self.current=None

    def reveal(self):
        key=random.choice(list(WEATHER))
        if self.current==key:key=random.choice([k for k in WEATHER if k!=key])
        self.current=key;icon,desc,items=WEATHER[key]
        self.icon.config(text=icon);self.description.config(text=f"{key}: {desc}")
        for child in self.checkframe.winfo_children():child.destroy()
        self.vars={};self.checks=[]
        for item in items:
            var=tk.BooleanVar(value=False);self.vars[item]=var
            cb=ttk.Checkbutton(self.checkframe,text=item,variable=var,command=self.update_progress)
            cb.pack(anchor="w",pady=5);self.checks.append(cb)
        self.update_progress()

    def update_progress(self):
        total=len(self.vars);done=sum(v.get() for v in self.vars.values())
        self.progress.configure(maximum=max(total,1),value=done)
        self.status.config(text=f"Checklist completion: {done} / {total}")

    def reset(self):
        self.current=None;self.icon.config(text="?");self.description.config(text="Reveal a card to begin.")
        for child in self.checkframe.winfo_children():child.destroy()
        self.vars={};self.progress.configure(maximum=4,value=0);self.status.config(text="Checklist completion: 0 / 4")

if __name__=="__main__":
    root=tk.Tk();WeatherChecklist(root);root.mainloop()
