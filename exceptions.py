class invalidateGpa(Exception):
    def __init__(self, *args):
        super().__init__(*args)


class invalidateStatus(Exception):
    def __init__(self, *args):
        super().__init__(*args)


class invalidateStudentIdNotIntNumber(Exception):
    def __init__(self, *args):
        super().__init__(*args)

class invalidateStudentIdNotFound(Exception):
    def __init__(self, *args):
        super().__init__(*args)



class notStringEmail(Exception):
    def __init__(self, *args):
        super().__init__(*args)

class invalidEmail(Exception):
    def __init__(self, *args):
        super().__init__(*args)