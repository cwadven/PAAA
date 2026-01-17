class SocialLoginHandler:
    def login(self):
        token = self.get_access_token()
        key = self.get_user_info(token)
        return self.get_database_from_user_info(key)

    def get_database_from_user_info(self, key):
        return {'id': 1, 'name': '이창우'}

    def get_access_token(self):
        raise NotImplementedError

    def get_user_info(self, token):
        raise NotImplementedError


class KakaoLoginHandler(SocialLoginHandler):
    def get_access_token(self):
        # 카카오 서버에 token 을 전달 해서 가져옴
        {
            'access_token': 'access_token',
            'refresh_token': 'refresh_token'
        }
        return 'access_token'

    def get_user_info(self, token):
        # 카카오 서버에 있는 내 유저 정보 중 키값 가져오기
        return '이창우'


class GoogleLoginHandler(SocialLoginHandler):
    def get_access_token(self):
        # 구글 서버에 token 을 전달 해서 가져옴
        {
            'token': 'access_token',
            'refresh': 'refresh_token'
        }
        return 'access_token'

    def get_user_info(self, token):
        # 구글 서버에 있는 내 유저 정보 중 키값 가져오기
        return '이창우'


class NaverLoginHandler(SocialLoginHandler):
    def get_access_token(self):
        # 구글 서버에 token 을 전달 해서 가져옴
        {
            'n': 'access_token',
            'r': 'refresh_token'
        }
        return 'access_token'

    def get_user_info(self, token):
        # 구글 서버에 있는 내 유저 정보 중 키값 가져오기
        return '이창우'


class AppleLoginHandler(SocialLoginHandler):
    def get_access_token(self):
        # 구글 서버에 token 을 전달 해서 가져옴
        return 'access_token'

    def get_user_info(self, token):
        # 구글 서버에 있는 내 유저 정보 중 키값 가져오기
        return '이창우'


social_login_handler = {
    'naver': NaverLoginHandler(),
    'google': GoogleLoginHandler(),
    'kakao': KakaoLoginHandler(),
}


social_login_handler.get('naver').login()
