
import os
from environ import Env

def test_ini_style_config(tmpdir):
    """Test that INI-style .env files are parsed correctly."""
    env_file = tmpdir.join('.env')
    env_file.write("""
[cache]
LOCATION=redis://default:redispw@localhost:6379
URL=redis://...

[email]
EMAIL_HOST=smtp.gmail.com
PORT=587
""")
    
    Env.read_env(env_file.strpath)
    
    assert os.getenv('CACHE_LOCATION') == 'redis://default:redispw@localhost:6379'
    assert os.getenv('CACHE_URL') == 'redis://...'
    assert os.getenv('EMAIL_EMAIL_HOST') == 'smtp.gmail.com'
    assert os.getenv('EMAIL_PORT') == '587'
    
    # Clean up environment variables
    del os.environ['CACHE_LOCATION']
    del os.environ['CACHE_URL']
    del os.environ['EMAIL_EMAIL_HOST']
    del os.environ['EMAIL_PORT']

def test_ini_style_config_with_redundant_prefix(tmpdir):
    """Test that INI-style .env files with redundant prefixes are parsed correctly."""
    env_file = tmpdir.join('.env')
    env_file.write("""
[email]
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
""")
    
    Env.read_env(env_file.strpath)
    
    # With the improved logic, this should not prepend the section
    assert os.getenv('EMAIL_HOST') == 'smtp.gmail.com'
    assert os.getenv('EMAIL_PORT') == '587'
    
    # Clean up environment variables
    del os.environ['EMAIL_HOST']
    del os.environ['EMAIL_PORT']
