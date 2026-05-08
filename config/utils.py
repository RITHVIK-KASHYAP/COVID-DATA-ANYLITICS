"""
COVID-19 Analysis - Utility Functions
Provides helper functions for the analysis pipeline
"""

import os
import json
from pathlib import Path
from datetime import datetime

class ProjectUtil:
    """Utility class for COVID-19 analysis project"""
    
    @staticmethod
    def create_timestamp_filename(base_name: str, ext: str = ".csv") -> str:
        """Create a filename with timestamp"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return f"{base_name}_{timestamp}{ext}"
    
    @staticmethod
    def get_file_size(filepath: str) -> str:
        """Get human-readable file size"""
        size_bytes = os.path.getsize(filepath)
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024
        return f"{size_bytes:.2f} TB"
    
    @staticmethod
    def list_directory_contents(directory: str) -> dict:
        """List all files in a directory with metadata"""
        contents = {}
        try:
            for item in os.listdir(directory):
                item_path = os.path.join(directory, item)
                if os.path.isfile(item_path):
                    contents[item] = {
                        'type': 'file',
                        'size': ProjectUtil.get_file_size(item_path),
                        'modified': datetime.fromtimestamp(os.path.getmtime(item_path)).isoformat()
                    }
                elif os.path.isdir(item_path):
                    contents[item] = {
                        'type': 'directory',
                        'files': len(os.listdir(item_path))
                    }
        except Exception as e:
            print(f"Error reading directory: {e}")
        return contents
    
    @staticmethod
    def create_project_summary(project_root: str) -> dict:
        """Create a project summary with statistics"""
        summary = {
            'timestamp': datetime.now().isoformat(),
            'directories': {},
            'total_files': 0,
            'total_size': 0
        }
        
        for root, dirs, files in os.walk(project_root):
            for file in files:
                filepath = os.path.join(root, file)
                relative_path = os.path.relpath(filepath, project_root)
                try:
                    size = os.path.getsize(filepath)
                    summary['total_files'] += 1
                    summary['total_size'] += size
                    
                    dir_name = os.path.dirname(relative_path)
                    if dir_name not in summary['directories']:
                        summary['directories'][dir_name] = {'files': 0, 'size': 0}
                    
                    summary['directories'][dir_name]['files'] += 1
                    summary['directories'][dir_name]['size'] += size
                except Exception as e:
                    print(f"Error processing file {filepath}: {e}")
        
        return summary
    
    @staticmethod
    def print_project_structure(project_root: str, indent: str = ""):
        """Print project structure in tree format"""
        items = []
        try:
            for item in sorted(os.listdir(project_root)):
                if not item.startswith('.'):
                    items.append(item)
        except PermissionError:
            return
        
        for i, item in enumerate(items):
            path = os.path.join(project_root, item)
            is_last = i == len(items) - 1
            current_prefix = "└── " if is_last else "├── "
            print(f"{indent}{current_prefix}{item}")
            
            if os.path.isdir(path) and not item.startswith('__'):
                next_indent = indent + ("    " if is_last else "│   ")
                ProjectUtil.print_project_structure(path, next_indent)

class DataValidator:
    """Validation utilities for data quality checks"""
    
    @staticmethod
    def check_required_files(file_paths: list) -> tuple:
        """Check if all required files exist"""
        missing = []
        found = []
        
        for file_path in file_paths:
            if os.path.exists(file_path):
                found.append(file_path)
            else:
                missing.append(file_path)
        
        return found, missing
    
    @staticmethod
    def validate_csv_headers(filepath: str, expected_headers: list) -> dict:
        """Validate CSV file headers"""
        import csv
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                reader = csv.reader(f)
                actual_headers = next(reader)
                
                missing_headers = set(expected_headers) - set(actual_headers)
                extra_headers = set(actual_headers) - set(expected_headers)
                
                return {
                    'valid': len(missing_headers) == 0,
                    'missing_headers': list(missing_headers),
                    'extra_headers': list(extra_headers),
                    'header_count': len(actual_headers)
                }
        except Exception as e:
            return {'valid': False, 'error': str(e)}

def print_welcome_banner():
    """Print project welcome banner"""
    banner = """
    ╔════════════════════════════════════════════════════════════╗
    ║     COVID-19 GLOBAL ANALYSIS USING PYSPARK                ║
    ║     End-to-End Data Analytics Pipeline                    ║
    ║                                                            ║
    ║     Version: 1.0                                           ║
    ║     Status: Production Ready                              ║
    ║     Last Updated: May 7, 2026                             ║
    ╚════════════════════════════════════════════════════════════╝
    """
    print(banner)

def print_project_status(project_root: str):
    """Print comprehensive project status"""
    print("\n" + "="*60)
    print("PROJECT STATUS REPORT")
    print("="*60)
    
    util = ProjectUtil()
    summary = util.create_project_summary(project_root)
    
    print(f"\nGenerated: {summary['timestamp']}")
    print(f"\nTotal Files: {summary['total_files']}")
    print(f"Total Size: {summary['total_size'] / (1024**2):.2f} MB")
    
    print(f"\nDirectory Breakdown:")
    for dir_name, stats in sorted(summary['directories'].items()):
        size_mb = stats['size'] / (1024**2)
        print(f"  {dir_name or 'root'}: {stats['files']} files ({size_mb:.2f} MB)")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    # Example usage
    print_welcome_banner()
    
    project_root = Path(__file__).parent.parent
    print(f"\nProject Structure ({project_root}):")
    print("="*60)
    
    ProjectUtil.print_project_structure(str(project_root))
    print_project_status(str(project_root))
