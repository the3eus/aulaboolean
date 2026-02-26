#construindo logica do 'not'

print()
print()

var_1 = True
var_2 = False

print('var_1 {} quando negada fica {}'.format(var_1, not var_1))
print('var_2 {} quando negada fica {}'.format(var_2, not var_2))

print()
print()

#construindo logica do AND


var_1_t = True
var_1_f = False
var_2_t = True
var_2_f = False


print('Quando var_1_t é {} e var_2_t {} o resultado é {} '.format(var_1_t, var_2_t, var_1_t and var_2_t))
print('Quando var_1_f é {} e var_2_t {} o resultado é {} '.format(var_1_f, var_2_t, var_1_f and var_2_t))
print('Quando var_1_t é {} e var_2_f {} o resultado é {} '.format(var_1_t, var_2_f, var_1_t and var_2_f))
print('Quando var_1_f é {} e var_2_f {} o resultado é {} '.format(var_1_f, var_2_f, var_1_f and var_2_f))

#multiplas regras de logica

print()
print()


var_1_t = True
var_1_f = False
var_2_t = True
var_2_f = False

var_resultado = ((var_1_t and var_2_f) or ((var_1_f or var_2_t) and not var_2_f))
print('o resultado da logica é {} '.format(var_resultado))

print()
print()
\
\


var_a_t = True
var_a_f = False
var_b_t = True
var_b_f = False


print('Quando var_a_t é {} e var_b_t {} o resultado é {} '.format(var_a_t, var_b_t, var_a_t and var_b_t))
print('Quando var_a_f é {} e var_b_t {} o resultado é {} '.format(var_a_f, var_b_t, var_a_f and var_b_t))
print('Quando var_a_t é {} e var_b_f {} o resultado é {} '.format(var_a_t, var_b_f, var_a_t and var_b_f))
print('Quando var_a_f é {} e var_b_f {} o resultado é {} '.format(var_a_f, var_b_f, var_a_f and var_b_f))

print()
print()

var_resultado = ((var_a_t and var_b_f) or ((var_a_f or var_b_t) and not var_b_f))
print('o resultado da logica é {} '.format(var_resultado))



