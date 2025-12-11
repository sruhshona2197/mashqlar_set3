# 11-mashq
words = ["apple", "cat", "hello", "sun", "banana"]
{len(w) for w in words}


# 12-mashq
{f"{i}-even" if i % 2 == 0 else f"{i}-odd" for i in range(1, 21)}


# 13-mashq
words = ["python", "apple", "door", "glass"]
{w[-1] for w in words}


# 14-mashq
texts = ["abc1", "hello", "py3thon", "nope", "7up"]
{s for s in texts if any(ch.isdigit() for ch in s)}

# 15-mashq
{i for i in range(1, 51) if (int(str(i)[0]) * (int(str(i)[1]) if len(str(i)) > 1 else 1)) == 6}
