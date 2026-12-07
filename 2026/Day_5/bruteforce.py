input = "[0->7] [*7] [1->9] [*6] [1] [6] [/3] [bksp] [oct]"

def append(screen_value, A):
  return (screen_value * 10) + A

def multiply(screen_value, A):
  return screen_value * A

def divide(screen_value, A):
  return screen_value // A

def replace(screen_value, A, B):
  stack = []
  if screen_value == 0:
    if A == 0:
      return B
    else:
      return 0
  while screen_value > 0:
    num = screen_value % 10
    if num == A:
      stack.append(B)
    else:
      stack.append(num)
    screen_value //= 10
  final_value = 0
  index = len(stack) - 1
  while stack:
    final_value = final_value + (stack.pop() * (10 ** index))
    index -= 1
  return final_value

def octal(screen_value):
  return int(oct(screen_value)[2:])

def backspace(screen_value):
  return screen_value // 10

operations= {}

for btn in input.split():
  token = btn.strip("[]")
  if token == "oct":
    operations[btn] = lambda x: octal(x)
  elif token == "bksp":
    operations[btn] = lambda x: backspace(x)
  elif "->" in token:
    a, b = map(int, token.split("->"))
    operations[btn] = lambda x, a=a, b=b: replace(x, a, b)
  elif "/" in token:
    a = int(token[1:])
    operations[btn] = lambda x, a=a: divide(x, a)
  elif "*" in token:
    a = int(token[1:])
    operations[btn] = lambda x, a=a: multiply(x, a)
  else:
    a = int(token)
    operations[btn] = lambda x, a=a: append(x, a)

reachable = {0}
current_layer = {0}

for _ in range(3):
  next_layer = set()
  for val in current_layer:
    for op in operations.values():
      next_layer.add(op(val))
  reachable |= next_layer
  current_layer = next_layer

print("Total reachable sum:", sum(reachable))

reachable = {0}
current_layer = {0}

# Keep pressing buttons until an entire round discovers zero new valid numbers
while current_layer:
  next_layer = set()
  for val in current_layer:
    for op in operations.values():
      new_val = op(val)
      # Only keep values that fit on the 4-digit screen and haven't been seen yet
      if new_val < 10000 and new_val not in reachable:
        next_layer.add(new_val)
  reachable |= next_layer
  current_layer = next_layer

print("Total reachable sum:", sum(reachable))