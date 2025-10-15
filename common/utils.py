def truncate_string(s, length):
    return (
        s[:length] + "...  (+" + str(len(s) - length) + " more characters)"
        if len(s) > length
        else s
    )
