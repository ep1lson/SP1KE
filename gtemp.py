import tkinter as tk
import enum
import time
import asyncio
import discord
from discord.ext import commands

# Constants
BUTTON_WIDTH = 11
BUTTON_HEIGHT = 2

TERMINAL_WIDTH = 60
TERMINAL_HEIGHT = 20

PROMPT_PLACEHOLDER = "Awaiting command..."
MESSAGE_PLACEHOLDER = "Enter your message here"
DEST_GUILD_PLACEHOLDER = "Guild ID..."

TIMESTAMP_COLOR = "#414141"
SYSTEM_LOG_COLOR = "#19D1FF"
USER_LOG_COLOR   = "#FFFFFF"
ERROR_LOG_COLOR  = "#C20000"
CONSUM_LOG_COLOR  = "#15CE08"

class logType(enum.Enum):
    SYSTEM = 0 # System-initiated
    USER = 1 # User-initiated
    ERROR = 2 # Erroneous
    CONSUM = 3 # Consummated

class dialogType(enum.Enum):
    DEFAULT = 0
    ERROR = 1

def textFocusEventFxs(entryObject: tk.Text, placeholderText: str, activeColor: str, idleColor: str, default=True) -> tuple:
    if default:
        entryObject.config(fg=idleColor)
        entryObject.insert("1.0", placeholderText)
    
    def focusIn(event):
        if entryObject.get("1.0", "end-1c") == placeholderText:
            entryObject.config(fg=activeColor)
            entryObject.delete("1.0", tk.END)
    
    def focusOut(event):
        if entryObject.get("1.0", "end-1c") == "":
            entryObject.config(fg=idleColor)
            entryObject.insert("1.0", placeholderText)
    
    entryObject.bind("<FocusIn>", focusIn)
    entryObject.bind("<FocusOut>", focusOut)
    return focusIn, focusOut

def entryFocusEventFxs(entryObject: tk.Entry, placeholderText: str, activeColor: str, idleColor: str, default=True) -> tuple:
    if default:
        entryObject.config(fg=idleColor)
        entryObject.insert(0, placeholderText)

    def focusIn(event):
        if entryObject.get() == placeholderText:
            entryObject.config(fg=activeColor)
            entryObject.delete(0, tk.END)
    
    def focusOut(event):
        if entryObject.get() == "":
            entryObject.config(fg=idleColor)
            entryObject.insert(0, placeholderText)
    
    entryObject.bind("<FocusIn>", focusIn)
    entryObject.bind("<FocusOut>", focusOut)
    return focusIn, focusOut

