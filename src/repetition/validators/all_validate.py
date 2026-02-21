from fastapi import HTTPException


class Validator:
    incorrect_symbols = "?/<>,[]{}|\\\"\'#№%^&*=+`~"
    all_numbers = "1234567890"

    @classmethod
    def entry_check(
            cls,
            text: str,
            symbols: str,
    ) -> bool:
        symb = set(symbols)
        result = any([i in text for i in symb])
        return result

    @classmethod
    def email_validator(
            cls, email: str
    ) -> str:
        valid_email = email.strip()
        if cls.entry_check(
            text=email,
            symbols=cls.incorrect_symbols,
        ):
            raise HTTPException(
                status_code=422,
                detail="Incorrect symbols in your email",
            )

        return valid_email

    @classmethod
    def password_validator(
            cls, password: str
    ) -> str:
        if cls.entry_check(
            text=password,
            symbols=cls.all_numbers,
        ) and len(password) >= 9:
            return password

        raise HTTPException(
            status_code=422,
            detail="Incorrect password",
        )