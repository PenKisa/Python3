from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.orm import sessionmaker

engine = create_engine("postgresql+psycopg2://postgres:qwerty@localhost/postgres")
Base = declarative_base()
class StiamUser(Base) :
    __tablename__ = "You" 

    id = Column(Integer, primary_key = True, nullable= False)
    nickname = Column(String, nullable= False)
    hours = Column(Integer, default = 0)
    achivements = Column(Integer, default= 1)




Base.metadata.create_all(engine)
Session = sessionmaker(bind= engine)

sus = Session()


NewUser = StiamUser(id = 0, nickname = f"Guest228")

sus.merge(NewUser)
sus.commit()

sus.close()