from app.db.session import engine
from app.db.base import Base

# Import all models so metadata knows about them
import app.models.user
import app.models.restaurant
import app.models.menu
import app.models.cart
import app.models.order
import app.models.order_item
import app.models.review

def reset():
    print("Dropping all tables...")
    Base.metadata.drop_all(bind=engine)
    print("Creating all tables...")
    Base.metadata.create_all(bind=engine)
    print("Done!")

if __name__ == "__main__":
    reset()
