from exceptions import NotPositiveNumberError

def positive_exepneses_checker(num:float)->float:
  if isinstance(num,bool) or not isinstance(num,(int,float)):
    raise TypeError('Entred Value Most be a number')
  if num<=0:
    raise NotPositiveNumberError('Entred Value Most be a positive value')
  return float(num)

