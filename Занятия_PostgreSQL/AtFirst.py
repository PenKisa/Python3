from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.orm import sessionmaker
import faker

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

fake = faker.Faker("RU_ru")
#for i in range(3000) :
    #NewUser = StiamUser(id = i, nickname = f"{fake.user_name()}")
    #sus.merge(NewUser)
#sus.commit


qwery = sus.query(StiamUser).filter(StiamUser.id < 1000)
firstUser = qwery.first()
AllUsers = qwery.all()
countUsers = qwery.count()

for x in AllUsers :
    print(x.id, x.nickname)


UPDQwery = sus.query(StiamUser).filter(StiamUser.id == 52).update({"nickname" : "да здраствует санкт-петербург и это город наш!!!!"})
sus.commit()

DELqwery = sus.query(StiamUser).filter(StiamUser.id == 666).delete()
sus.commit()

qwery = sus.query(StiamUser).filter(StiamUser.id < 1000)
firstUser = qwery.first()
AllUsers = qwery.all()
countUsers = qwery.count()

for x in AllUsers :
    print(x.id, x.nickname)

print(f"first: {firstUser},count: {countUsers}")


sus.close()