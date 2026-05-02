from gui import *


def main():
    window = Tk()
    window.title('Linear Transformations')
    window.geometry('400x600')
    window.resizable(False, False)

    Gui(window)
    window.mainloop()


if __name__ == '__main__':
    main()
