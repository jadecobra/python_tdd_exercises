import src.person


class Doe(src.person.Person):

    def __init__(
            self, first_name,
            last_name=None, sex=None,
            year_of_birth=None,
        ):
        super().__init__(
            first_name, 'doe', sex,
            year_of_birth,
        )


class Blow(src.person.Person):

    def __init__(
            self, first_name,
            last_name=None, sex=None,
            year_of_birth=1911,
        ):
        super().__init__(
            first_name, 'blow', sex,
            year_of_birth,
        )


class Smith(src.person.Person):

    def __init__(self, first_name):
        self.eye_color = 'brown'
        super().__init__(
            first_name, last_name='smith',
            sex='M', year_of_birth=1915,
        )


class Jane(Doe):

    def __init__(
            self, first_name='jane',
            last_name=None, sex=None,
            year_of_birth=None,
        ):
        self.eye_color = 'green'
        super().__init__(
            first_name,
            sex='F',
            year_of_birth=1940,
        )


class Joe(Blow):

    def __init__(
            self, first_name='joe',
            last_name=None, sex=None,
            year_of_birth=None,
        ):
        self.eye_color = 'blue'
        super().__init__(first_name)


class Mary(Jane, Joe):

    def __init__(
            self, first_name='mary',
            last_name=None, sex=None,
            year_of_birth=None,
        ):
        super().__init__(first_name)


class Martha(Joe, Jane):

    def __init__(self):
        super().__init__('martha')


class John(Smith):

    def __init__(
            self, first_name='john',
            last_name=None, sex=None,
            year_of_birth=None,
        ):
        super().__init__(first_name)


class Lil(John, Mary):

    def __init__(self):
        super().__init__('lil')


class Big(Mary, John):

      def __init__(self):
          super().__init__('big')
