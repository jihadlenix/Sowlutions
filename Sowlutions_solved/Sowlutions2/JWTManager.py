
class JWTManager:
    # The constructor method to initialize new objects
    def __init__(self):
        self.payload = {}
        self.secret_key = ''
        self.duration = 0
        self.token= ""


    def set_secret_key(self,my_secret_key):
         self.secret_key = my_secret_key  

    def encode_payload(self,payload,my_secret_key,duration):
         self.payload = payload
         self.secret_key = my_secret_key
         self.duration = duration
         self.token ="token" #specific token
         return self.token

    def decode_token(self,token,secret_key):
         #we should decode the token using the secret key
         return self.payload
    
    def verify_token(self,token,secret_key):
         if (self.token == self.decode_token(token,secret_key) and not self.is_token_expired(token)): # we should check if the token expired or not 
              return True
         else:
              return False
         
    def refresh_token(self,token,secret_key,duration):
         payload = self.decode_token(token,secret_key)
         refreshed_token = self.encode_payload(payload,secret_key,self.duration+duration)
         return refreshed_token
    

    def is_token_expired(self,token):
         self.decode_token(token,self.secret_key)
         if (self.duration <= 0):
              return True
         else:
              return False
         

def main():
    print("Hello, world!")

    jwt_manager = JWTManager()

    jwt_manager.set_secret_key("my_secret_key")
    payload = {
         "user_id":123,
         "username":"john_doe"
    }

    token = jwt_manager.encode_payload(payload,"my_secret_key",3600)
    decoded_payload = jwt_manager.decode_token(token,"my_secret_key")
    print(decoded_payload)

    is_valid = jwt_manager.verify_token(token,"my_secret_key")
    print("the token is ",is_valid,)

    refreshed_token = jwt_manager.refresh_token(token,"my_secret_key",1800)

    is_valid_refreshed = jwt_manager.verify_token(refreshed_token,"my_secret_key")
    print(is_valid_refreshed)
    is_expired = jwt_manager.is_token_expired(token)
    print(is_expired)


if __name__ == '__main__':
    main()

         
