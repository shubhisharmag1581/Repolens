from app import analyze
def test_self():
 x=analyze('.')
 assert x['files'] > 0 and 0 <= x['score'] <= 100
