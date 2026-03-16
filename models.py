from sqlalchemy import Column, Integer, String, Text
from database import Base


class Ability(Base):
    __tablename__ = "pokemon_abilities"

    id = Column(Integer, primary_key=True, index=True)
    raw_id = Column(String(13))
    user_id = Column(Integer)
    pokemon_ability_id = Column(Integer)
    effect = Column(Text)
    language = Column(Text)
    short_effect = Column(Text)
