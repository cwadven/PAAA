from abstract_patterns.factory_method_pattern.animal_factories import NormalAnimalFactory

normal_animal_factory = NormalAnimalFactory()
animal = normal_animal_factory.perform_create_animal("cat")
animal.move()