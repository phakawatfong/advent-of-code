# q2_input = "rygvvyyroyyoyggoyrryyyooorrrorovyryyvvvggygyryggyygvyggovogyoyrrrvgyyyogyvyyggvgrgryoygryorrroooyryogovyyyvgvoyoyrryyggrrvggyrogyvrgyoygvovvovvoyvrgrogoogrygvrgooyyrggvgyvvyoyggogogoyovroovovyrvrooyrgoggooyoyrrryygooyyoygrygvygvrooyvooogoyyyrogrrryvvoroyygyyygrryggryyrrroyogovoooyvyyooyyoooovvvyvoyryrrgyogorooooyryovygvvvorogrogogoyggvyvyyvovoggyoorvrvgoggoyrgygvggvrvygvyyvggvoogvrggrgyyroogooyoorgrovrggooggryovyyrorrvryrygorrgrrryooovorovvyryvyoooggovrggogoooyygvoyrgygygyrorogyovryoovroogogrrgryrogyvgryyyoyyyggggogrygvygvgryroovgogroovgrogyvyryggvvgrvrrgvryryrvgygyyoyooyvvygyvyrgvgyggoooovrroyvyoovyyggoggovovgooyrogoyorvyogygorgroyvoyoyygyryrrgyrygyogyyggorgoooorrorvrggyoogyvovogovygyygvorggyggrrgyyvvovgrryoggyggrogoyvgvyyrrgvgovryogyryyyyyyrvyvyvyygygyroovoyyrroryrvvvryrygogyovroyvgyrrryvgvogvyvgrooyrryyygyyyyygvvyygovororgvgvoorgyyggoyyvgyrvrvgyyrvgyoygvvrgygoygryorgyvoygyyrrvyyoygyryogogggvvogvgygrygogovrvvogvrrygooggvroygyoyoryygorvovgrrygvgyoyovggoogyrryrgvvyrvgoyyovoyoyrooyoyyyyovyrgyorvgovyygyyoooyovvyoyoorroryrygyooryyyvrovooyrr"

q1_input = "rybryb" # testcase --> rearrange 'rrbbyy' total dis -> 32
walk_pattern = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
hash_map = {c: [] for c in walk_pattern}
rearrange_hash_map = {}


def get_steps_per_round(q1_input: str) -> dict[str, int]:
    pos = 0 # start on r
    for c in q1_input:
        # print(f"color: {c}")
        step = 0
        while True:
            pos += 1
            if pos == len(walk_pattern):
                pos = 0 # reset pos when end of STRING

            step += 1 # keep counting
            if c == walk_pattern[pos]:
                break # break from while force new walk with carried over steps
        # print(f"final step: {step}")
        hash_map[c].append(step)
        # print(f"hash_map each for: {hash_map}")

    # print(hash_map)
    return hash_map


def get_max_from_1st_ele(input_dict: dict[str, int]):
    max_value = 0
    for k, v in input_dict.items():
        if len(v) > 0:
            first_ele = int(v[0])
            print(f"first_ele: {first_ele}")
            if first_ele > max_value:
                max_value = v
                to_pop_key = k

    rearrange_hash_map[k] = max_value

    return input_dict.pop(to_pop_key), rearrange_hash_map

hash_map_1st = get_steps_per_round(q1_input)
print(f"hash_map_1st: {hash_map_1st}")
hash_map_pop = get_max_from_1st_ele(hash_map_1st)
print(f"hash_map_pop: {hash_map_pop}")




