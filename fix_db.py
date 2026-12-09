from database import engine
from sqlalchemy import text

with engine.begin() as connection:
    connection.execute(
        text("ALTER TABLE users RENAME COLUMN imag_file TO image_file")
    )

print("Database fixed successfully!")