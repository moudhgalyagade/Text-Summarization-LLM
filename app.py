
def summarize(text):
    words = text.split()
    return " ".join(words[:30]) + "..."

if __name__ == "__main__":
    text = input("Enter long text: ")
    print("Summary:", summarize(text))
