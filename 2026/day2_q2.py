q1_input = "rygvvyyroyyoyggoyrryyyooorrrorovyryyvvvggygyryggyygvyggovogyoyrrrvgyyyogyvyyggvgrgryoygryorrroooyryogovyyyvgvoyoyrryyggrrvggyrogyvrgyoygvovvovvoyvrgrogoogrygvrgooyyrggvgyvvyoyggogogoyovroovovyrvrooyrgoggooyoyrrryygooyyoygrygvygvrooyvooogoyyyrogrrryvvoroyygyyygrryggryyrrroyogovoooyvyyooyyoooovvvyvoyryrrgyogorooooyryovygvvvorogrogogoyggvyvyyvovoggyoorvrvgoggoyrgygvggvrvygvyyvggvoogvrggrgyyroogooyoorgrovrggooggryovyyrorrvryrygorrgrrryooovorovvyryvyoooggovrggogoooyygvoyrgygygyrorogyovryoovroogogrrgryrogyvgryyyoyyyggggogrygvygvgryroovgogroovgrogyvyryggvvgrvrrgvryryrvgygyyoyooyvvygyvyrgvgyggoooovrroyvyoovyyggoggovovgooyrogoyorvyogygorgroyvoyoyygyryrrgyrygyogyyggorgoooorrorvrggyoogyvovogovygyygvorggyggrrgyyvvovgrryoggyggrogoyvgvyyrrgvgovryogyryyyyyyrvyvyvyygygyroovoyyrroryrvvvryrygogyovroyvgyrrryvgvogvyvgrooyrryyygyyyyygvvyygovororgvgvoorgyyggoyyvgyrvrvgyyrvgyoygvvrgygoygryorgyvoygyyrrvyyoygyryogogggvvogvgygrygogovrvvogvrrygooggvroygyoyoryygorvovgrrygvgyoyovggoogyrryrgvvyrvgoyyovoyoyrooyoyyyyovyrgyorvgovyygyyoooyovvyoyoorroryrygyooryyyvrovooyrr"

# q1_input = "rybryb" # testcase --> rearrange 'rrbbyy' total dis -> 32
walk_pattern = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"


def get_steps_per_round(walk_string: str, starting_pos: int) -> dict[str, int]:
    hash_map = {c: [] for c in walk_pattern}
    for c in walk_string:
        pos = starting_pos
        step = 0
        while True:
            pos += 1
            if pos == len(walk_pattern):
                pos = 0 # reset pos when end of STRING

            step += 1 # keep counting
            if c == walk_pattern[pos]:
                break # break from while force new walk with carried over steps
        hash_map[c].append(step)
    return hash_map


def get_max_from_1st_ele(color_to_steps: dict[str, int]):
    rearrange_hash_map = tuple()
    max_value = 0
    for k, v in color_to_steps.items():
        if len(v) > 0:
            first_ele = int(v[0])
            if first_ele > max_value:
                max_value = first_ele
                rearrange_hash_map  = k, max_value
    return rearrange_hash_map

def remove_char_from_max_1st_ele(walk_string: str, to_remove_char: str):
    return walk_string.replace(to_remove_char,"", 1)

result = []
final_result = []
start_pos = 0
remove_char_walk = q1_input
while len(remove_char_walk) > 0:
    result = get_steps_per_round(remove_char_walk, start_pos)
    # print(f"result: {result}")
    c, steps = get_max_from_1st_ele(result)
    final_result.append((c, steps))
    remove_char_walk = remove_char_from_max_1st_ele(remove_char_walk, c)
    # print(f"remove_char_walk: {remove_char_walk}")
    start_pos = walk_pattern.index(c)
    print(f"start_pos: {start_pos}")
    print(f"final_result: {final_result}")


final_sum = 0
rearrange_string = ""
for k,v in final_result:
    rearrange_string += k
    final_sum += v


print(f"final_sum: {final_sum}")
print(f"rearr: {rearrange_string}")