class Graphical:

    def __init__(self, title: str, bot: commands.bot):
        self.root = tk.Tk()
        self.root.title(title)
        self.bot = bot

        self.cogsMountedLabel = tk.Label(self.root, text="Cogs Mounted", font=("Arial", 16, "normal"), justify="center")
        self.cogsMounted = tk.Listbox(self.root, height=15, width=14)

        self.loadButton = tk.Button(self.root, text="Load", command=self.loadSelectedCog, width=BUTTON_WIDTH, height=BUTTON_HEIGHT)
        self.reloadButton = tk.Button(self.root, text="Reload", command=self.reloadSelectedCog, width=BUTTON_WIDTH, height=BUTTON_HEIGHT)
        self.removeButton = tk.Button(self.root, text="Remove", command=self.removeSelectedCog, width=BUTTON_WIDTH, height=BUTTON_HEIGHT)

        self.logField = tk.Text(self.root, bg="black", fg="white", width=TERMINAL_WIDTH, height=TERMINAL_HEIGHT)
        self.logField.config(state=tk.DISABLED)
        # Color-coded tags for different types of logmsgs
        self.logField.tag_config("sys", foreground=SYSTEM_LOG_COLOR)
        self.logField.tag_config("usr", foreground=USER_LOG_COLOR)
        self.logField.tag_config("err", foreground=ERROR_LOG_COLOR)
        self.logField.tag_config("consum", foreground=CONSUM_LOG_COLOR)
        self.logField.tag_config("time", foreground=TIMESTAMP_COLOR)

        self.promptEntry = tk.Entry(self.root, bg="grey", fg="#444444", width=46)
        self.promptEntry.bind("<Return>", self.submitCommand)
        self.promptGainFocus, promptLostFocus = entryFocusEventFxs(self.promptEntry, PROMPT_PLACEHOLDER, "cyan", "#444444")

        self.messageLabel = tk.Label(self.root, text="GOLEM Terminal", font=("Arial", 25, "bold"), justify="center")
        self.messageField = tk.Text(self.root, bg="white", width=TERMINAL_WIDTH, height=3, insertbackground="black")
        self.destinationGuildEntry = tk.Entry(self.root, width=40)
        self.messageSubmitButton = tk.Button(self.root, text="Send", height=1, command=self.msgTo)

        messageGainFocus, messageLostFocus = textFocusEventFxs(self.messageField, MESSAGE_PLACEHOLDER, "black", "grey")
        destGuidGainFocus, destGuidLostFocus = entryFocusEventFxs(self.destinationGuildEntry, DEST_GUILD_PLACEHOLDER, "white", "grey")

        self.promptEntry = tk.Entry(self.root, bg="grey", fg="#444444", width=46)
        self.promptEntry.bind("<Return>", self.submitCommand)
        self.promptGainFocus, promptLostFocus = entryFocusEventFxs(self.promptEntry, PROMPT_PLACEHOLDER, "cyan", "#444444")

        self.messageLabel = tk.Label(self.root, text="GOLEM Terminal", font=("Arial", 25, "bold"), justify="center")
        self.messageField = tk.Text(self.root, bg="white", width=TERMINAL_WIDTH, height=3, insertbackground="black")
        self.destinationGuildEntry = tk.Entry(self.root, width=40)
        self.messageSubmitButton = tk.Button(self.root, text="Send", height=1)

        messageGainFocus, messageLostFocus = textFocusEventFxs(self.messageField, MESSAGE_PLACEHOLDER, "black", "grey")
        destGuidGainFocus, destGuidLostFocus = entryFocusEventFxs(self.destinationGuildEntry, DEST_GUILD_PLACEHOLDER, "white", "grey")

    def msgTo(self):
        guild = discord.Guild(id=int(self.destinationGuildEntry.get()))
        msg = self.messageField.get("1.0", "end-1c")
        async def sendMsg(message: str):
            for channel in guild.channels:
                if isinstance(channel, discord.TextChannel) and channel.permissions_for(self.bot):
                    await channel.send(message)
        try:
            self.writeLine("Message sent successfully!", logType.CONSUM)
            sendMsg(msg)
        except:
            self.writeLine("An unknown error has occurred!", logType.ERROR)
        

    def loadSelectedCog():
        pass

    def reloadSelectedCog():
        pass

    def removeSelectedCog():
        pass

    def writeLine(self, log: str, type: logType):
        self.logField.config(state=tk.NORMAL)
        self.logField.insert(tk.END, f"[{time.strftime("%H:%M:%S", time.localtime())}] ", "time")
        match type:
            case logType.SYSTEM:
                self.logField.insert(tk.END, "SYS >>> " + log + '\n', "sys")
            case logType.USER:
                self.logField.insert(tk.END, "USR >>> " + log + '\n', "usr")
            case logType.ERROR:
                self.logField.insert(tk.END, "ERR >>> " + log + '\n', "err")
            case logType.CONSUM:
                self.logField.insert(tk.END, "FIN >>> " + log + '\n', "consum")
        self.logField.see(tk.END)
        self.logField.config(state=tk.DISABLED)

    def submitCommand(self):
        cmd = self.promptEntry.get()
        pass

    def mount(self):
        self.cogsMountedLabel.grid(row=0, column=0, columnspan=2, pady=6, padx=10)
        self.messageLabel.grid(row=0, column=2, columnspan=2)
        self.cogsMounted.grid(row=1, column=0, columnspan=2, padx=10)
        self.loadButton.grid(row=2, column=0)
        self.reloadButton.grid(row=3, column=0)
        self.removeButton.grid(row=4, column=0)
        self.logField.grid(row=1, column=2, columnspan=2)
        self.promptEntry.grid(row=2, column=2, columnspan=2)
        self.messageField.grid(row=3, column=1, columnspan=3)
        self.destinationGuildEntry.grid(row=4, column=2)
        self.messageSubmitButton.grid(row=4, column=3)

    def startloop(self):
        self.root.mainloop()

if __name__ == "__main__":
    tempFrame = Graphical("Init...")
    tempFrame.mount()
    tempFrame.writeLine("GUI Component can not be individually executed...", logType.ERROR)
    tempFrame.writeLine("Exiting...", logType.SYSTEM)
    tempFrame.startloop()
    

class Dialog:
    def __init__(self, type: dialogType, master: tk.Tk = None):
        self.root = tk.Toplevel(master)

        match type:
            case dialogType.DEFAULT:
                tk.Label(self.root, text="Default applied!", font=("Arial", 20, "normal")).anchor(tk.CENTER)
                tk.Button(self.root, text="Done", command=lambda: self.root.destroy()).anchor(tk.S)
            case dialogType.ERROR:
                tk.Label(self.root, text="An error has occurred!", font=("Arial", 20, "normal")).anchor(tk.CENTER)
                tk.Button(self.root, text="Done", command=lambda: self.root.destroy()).anchor(tk.S)
