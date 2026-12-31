from pydantic import BaseModel, Field, field_validator

CATEGORIES = [
    "Essential",
    "Oversized",
    "Heavyweight",
    "Graphic",
    "Zip-Up",
    "Signature",
]


class ProductCreate(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    category: str
    price: float = Field(gt=0)
    description: str = Field(default="", max_length=500)

    @field_validator("name")
    @classmethod
    def clean_name(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("name must not be blank")
        return value

    @field_validator("category")
    @classmethod
    def known_category(cls, value: str) -> str:
        # Only the six real HOODHAUS collections are accepted.
        if value not in CATEGORIES:
            raise ValueError(f"category must be one of: {', '.join(CATEGORIES)}")
        return value


class Product(ProductCreate):
    id: int


class ProductUpdate(BaseModel):
    # Every field is optional: PATCH changes only what is sent.
    name: str | None = Field(default=None, min_length=1, max_length=120)
    category: str | None = None
    price: float | None = Field(default=None, gt=0)
    description: str | None = Field(default=None, max_length=500)

    @field_validator("name")
    @classmethod
    def clean_name(cls, value: str | None) -> str | None:
        if value is None:
            return value
        value = value.strip()
        if not value:
            raise ValueError("name must not be blank")
        return value

    @field_validator("category")
    @classmethod
    def known_category(cls, value: str | None) -> str | None:
        if value is not None and value not in CATEGORIES:
            raise ValueError(f"category must be one of: {', '.join(CATEGORIES)}")
        return value


class CartItemAdd(BaseModel):
    product_id: int
    quantity: int = Field(default=1, ge=1, le=99)


class CartItem(BaseModel):
    product_id: int
    name: str
    unit_price: float
    quantity: int
    line_total: float


class Cart(BaseModel):
    items: list[CartItem]
    item_count: int
    total: float


class CartItemUpdate(BaseModel):
    # Zero is rejected: removing the line is how an item leaves the cart.
    quantity: int = Field(ge=1, le=99)
