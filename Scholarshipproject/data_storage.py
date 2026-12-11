user_profiles = {}

def get_user_profile(user_id: int) -> dict:
    return user_profiles.get(user_id, {})