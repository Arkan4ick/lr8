class Currency:
    def __init__(self, currency_id: str, num_code: int, char_code: str, name: str, value: float, nominal: int):
        self.id = currency_id
        self.num_code = num_code
        self.char_code = char_code
        self.name = name
        self.value = value
        self.nominal = nominal

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, value):
        if not isinstance(value, str):
            raise TypeError('id must be str')
        self._id = value

    @property
    def num_code(self):
        return self._num_code

    @num_code.setter
    def num_code(self, value):
        if not isinstance(value, int):
            raise TypeError('num_code must be int')
        self._num_code = value

    @property
    def char_code(self):
        return self._char_code

    @char_code.setter
    def char_code(self, value):
        if not isinstance(value, str):
            raise TypeError('char_code must be str')
        self._char_code = value

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError('name must be str')
        self._name = value

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, value):
        if not isinstance(value, (int,float)):
            raise TypeError('value must be numeric')
        self._value = float(value)

    @property
    def nominal(self):
        return self._nominal

    @nominal.setter
    def nominal(self, value):
        if not isinstance(value, int):
            raise TypeError('nominal must be int')
        if value <= 0:
            raise ValueError('nominal must be positive')
        self._nominal = value
