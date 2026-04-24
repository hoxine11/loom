import tkinter as tk
import copy

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Infographie Editor")

        # canvas
        self.canvas = tk.Canvas(root, width=800, height=600, bg="white")
        self.canvas.pack(side=tk.RIGHT)

        # panel
        panel = tk.Frame(root)
        panel.pack(side=tk.LEFT, fill=tk.Y)

        tk.Label(panel, text="PRIMITIVES").pack()

        tk.Button(panel, text="Carré", command=self.add_square).pack(fill=tk.X)
        tk.Button(panel, text="Rectangle", command=self.add_rectangle).pack(fill=tk.X)
        tk.Button(panel, text="Triangle", command=self.add_triangle).pack(fill=tk.X)
        tk.Button(panel, text="Cercle", command=self.add_circle).pack(fill=tk.X)

        tk.Label(panel, text="COMPOSITION").pack()
        tk.Button(panel, text="Créer Maison", command=self.create_house).pack(fill=tk.X)

        tk.Button(panel, text="Sauver Objet", command=self.save_object).pack(fill=tk.X)

        tk.Label(panel, text="LIBRARY").pack()

        self.listbox = tk.Listbox(panel)
        self.listbox.pack(fill=tk.BOTH)
        self.listbox.bind("<<ListboxSelect>>", self.load_object)

        tk.Button(panel, text="Move Right", command=lambda: self.move(20,0)).pack(fill=tk.X)
        tk.Button(panel, text="Move Left", command=lambda: self.move(-20,0)).pack(fill=tk.X)
        tk.Button(panel, text="Move Up", command=lambda: self.move(0,-20)).pack(fill=tk.X)
        tk.Button(panel, text="Move Down", command=lambda: self.move(0,20)).pack(fill=tk.X)

        # data
        self.current_object = []
        self.library = {}
        self.scene = []
        self.selected = None

    # ================= DRAW =================
    def draw(self):
        self.canvas.delete("all")
        for obj in self.scene:
            for shape in obj:
                if shape["type"] == "rect":
                    self.canvas.create_rectangle(*shape["coords"], fill=shape["color"])
                elif shape["type"] == "triangle":
                    self.canvas.create_polygon(shape["coords"], fill=shape["color"])
                elif shape["type"] == "circle":
                    self.canvas.create_oval(*shape["coords"], fill=shape["color"])

    # ================= PRIMITIVES =================
    def add_square(self):
        shape = {"type":"rect","coords":[50,50,150,150],"color":"blue"}
        self.current_object.append(shape)
        self.scene.append([shape])
        self.selected = self.scene[-1]
        self.draw()

    def add_rectangle(self):
        shape = {"type":"rect","coords":[60,60,200,120],"color":"green"}
        self.current_object.append(shape)
        self.scene.append([shape])
        self.selected = self.scene[-1]
        self.draw()

    def add_triangle(self):
        shape = {"type":"triangle","coords":[300,100,350,50,400,100],"color":"red"}
        self.current_object.append(shape)
        self.scene.append([shape])
        self.selected = self.scene[-1]
        self.draw()

    def add_circle(self):
        shape = {"type":"circle","coords":[450,50,550,150],"color":"orange"}
        self.current_object.append(shape)
        self.scene.append([shape])
        self.selected = self.scene[-1]
        self.draw()

    # ================= COMPOSITION =================
    def create_house(self):
        house = [
            {"type":"rect","coords":[100,300,200,400],"color":"yellow"},
            {"type":"triangle","coords":[100,300,150,250,200,300],"color":"red"},
            {"type":"rect","coords":[130,350,170,400],"color":"brown"}
        ]
        self.current_object = house
        self.scene.append(copy.deepcopy(house))
        self.selected = self.scene[-1]
        self.draw()

    # ================= LIBRARY =================
    def save_object(self):
        name = "obj" + str(len(self.library)+1)
        self.library[name] = copy.deepcopy(self.current_object)
        self.listbox.insert(tk.END, name)

    def load_object(self, event):
        sel = self.listbox.curselection()
        if not sel: return
        name = self.listbox.get(sel[0])
        obj = copy.deepcopy(self.library[name])
        self.scene.append(obj)
        self.selected = obj
        self.draw()

    # ================= MOVE =================
    def move(self, dx, dy):
        if not self.selected: return
        for shape in self.selected:
            if shape["type"] in ["rect","circle"]:
                shape["coords"][0] += dx
                shape["coords"][1] += dy
                shape["coords"][2] += dx
                shape["coords"][3] += dy
            else:
                for i in range(len(shape["coords"])):
                    if i % 2 == 0:
                        shape["coords"][i] += dx
                    else:
                        shape["coords"][i] += dy
        self.draw()


root = tk.Tk()
app = App(root)
root.mainloop()