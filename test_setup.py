"""
Test configuration and utility functions for SATGE-1 Django
"""

def test_imports():
    """Test if all imports work correctly"""
    try:
        import django
        from apps.core.models import User
        from apps.learning.models import Topic, Unit, MCQQuestion
        from apps.messaging.models import DirectMessage
        print("✓ All imports successful")
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False


def test_database():
    """Test database connection"""
    try:
        from django.db import connection
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()
        print("✓ Database connection successful")
        return True
    except Exception as e:
        print(f"✗ Database error: {e}")
        return False


def test_models():
    """Test if all models are properly configured"""
    try:
        from apps.core.models import User
        from apps.learning.models import Unit, Topic, MCQQuestion
        from apps.messaging.models import DirectMessage
        
        models = [User, Unit, Topic, MCQQuestion, DirectMessage]
        for model in models:
            _ = model._meta
        
        print("✓ All models configured correctly")
        return True
    except Exception as e:
        print(f"✗ Model error: {e}")
        return False


if __name__ == '__main__':
    print("Running SATGE-1 Django Tests...\n")
    
    all_pass = True
    all_pass &= test_imports()
    all_pass &= test_database()
    all_pass &= test_models()
    
    print()
    if all_pass:
        print("✓ All tests passed!")
    else:
        print("✗ Some tests failed. Check configuration.")
