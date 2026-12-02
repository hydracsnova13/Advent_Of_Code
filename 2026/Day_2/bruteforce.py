mapping = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}

input = "ggrrogvobgovroggbvrbgvogbbbgrbrbrbrbgoorggborbvbgggvrrbvovgboggbbororgrbovgbrrorrobrrobvrvrrgrbbbbrggorbrrggggrgobrvrgrggrorggrrgrrggrrrogorrrrrbobrrobrorvrovggvgobbrgrbogbrvrgobbbbrrgovrrbgrvvgvbggrrrrgbvggogorbrvrrobbrrrgvggogrogbboorrbbrbbbrgrrbrgorborrbvrrbrvbrrborbbrrvrrbbobrvbbgbrovrggogrrgbgvoobrbbrgborbgrvvgrrogrvgbobvvbvbgrgrggrobororooorrogrbgbobrvorgbroobbovrrrrbvrbbbbgrbrrrrogrgboobbbrrborgbboobgroorgorbrggogorvbbrgggvbrbvvbrbvrbbggbggrrrgorrgrooggbobbbovrgborgrbrobrogbbbbrrovggvbrbrovbbrggvrvbvrbbgrovrgggbbvoooggggggbobboorobrbvgrgroovoobrvgrrorgboorovbobbvobrgrobrrrrbgrgrbrbobbbrrovrvoogbvgrorvggogbrgrgvbvgobggrbgrbogrbobobgrggrrrgborggoobbovrgbobbvororbgggrbgbbbbobobborovbrbbbvgrrgobrorbbrboggvbbgbrbogvogorvrvrgovgrggrrvvgrggbgbborbrborbrbggogrbrgbgbvbbgorrrbovbbgogrgrroborborvgbrrgvggbrbgrgbbrrrroggbvobrbrgobgrrgvggrborrrvrgobrrgobvggvbobgbrrbgoogobgvobbrbovobgorrgbbgbbgrrrvbvbgrovgrrbovovgrrgogrvboroorvrbrbrorbgrrbrrobbovgvrrborrgvbbroorggvoggrgbrbggrgbbvggrgrgrbvoogrgrbrvgbvbovbgborrr"

distance_matrix = [[6,1,2,3,4,5], [5,6,1,2,3,4], [4,5,6,1,2,3], [3,4,5,6,1,2], [2,3,4,5,6,1], [1,2,3,4,5,6]]

freq_dict = {}

for i in range(len(input)):
  if input[i] not in freq_dict:
    count = 0
    for j in range(i, len(input)):
      if input[i] == input[j]:
        count += 1
    freq_dict[input[i]] = count

backup_dict = freq_dict
rearranged_input = ""
current_checkpoint = 'r'

for i in range(len(input)):
  max_key = ''
  max_value = -1
  for key,value in freq_dict.items():
    if value > 0 and max_value < distance_matrix[mapping[current_checkpoint]][mapping[key]]:
      max_value = distance_matrix[mapping[current_checkpoint]][mapping[key]]
      max_key = key
  rearranged_input += max_key
  current_checkpoint = max_key
  freq_dict[max_key] -= 1

rearranged_input = "r" + rearranged_input

sum = 0

for i in range(len(rearranged_input)-1):
  sum += distance_matrix[mapping[rearranged_input[i]]][mapping[rearranged_input[i+1]]]

print(sum)