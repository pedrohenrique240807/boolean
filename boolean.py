
var_1 = True
var_2 = False

print('var_1 {} quando negada fica {}'.format(var_1, not var_1))
print('var_2 {} quando negada fica {}'.format(var_2, not var_2))


var_1_t = True
var_1_f = False
var_2_t = True
var_2_f = False

print('Quando var_1_t é {} E var_2_t {} é {}'.format(var_1_t,var_2_t,var_1_t and var_2_t))
print('Quando var_1_f é {} E var_2_t {} é {}'.format(var_1_f,var_2_t,var_1_f and var_2_t))
print('Quando var_1_t é {} E var_2_f {} é {}'.format(var_1_t,var_2_f,var_1_t and var_2_f))
print('Quando var_1_t é {} E var_2_t {} é {}'.format(var_1_f,var_2_f,var_1_f and var_2_f))
print()

print('Quando var_1_t é {} E var_2_t {} é {}'.format(var_1_t,var_2_t,var_1_t or var_2_t))
print('Quando var_1_f é {} E var_2_t {} é {}'.format(var_1_f,var_2_t,var_1_f or var_2_t))
print('Quando var_1_t é {} E var_2_f {} é {}'.format(var_1_t,var_2_f,var_1_t or var_2_f))
print('Quando var_1_t é {} E var_2_t {} é {}'.format(var_1_f,var_2_f,var_1_f or var_2_f))
print()

var_1_t = True
var_1_f = False
var_2_t = True
var_2_f = False

var_resultado = ((var_1_t and var_2_f) or ((var_1_f or var_2_t) and (not var_2_f)))
print('O resutadoda logica é {}'.format(var_resultado))
