#DIGIT_ORIGIN_MAPPER

def get_digit_and_original_lists(limit_num):
    digit_bucket = []
    orig_refs = []

    for current in range(1, limit_num + 1):
        as_txt = str(current)

        for ch in as_txt:
            try:
                digit_bucket.append(int(ch))
            except ValueError:
                pass

        for _ in range(len(as_txt)):
            orig_refs.append(current)

    if digit_bucket:
        digit_bucket.pop()
    if orig_refs:
        orig_refs.pop()

    return digit_bucket, orig_refs


def main():
    user_raw = input("Enter the number you want to be printed: ")

    try:
        n_val = int(user_raw)
    except ValueError:
        print("Oops, that wasn't a valid number.")
        return

    d_list, o_list = get_digit_and_original_lists(n_val)
    print("Digit list:", d_list)

    idx_raw = input("Enter index for whose original number you want to be printed: ")

    try:
        idx = int(idx_raw) - 1
    except ValueError:
        print("Invalid input (not a number).")
        return

    if 0 <= idx < len(o_list):
        print("Number:", o_list[idx])
    else:
        print("Invalid (index out of range)")


if __name__ == "__main__":
    main()
