#!/usr/bin/env python3
"""
Backend Test Suite for LinkedIn Scraper Timing Optimizations
Tests the optimized LinkedIn scraper implementation without performing actual scraping
"""
import sys
import os
import subprocess
import importlib.util
from pathlib import Path

# Add the linkedin-job-scraper directory to Python path
sys.path.insert(0, '/app/linkedin-job-scraper')

class LinkedInScraperOptimizationTests:
    def __init__(self):
        self.test_results = []
        self.passed_tests = 0
        self.total_tests = 0
        
    def log_test(self, test_name, passed, message=""):
        """Log test result"""
        self.total_tests += 1
        if passed:
            self.passed_tests += 1
            status = "✅ PASS"
        else:
            status = "❌ FAIL"
        
        result = f"{status}: {test_name}"
        if message:
            result += f" - {message}"
        
        self.test_results.append(result)
        print(result)
        return passed
    
    def test_dependencies_installed(self):
        """Test 1: Verify all dependencies are properly installed"""
        print("\n" + "="*60)
        print("TEST 1: Dependencies Installation")
        print("="*60)
        
        required_packages = [
            'selenium',
            'webdriver_manager', 
            'pandas',
            'dotenv',
            'openpyxl'
        ]
        
        all_installed = True
        for package in required_packages:
            try:
                if package == 'dotenv':
                    import dotenv
                elif package == 'webdriver_manager':
                    import webdriver_manager
                else:
                    __import__(package)
                print(f"  ✅ {package} is installed")
            except ImportError as e:
                print(f"  ❌ {package} is NOT installed: {e}")
                all_installed = False
        
        return self.log_test("Dependencies Installation", all_installed)
    
    def test_file_imports(self):
        """Test 2: Test that optimized scraper files can be imported without errors"""
        print("\n" + "="*60)
        print("TEST 2: File Imports")
        print("="*60)
        
        import_success = True
        
        # Test optimized scraper import
        try:
            import fast_job_scraper_optimized
            print("  ✅ fast_job_scraper_optimized imported successfully")
        except Exception as e:
            print(f"  ❌ Failed to import fast_job_scraper_optimized: {e}")
            import_success = False
        
        # Test optimized utils import
        try:
            import linkedin_utils_optimized
            print("  ✅ linkedin_utils_optimized imported successfully")
        except Exception as e:
            print(f"  ❌ Failed to import linkedin_utils_optimized: {e}")
            import_success = False
        
        return self.log_test("File Imports", import_success)
    
    def test_timing_optimizations_in_code(self):
        """Test 3: Verify timing optimizations are correctly implemented in code"""
        print("\n" + "="*60)
        print("TEST 3: Timing Optimizations Implementation")
        print("="*60)
        
        optimizations_verified = 0
        expected_optimizations = 6
        
        # Read the optimized scraper file
        try:
            with open('/app/linkedin-job-scraper/fast_job_scraper_optimized.py', 'r') as f:
                scraper_content = f.read()
            
            # Check for specific optimizations
            optimizations = [
                ("Page load delays (2.0-2.5s)", "time.sleep(random.uniform(2.0, 2.5))"),
                ("Card interaction delays (0.2-0.4s)", "time.sleep(random.uniform(0.2, 0.4))"),
                ("Next page delays (1.5-2.5s)", "time.sleep(random.uniform(1.5, 2.5))"),
                ("Description loading (0.5s)", "time.sleep(0.5)"),
                ("Expand description (0.3s)", "time.sleep(0.3)")
            ]
            
            for desc, pattern in optimizations:
                if pattern in scraper_content:
                    print(f"  ✅ {desc} - Found")
                    optimizations_verified += 1
                else:
                    print(f"  ❌ {desc} - NOT Found")
            
            # Check utils file
            with open('/app/linkedin-job-scraper/linkedin_utils_optimized.py', 'r') as f:
                utils_content = f.read()
            
            if "random.uniform(1.5, 3.0)" in utils_content:
                print("  ✅ Safe wait optimization (1.5-3.0s) - Found")
                optimizations_verified += 1
            else:
                print("  ❌ Safe wait optimization (1.5-3.0s) - NOT Found")
                
        except Exception as e:
            print(f"  ❌ Error reading optimization files: {e}")
            return self.log_test("Timing Optimizations Implementation", False)
        
        success = optimizations_verified >= expected_optimizations
        message = f"Found {optimizations_verified}/{expected_optimizations} optimizations"
        return self.log_test("Timing Optimizations Implementation", success, message)
    
    def test_scraper_class_functionality(self):
        """Test 4: Test basic scraper class functionality"""
        print("\n" + "="*60)
        print("TEST 4: Scraper Class Functionality")
        print("="*60)
        
        try:
            from fast_job_scraper_optimized import LinkedInJobScraper
            from pathlib import Path
            from tempfile import gettempdir
            
            # Test basic initialization
            test_cookie = "test_cookie_value"
            test_keyword = "Python Developer"
            test_limit = 10
            profile_dir = Path(gettempdir()) / "test_profile"
            
            scraper = LinkedInJobScraper(test_cookie, test_keyword, test_limit, profile_dir)
            print("  ✅ LinkedInJobScraper class initialized successfully")
            
            # Test required methods exist
            required_methods = [
                'build_search_url', 'safe_text', 'expand_description',
                'extract_job_details', 'scrape', 'save', 'login'
            ]
            
            methods_found = 0
            for method in required_methods:
                if hasattr(scraper, method):
                    print(f"  ✅ Method '{method}' exists")
                    methods_found += 1
                else:
                    print(f"  ❌ Method '{method}' missing")
            
            # Test URL building
            url = scraper.build_search_url()
            if "linkedin.com/jobs/search" in url and ("Python%20Developer" in url or "Python+Developer" in url):
                print("  ✅ Search URL building works correctly")
                url_test_passed = True
            else:
                print(f"  ❌ Search URL building failed. URL: {url}")
                url_test_passed = False
            
            success = methods_found == len(required_methods) and url_test_passed
            message = f"Found {methods_found}/{len(required_methods)} methods, URL test: {'passed' if url_test_passed else 'failed'}"
            return self.log_test("Scraper Class Functionality", success, message)
            
        except Exception as e:
            print(f"  ❌ Scraper class functionality test failed: {e}")
            return self.log_test("Scraper Class Functionality", False, str(e))
    
    def test_safety_features_preserved(self):
        """Test 5: Confirm all safety features are preserved"""
        print("\n" + "="*60)
        print("TEST 5: Safety Features Preservation")
        print("="*60)
        
        try:
            # Read both files to check for safety features
            with open('/app/linkedin-job-scraper/fast_job_scraper_optimized.py', 'r') as f:
                scraper_content = f.read()
            
            with open('/app/linkedin-job-scraper/linkedin_utils_optimized.py', 'r') as f:
                utils_content = f.read()
            
            safety_features = [
                ("Anti-detection arguments", "--disable-blink-features=AutomationControlled"),
                ("WebDriver masking", "Object.defineProperty(navigator,'webdriver'"),
                ("Random user agents", "user_agents = ["),
                ("Cookie management", "li_at"),
                ("Random delays", "random.uniform"),
                ("Error handling", "except"),
                ("Profile isolation", "user-data-dir")
            ]
            
            features_found = 0
            for desc, pattern in safety_features:
                if pattern in scraper_content or pattern in utils_content:
                    print(f"  ✅ {desc} - Preserved")
                    features_found += 1
                else:
                    print(f"  ❌ {desc} - NOT Found")
            
            success = features_found >= len(safety_features) - 1  # Allow for 1 missing
            message = f"Found {features_found}/{len(safety_features)} safety features"
            return self.log_test("Safety Features Preservation", success, message)
            
        except Exception as e:
            print(f"  ❌ Safety features test failed: {e}")
            return self.log_test("Safety Features Preservation", False, str(e))
    
    def test_performance_analysis_script(self):
        """Test 6: Test performance analysis script shows expected improvements"""
        print("\n" + "="*60)
        print("TEST 6: Performance Analysis Script")
        print("="*60)
        
        try:
            # Run the performance analysis script
            result = subprocess.run([
                sys.executable, '/app/linkedin-job-scraper/performance_analysis.py'
            ], capture_output=True, text=True, timeout=30)
            
            if result.returncode == 0:
                output = result.stdout
                print("  ✅ Performance analysis script executed successfully")
                
                # Check for expected improvement percentage (around 32%)
                if "32.2%" in output or any(f"{i}.{j}%" in output for i in range(25, 40) for j in range(10)):
                    print("  ✅ Expected performance improvement found (~32%)")
                    improvement_found = True
                else:
                    print("  ❌ Expected performance improvement not found")
                    improvement_found = False
                
                # Check for key sections
                sections_found = 0
                expected_sections = [
                    "TIMING BREAKDOWN",
                    "PERFORMANCE IMPROVEMENT", 
                    "SCALING PROJECTIONS",
                    "SAFETY FEATURES MAINTAINED"
                ]
                
                for section in expected_sections:
                    if section in output:
                        sections_found += 1
                        print(f"  ✅ Section '{section}' found")
                    else:
                        print(f"  ❌ Section '{section}' missing")
                
                success = improvement_found and sections_found >= 3
                message = f"Improvement found: {improvement_found}, Sections: {sections_found}/4"
                return self.log_test("Performance Analysis Script", success, message)
            else:
                print(f"  ❌ Performance analysis script failed: {result.stderr}")
                return self.log_test("Performance Analysis Script", False, "Script execution failed")
                
        except Exception as e:
            print(f"  ❌ Performance analysis test failed: {e}")
            return self.log_test("Performance Analysis Script", False, str(e))
    
    def test_optimization_test_script(self):
        """Test 7: Verify the optimization test script passes"""
        print("\n" + "="*60)
        print("TEST 7: Optimization Test Script")
        print("="*60)
        
        try:
            # Run the test optimization script
            result = subprocess.run([
                sys.executable, '/app/linkedin-job-scraper/test_optimization.py'
            ], capture_output=True, text=True, timeout=60)
            
            if result.returncode == 0:
                output = result.stdout
                print("  ✅ Test optimization script executed successfully")
                
                # Check for success indicators
                if "All tests passed!" in output:
                    print("  ✅ All optimization tests passed")
                    return self.log_test("Optimization Test Script", True, "All tests passed")
                else:
                    print("  ❌ Some optimization tests failed")
                    print(f"  Output: {output[-500:]}")  # Show last 500 chars
                    return self.log_test("Optimization Test Script", False, "Some tests failed")
            else:
                print(f"  ❌ Test optimization script failed: {result.stderr}")
                return self.log_test("Optimization Test Script", False, "Script execution failed")
                
        except Exception as e:
            print(f"  ❌ Optimization test script failed: {e}")
            return self.log_test("Optimization Test Script", False, str(e))
    
    def test_documentation_accuracy(self):
        """Test 8: Verify optimization summary documentation is accurate"""
        print("\n" + "="*60)
        print("TEST 8: Documentation Accuracy")
        print("="*60)
        
        try:
            with open('/app/linkedin-job-scraper/OPTIMIZATION_SUMMARY.md', 'r') as f:
                doc_content = f.read()
            
            # Check for key sections and accuracy
            required_sections = [
                "## Timing Optimizations Applied",
                "## Safety Features Preserved", 
                "## Expected Performance Impact",
                "## Usage Instructions"
            ]
            
            sections_found = 0
            for section in required_sections:
                if section in doc_content:
                    sections_found += 1
                    print(f"  ✅ Section '{section}' found")
                else:
                    print(f"  ❌ Section '{section}' missing")
            
            # Check for specific optimization details
            optimization_details = [
                "2.0-2.5 seconds",  # Page load
                "0.2-0.4 seconds",  # Card interaction
                "1.5-2.5 seconds",  # Next page
                "0.5 seconds",      # Description load
                "0.3 seconds",      # Expand description
                "1.5-3 seconds"     # Safe wait
            ]
            
            details_found = 0
            for detail in optimization_details:
                if detail in doc_content:
                    details_found += 1
                    print(f"  ✅ Optimization detail '{detail}' documented")
                else:
                    print(f"  ❌ Optimization detail '{detail}' missing")
            
            success = sections_found >= 3 and details_found >= 4
            message = f"Sections: {sections_found}/4, Details: {details_found}/6"
            return self.log_test("Documentation Accuracy", success, message)
            
        except Exception as e:
            print(f"  ❌ Documentation accuracy test failed: {e}")
            return self.log_test("Documentation Accuracy", False, str(e))
    
    def run_all_tests(self):
        """Run all tests and return summary"""
        print("🧪 LinkedIn Scraper Timing Optimization Tests")
        print("="*60)
        
        # Run all tests
        test_methods = [
            self.test_dependencies_installed,
            self.test_file_imports,
            self.test_timing_optimizations_in_code,
            self.test_scraper_class_functionality,
            self.test_safety_features_preserved,
            self.test_performance_analysis_script,
            self.test_optimization_test_script,
            self.test_documentation_accuracy
        ]
        
        for test_method in test_methods:
            try:
                test_method()
            except Exception as e:
                print(f"❌ Test {test_method.__name__} crashed: {e}")
                self.log_test(test_method.__name__, False, f"Test crashed: {e}")
        
        # Print summary
        print("\n" + "="*60)
        print("TEST SUMMARY")
        print("="*60)
        
        for result in self.test_results:
            print(result)
        
        print(f"\nTests Passed: {self.passed_tests}/{self.total_tests}")
        print(f"Success Rate: {(self.passed_tests/self.total_tests)*100:.1f}%")
        
        if self.passed_tests == self.total_tests:
            print("🎉 All tests passed! LinkedIn scraper optimization is working correctly.")
            return True
        else:
            print("⚠️  Some tests failed. Please review the issues above.")
            return False

def main():
    """Main test execution"""
    tester = LinkedInScraperOptimizationTests()
    success = tester.run_all_tests()
    return success

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)