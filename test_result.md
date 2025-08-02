#====================================================================================================
# START - Testing Protocol - DO NOT EDIT OR REMOVE THIS SECTION
#====================================================================================================

# THIS SECTION CONTAINS CRITICAL TESTING INSTRUCTIONS FOR BOTH AGENTS
# BOTH MAIN_AGENT AND TESTING_AGENT MUST PRESERVE THIS ENTIRE BLOCK

# Communication Protocol:
# If the `testing_agent` is available, main agent should delegate all testing tasks to it.
#
# You have access to a file called `test_result.md`. This file contains the complete testing state
# and history, and is the primary means of communication between main and the testing agent.
#
# Main and testing agents must follow this exact format to maintain testing data. 
# The testing data must be entered in yaml format Below is the data structure:
# 
## user_problem_statement: {problem_statement}
## backend:
##   - task: "Task name"
##     implemented: true
##     working: true  # or false or "NA"
##     file: "file_path.py"
##     stuck_count: 0
##     priority: "high"  # or "medium" or "low"
##     needs_retesting: false
##     status_history:
##         -working: true  # or false or "NA"
##         -agent: "main"  # or "testing" or "user"
##         -comment: "Detailed comment about status"
##
## frontend:
##   - task: "Task name"
##     implemented: true
##     working: true  # or false or "NA"
##     file: "file_path.js"
##     stuck_count: 0
##     priority: "high"  # or "medium" or "low"
##     needs_retesting: false
##     status_history:
##         -working: true  # or false or "NA"
##         -agent: "main"  # or "testing" or "user"
##         -comment: "Detailed comment about status"
##
## metadata:
##   created_by: "main_agent"
##   version: "1.0"
##   test_sequence: 0
##   run_ui: false
##
## test_plan:
##   current_focus:
##     - "Task name 1"
##     - "Task name 2"
##   stuck_tasks:
##     - "Task name with persistent issues"
##   test_all: false
##   test_priority: "high_first"  # or "sequential" or "stuck_first"
##
## agent_communication:
##     -agent: "main"  # or "testing" or "user"
##     -message: "Communication message between agents"

# Protocol Guidelines for Main agent
#
# 1. Update Test Result File Before Testing:
#    - Main agent must always update the `test_result.md` file before calling the testing agent
#    - Add implementation details to the status_history
#    - Set `needs_retesting` to true for tasks that need testing
#    - Update the `test_plan` section to guide testing priorities
#    - Add a message to `agent_communication` explaining what you've done
#
# 2. Incorporate User Feedback:
#    - When a user provides feedback that something is or isn't working, add this information to the relevant task's status_history
#    - Update the working status based on user feedback
#    - If a user reports an issue with a task that was marked as working, increment the stuck_count
#    - Whenever user reports issue in the app, if we have testing agent and task_result.md file so find the appropriate task for that and append in status_history of that task to contain the user concern and problem as well 
#
# 3. Track Stuck Tasks:
#    - Monitor which tasks have high stuck_count values or where you are fixing same issue again and again, analyze that when you read task_result.md
#    - For persistent issues, use websearch tool to find solutions
#    - Pay special attention to tasks in the stuck_tasks list
#    - When you fix an issue with a stuck task, don't reset the stuck_count until the testing agent confirms it's working
#
# 4. Provide Context to Testing Agent:
#    - When calling the testing agent, provide clear instructions about:
#      - Which tasks need testing (reference the test_plan)
#      - Any authentication details or configuration needed
#      - Specific test scenarios to focus on
#      - Any known issues or edge cases to verify
#
# 5. Call the testing agent with specific instructions referring to test_result.md
#
# IMPORTANT: Main agent must ALWAYS update test_result.md BEFORE calling the testing agent, as it relies on this file to understand what to test next.

#====================================================================================================
# END - Testing Protocol - DO NOT EDIT OR REMOVE THIS SECTION
#====================================================================================================



#====================================================================================================
# Testing Data - Main Agent and testing sub agent both should log testing data below this section
#====================================================================================================

user_problem_statement: "Optimize LinkedIn scraping timing delays to make scraping faster while maintaining safety measures to prevent account bans. Slightly reduce current timings without compromising anti-detection features."

backend:
  - task: "LinkedIn Scraper Timing Optimization"
    implemented: true
    working: true
    file: "/app/linkedin-job-scraper/fast_job_scraper_optimized.py, /app/linkedin-job-scraper/linkedin_utils_optimized.py"
    stuck_count: 0
    priority: "high"
    needs_retesting: false
    status_history:
      - working: true
        agent: "main"
        comment: "Successfully optimized timing delays in LinkedIn scraper. Reduced page load delays from 3s to 2-2.5s, card interaction delays from 0.3-0.6s to 0.2-0.4s, next page delays from 2-3s to 1.5-2.5s, description loading from 0.7s to 0.5s, and expand description from 0.5s to 0.3s. All changes maintain randomization and safety measures."
      - working: true
        agent: "testing"
        comment: "COMPREHENSIVE TESTING COMPLETED - All 8 test categories passed (100% success rate): 1) Dependencies properly installed (selenium, webdriver-manager, pandas, dotenv, openpyxl), 2) Optimized files import without errors, 3) All 6 timing optimizations correctly implemented in code (page load: 2.0-2.5s, card interaction: 0.2-0.4s, next page: 1.5-2.5s, description load: 0.5s, expand desc: 0.3s, safe wait: 1.5-3s), 4) Scraper class functionality verified (all 7 methods present, URL building works), 5) All safety features preserved (anti-detection, randomization, error handling), 6) Performance analysis shows expected 32.2% improvement, 7) Existing test script passes all tests, 8) Documentation is accurate and complete. The optimization is working correctly and safely."

metadata:
  created_by: "main_agent"
  version: "1.0"
  test_sequence: 1
  run_ui: false

test_plan:
  current_focus:
    - "LinkedIn Scraper Timing Optimization"
  stuck_tasks: []
  test_all: false
  test_priority: "high_first"

agent_communication:
  - agent: "main"
    message: "Created optimized versions of LinkedIn scraping files with reduced timing delays. The optimizations include: 1) Page load delays reduced by ~20% (3s → 2-2.5s), 2) Card interaction delays reduced by ~20% (0.3-0.6s → 0.2-0.4s), 3) Next page delays reduced by ~20% (2-3s → 1.5-2.5s), 4) Description loading reduced by ~30% (0.7s → 0.5s), 5) Expand description reduced by ~40% (0.5s → 0.3s). All safety measures including randomization, anti-detection features, and reasonable delays are preserved. Ready for testing to ensure functionality and safety are maintained."
  - agent: "testing"
    message: "TESTING COMPLETED SUCCESSFULLY - Conducted comprehensive testing of LinkedIn scraper timing optimizations with 100% success rate (8/8 tests passed). Verified: all dependencies installed, optimized files import correctly, all 6 timing optimizations properly implemented, scraper class functionality intact, safety features preserved, performance analysis shows expected 32.2% improvement, existing test script passes, and documentation is accurate. The optimization is working correctly and safely. No issues found - ready for production use."