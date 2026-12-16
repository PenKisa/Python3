from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.orm import sessionmaker
import faker
import random

engine = create_engine("postgresql+psycopg2://postgres:qwerty@localhost/postgres")
Base = declarative_base()
class Nya(Base) :
    __tablename__ = "Nyaaaaaaa" 

    NyaUser = Column(Integer, primary_key= True, nullable=False)
    NyaKolVo = Column(Integer, default = 1)



fake = faker.Faker("RU_ru")

Base.metadata.create_all(engine)
Session = sessionmaker(bind= engine)

sus = Session()
#for i in range(3000) :
    #NewNya = Nya(NyaUser = i, NyaKolVo = random.randint(0, 3000))
    #sus.merge(NewNya)

sus.commit()



qwery = sus.query(Nya).filter(Nya.NyaUser < 1000)
firstNya = qwery.first()
AllNya = qwery.all()
countNya = qwery.count()
#print(firstNya, AllNya, countNya)
for x in AllNya :
    print(x.NyaUser, x.NyaKolVo)

#qwery1 = sus.query(Nya).filter(Nya.NyaUser == 666).update({"NyaKolVo" : 999999})
#sus.commit()

qwery2 = sus.query(Nya).filter(Nya.NyaUser == 666).delete()
sus.commit()
sus.close()