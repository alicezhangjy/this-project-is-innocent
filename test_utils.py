import unittest
import os
import json
import tempfile
from unittest.mock import patch, mock_open
from utils import (
    load_config, log_activity, validate_input, format_output,
    sanitize_filename, get_file_size, create_backup, hash_string
)

class TestUtils(unittest.TestCase):
    
    def setUp(self):
        """Set up test fixtures"""
        self.test_config = {"debug": True, "max_items": 50}
        self.test_data = ["item1", "item2", "item3"]
    
    def test_load_config_file_exists(self):
        """Test loading config when file exists"""
        mock_config = '{"debug": true, "max_items": 50}'
        with patch('builtins.open', mock_open(read_data=mock_config)):
            config = load_config("test_config.json")
            self.assertEqual(config["debug"], True)
            self.assertEqual(config["max_items"], 50)
    
    def test_load_config_file_not_found(self):
        """Test loading config when file doesn't exist"""
        with patch('builtins.open', side_effect=FileNotFoundError):
            config = load_config("missing_config.json")
            self.assertEqual(config["debug"], True)
            self.assertEqual(config["max_items"], 100)
    
    def test_validate_input_valid_string(self):
        """Test input validation with valid string"""
        self.assertTrue(validate_input("valid input"))
        self.assertTrue(validate_input("123"))
    
    def test_validate_input_invalid_string(self):
        """Test input validation with invalid string"""
        self.assertFalse(validate_input(""))
        self.assertFalse(validate_input("   "))
        self.assertFalse(validate_input(None))
        self.assertFalse(validate_input([]))
    
    def test_format_output_json(self):
        """Test JSON output formatting"""
        result = format_output(self.test_data, "json")
        self.assertIn("item1", result)
        self.assertTrue(result.startswith('['))
    
    def test_format_output_csv(self):
        """Test CSV output formatting"""
        result = format_output(self.test_data, "csv")
        self.assertEqual(result, "item1\nitem2\nitem3")
    
    def test_format_output_default(self):
        """Test default output formatting"""
        result = format_output(self.test_data, "unknown")
        self.assertEqual(result, str(self.test_data))
    
    def test_sanitize_filename(self):
        """Test filename sanitization"""
        unsafe_name = "file<>name|with?unsafe*chars"
        safe_name = sanitize_filename(unsafe_name)
        self.assertEqual(safe_name, "file__name_with_unsafe_chars")
    
    def test_get_file_size_existing_file(self):
        """Test getting file size for existing file"""
        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            tmp.write(b"test content")
            tmp.flush()
            size = get_file_size(tmp.name)
            self.assertEqual(size, 12)  # "test content" is 12 bytes
            os.unlink(tmp.name)
    
    def test_get_file_size_non_existing_file(self):
        """Test getting file size for non-existing file"""
        size = get_file_size("non_existing_file.txt")
        self.assertEqual(size, 0)
    
    def test_hash_string_sha256(self):
        """Test string hashing with SHA256"""
        text = "hello world"
        expected = "b94d27b9934d3e08a52e52d7da7dabfac484efe37a5380ee9088f7ace2efcde9"
        result = hash_string(text, "sha256")
        self.assertEqual(result, expected)
    
    def test_hash_string_md5(self):
        """Test string hashing with MD5"""
        text = "hello world"
        expected = "5eb63bbbe01eeed093cb22bb8f5acdc3"
        result = hash_string(text, "md5")
        self.assertEqual(result, expected)
    
    def test_hash_string_invalid_algorithm(self):
        """Test string hashing with invalid algorithm"""
        with self.assertRaises(ValueError):
            hash_string("test", "invalid_algorithm")
    
    def test_create_backup(self):
        """Test backup creation"""
        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            tmp.write(b"test content for backup")
            tmp.flush()
            
            try:
                backup_path = create_backup(tmp.name)
                self.assertTrue(os.path.exists(backup_path))
                
                # Verify backup content
                with open(backup_path, 'rb') as backup_file:
                    backup_content = backup_file.read()
                    self.assertEqual(backup_content, b"test content for backup")
                
                # Clean up
                os.unlink(backup_path)
                os.rmdir("backups")
            finally:
                os.unlink(tmp.name)

if __name__ == '__main__':
    # Create a test runner with verbosity
    unittest.main(verbosity=2)
