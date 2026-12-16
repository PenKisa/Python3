from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.orm import sessionmaker

engine = create_engine("postgresql+psycopg2://postgres:qwerty@localhost/postgres")
Base = declarative_base()
class Nya(Base) :
    __tablename__ = "Nyaaaaaaa" 

    NyaUser = Column(Integer, primary_key= True, nullable=False)
    NyaKolVo = Column(Integer, default = 1)




Base.metadata.create_all(engine)
Session = sessionmaker(bind= engine)

sus = Session()


NewNya = Nya(id = 0, nickname = f"Guest228")

sus.merge(NewNya)
sus.commit()

sus.close()