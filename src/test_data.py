"""
Test data for the application, including user credentials and environment-specific configurations."""

### User Credentials ###
USER_ID1 = "standard_user"
LOCKED_USER_ID = "locked_out_user"
USER_PW = "secret_sauce"

### Test Data management for each environment ###
TEST_DATA = {
    "valid_user_id": {
        "DEV": "standard_user",
        "TEST": "standard_user",
        "PRD": "standard_user"
    },
    "valid_password": {
        "DEV": "secret_sauce",
        "TEST": "secret_sauce",
        "PRD": "secret_sauce"
    },
    "locked_user_id": {
        "DEV": "locked_out_user",
        "TEST": "locked_out_user",
        "PRD": "locked_out_user"
    }
}

class TestData:
    """ Class to manage test data based on environment """
    def __init__(self, env: str = "DEV"):
        self.env = env.upper()  

    def get(self, key: str):
        if key not in TEST_DATA:
            raise KeyError(f"'{key}' 데이터가 test_data.py에 정의되지 않았습니다.")
        
        if self.env not in TEST_DATA[key]:
            raise KeyError(f"'{self.env}' 환경에 대한 '{key}' 데이터가 존재하지 않습니다.")
            
        return TEST_DATA[key][self.env]