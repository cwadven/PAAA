import jwt


jwt_token = jwt.encode({'hello': 'world'}, 'secret', algorithm='HS256')
print(jwt.decode(jwt_token, 'secret', algorithms=['HS256']))
