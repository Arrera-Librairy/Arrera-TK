from .placement_Tool_Kit_internet import placement_Tool_Kit_internet
from .aLabel import aLabel
from .aFrame import aFrame
from .aImage import aImage

class aLabelImage(aFrame,placement_Tool_Kit_internet):
    def __init__(self, master, text: str = "Arrera Label",
                 path_img_light:str="", path_img_dark:str="",
                 police_size: int = 0, widht_img:int=15,
                 height_img:int=15, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        if path_img_light != "":
            img = aImage(path_light=path_img_light, path_dark=path_img_dark,
                         width=widht_img, height=height_img)
            self.__l_img = aLabel(self,text="",image=img,
                                  width=widht_img, height=height_img)
        else :
            self.__l_img = aLabel(self,text="ERREUR")

        self.__l_text = aLabel(self,text=text,justify="left",
                               police_size=police_size)

        self.__l_img.pack(side="left",padx=5,pady=5,ipadx=5,ipady=5)
        self.__l_text.pack(side="left",padx=5,pady=5,ipadx=5,ipady=5)

    def change_text(self,new_text:str):
        self.__l_text.configure(text=new_text)

    def change_img(self,path_img_light:str="", path_img_dark:str="",
                   widht_img:int=15,height_img:int=15):

        self.__l_img.destroy()
        if path_img_light != "":
            img = aImage(path_light=path_img_light, path_dark=path_img_dark,
                         width=widht_img, height=height_img)
            self.__l_img = aLabel(self,text="",image=img,
                                  width=widht_img, height=height_img)
        else :
            self.__l_img = aLabel(self,text="ERREUR")
        
        self.__l_img.pack(side="left", before=self.__l_text)