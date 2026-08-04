from database.models import User


def authenticate_user(username, password):
    """
    Authenticate user using username and password.
    Returns User object if valid, otherwise None.
    """

    user = User.query.filter_by(
        Username=username,
        Password=password
    ).first()

    return user