def say_hello(
        first_name, last_name, year_of_birth,
    ):
    return (
        f'Hello, my name is {first_name}'
        f' {last_name} and I am'
        f' {2027-year_of_birth}.'
    )


def person(
        first_name, last_name,
        sex, year_of_birth,
    ):
    return (
        f'{first_name}, {last_name},'
        f' {sex}, {year_of_birth}'
    )
