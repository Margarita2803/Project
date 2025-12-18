from users.models import CustomUser


def find_matches(user):
    if user.is_anonymous:
        return None
    else:
        potential_partners = CustomUser.objects.filter(
            gender=user.gender,
            age__gte=user.age - 5,
            age__lte=user.age + 5,
            city=user.city
        ).exclude(id=user.id)
        return potential_partners
