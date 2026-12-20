import src.family_ties
import unittest


class TestFamilyTies(unittest.TestCase):

    def test_making_an_object_w_inheritance(self):
        person_object = src.person.Person
        doe_object = src.family_ties.Doe

        self.assertNotIsInstance(
            doe_object, person_object
        )

        self.assertNotIsInstance(
            doe_object, doe_object
        )

        self.assertIsInstance(
            doe_object(
                'the_first', 'doe', 'M', 1910,
            ),
            person_object
        )

        self.assertIsSubclass(
            doe_object, person_object
        )

        self.assertEqual(
            dir(doe_object),
            dir(person_object)
        )

    def test_objects_w_one_parent(self):
        doe = src.family_ties.Doe(
            'the_first', 'doe', 'M', 1910,
        )
        self.assertEqual(doe.last_name, 'doe')
        self.assertEqual(
            src.family_ties.Doe.__mro__,
            (
                src.family_ties.Doe,
                src.person.Person,
                object
            )
        )

        joe = src.family_ties.Blow('joe')
        self.assertEqual(joe.last_name, 'blow')
        self.assertEqual(
            src.family_ties.Blow.__mro__,
            (
                src.family_ties.Blow,
                src.person.Person,
                object
            )
        )

        doe = src.person.Person(
            'the_first', 'doe', 'M', 1910
        )
        self.assertEqual(doe.last_name, 'doe')

        blow = src.person.Person(
            'blow', 'blow', 'M', 1915
        )
        self.assertEqual(blow.last_name, joe.last_name)
        self.assertEqual(
            src.person.Person.__mro__,
            (
                src.person.Person,
                object
            )
        )

        jane = src.person.Person(
            'jane', 'doe', 'F', 1940
        )
        self.assertEqual(jane.last_name, doe.last_name)

        john = src.family_ties.Smith('john')
        self.assertEqual(john.last_name, 'smith')
        self.assertEqual(
            src.family_ties.Smith.__mro__,
            (
                src.family_ties.Smith,
                src.person.Person,
                object
            )
        )

        smith = src.person.Person(
            'john', 'smith', 'M', 1912,
        )
        self.assertEqual(smith.last_name, john.last_name)

    def test_objects_w_more_than_one_parent(self):
        joe = src.family_ties.Joe()
        self.assertEqual(joe.first_name, 'joe')
        self.assertEqual(joe.last_name, 'blow')
        self.assertEqual(joe.eye_color, 'blue')
        self.assertIsSubclass(
            src.family_ties.Joe, src.family_ties.Blow
        )

        jane = src.family_ties.Jane()
        self.assertEqual(jane.first_name, 'jane')
        self.assertEqual(jane.last_name, 'doe')
        self.assertEqual(jane.eye_color, 'green')
        self.assertIsSubclass(
            src.family_ties.Jane, src.family_ties.Doe
        )

        john = src.family_ties.John()
        self.assertEqual(john.first_name, 'john')
        self.assertEqual(john.last_name, 'smith')
        self.assertEqual(john.eye_color, 'brown')
        self.assertIsSubclass(
            src.family_ties.John, src.family_ties.Smith
        )

        mary = src.family_ties.Mary()
        self.assertEqual(mary.first_name, 'mary')
        self.assertEqual(mary.last_name, joe.last_name)
        self.assertEqual(mary.eye_color, joe.eye_color)
        self.assertIsSubclass(
            src.family_ties.Mary, src.family_ties.Jane
        )
        self.assertIsSubclass(
            src.family_ties.Mary, src.family_ties.Joe
        )
        self.assertEqual(
            src.family_ties.Mary.__mro__,
            (
                src.family_ties.Mary,
                src.family_ties.Jane,
                src.family_ties.Doe,
                src.family_ties.Joe,
                src.family_ties.Blow,
                src.person.Person,
                object,
            )
        )

        martha = src.family_ties.Martha()
        self.assertEqual(martha.first_name, 'martha')
        self.assertEqual(martha.last_name, jane.last_name)
        self.assertEqual(martha.eye_color, jane.eye_color)
        self.assertIsSubclass(
            src.family_ties.Martha, src.family_ties.Joe
        )
        self.assertIsSubclass(
            src.family_ties.Martha, src.family_ties.Jane
        )
        self.assertEqual(
            src.family_ties.Martha.__mro__,
             (
                src.family_ties.Martha,
                src.family_ties.Joe,
                src.family_ties.Blow,
                src.family_ties.Jane,
                src.family_ties.Doe,
                src.person.Person,
                object,
            )
        )

        lil = src.family_ties.Lil()
        self.assertIsSubclass(
            src.family_ties.Lil, src.family_ties.John
        )
        self.assertIsSubclass(
            src.family_ties.Lil, src.family_ties.Mary
        )
        self.assertEqual(
            src.family_ties.Lil.__mro__,
            (
                src.family_ties.Lil,
                src.family_ties.John,
                src.family_ties.Smith,
                src.family_ties.Mary,
                src.family_ties.Jane,
                src.family_ties.Doe,
                src.family_ties.Joe,
                src.family_ties.Blow,
                src.person.Person,
                object,
            )
        )
        self.assertEqual(lil.first_name, 'lil')
        self.assertEqual(lil.last_name, mary.last_name)
        self.assertEqual(lil.eye_color, joe.eye_color)

        big = src.family_ties.Big()
        self.assertIsSubclass(
            src.family_ties.Big, src.family_ties.Mary
        )
        self.assertIsSubclass(
            src.family_ties.Big, src.family_ties.John
        )
        self.assertEqual(
            src.family_ties.Big.__mro__,
            (
                src.family_ties.Big,
                src.family_ties.Mary,
                src.family_ties.Jane,
                src.family_ties.Doe,
                src.family_ties.Joe,
                src.family_ties.Blow,
                src.family_ties.John,
                src.family_ties.Smith,
                src.person.Person,
                object,
            )
        )
        self.assertEqual(big.first_name, 'big')
        self.assertEqual(big.last_name, john.last_name)
        self.assertEqual(big.eye_color, john.eye_color)


# Exceptions seen
# AssertionError
# NameError
# AttributeError
# ModuleNotFoundError
# TypeError
# SyntaxError
