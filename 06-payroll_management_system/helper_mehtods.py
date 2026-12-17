from decimal import Decimal


def id_checker(id :int | float)->float:
  if isinstance(id ,bool) or not isinstance(id,(int ,float)):
    raise TypeError('Entred Value Most Be Numberic')
  if id <=0:
    raise ValueError("Entred ID Most Be Greater Than 0")
  return id


def positive_number_checker(number :int | float|Decimal)->Decimal:
  if isinstance(number ,bool) or not isinstance(number,(int ,float,Decimal)):
    raise TypeError('Entred Value Most Be Numberic')
  if number <0:
    raise ValueError('Number Most Be Positive Number')
  return number