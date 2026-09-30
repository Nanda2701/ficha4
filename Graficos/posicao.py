def centrar(user, ularg, usalt):

    elarg = user.winfo_screenwidth()
    ealt = user.winfo_screenheight()

    posx = elarg//2 - ularg//2
    posy = ealt//2 - usalt//2

    return f"{ularg}x{usalt}+{posx}+{posy}"



