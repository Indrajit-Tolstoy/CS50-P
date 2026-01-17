filename = input("enter filename: ").lower()
if "." in filename:
    ext = "." + filename.rsplit(".",1)[-1]

    if ext == ".jpg" or ext == ".jpeg":
        print("image/jpeg")
    elif ext == ".gif":
        print("image/gif")
    elif ext == ".png":
        print("image/png")
    elif ext == ".pdf":
        print("application/pdf")
    elif ext == ".txt":
        print("text/plain")
    elif ext == ".zip":
        print("application/zip")
    else:
        print("application/octet-stream")