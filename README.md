# LLM-Assisted BDD Functional Testing Framework

## Overview

This project implements an **LLM-assisted Behavior-Driven Development (BDD) functional testing framework** that automatically converts plain-English business requirements into executable BDD test scenarios and runs them against a sample web application.

The framework integrates **Large Language Models (LLMs)** with **BDD (Gherkin + Behave)** and **browser automation (Playwright)**, while enforcing validation and approval gates to ensure safe and controlled execution of AI-generated tests.

## Problem Statement

Manual creation of BDD test scenarios from business requirements is time-consuming, repetitive, and error-prone. In addition, directly executing AI-generated test scenarios without proper validation or approval can be unsafe.

This project addresses these challenges by providing a structured pipeline where:
- Business requirements are interpreted by an LLM
- BDD scenarios are generated automatically
- Only validated and approved scenarios are executed
- Automation is restricted to safe, happy-path flows

## Features

- 🤖 **AI-Powered Scenario Generation**: Convert natural language requirements to BDD scenarios using LLMs
- ✅ **Scenario Validation**: Ensure generated scenarios use only approved actions
- 🎯 **Happy Path Filtering**: Automatically select safe, positive test scenarios
- 🔒 **Approval Workflow**: Require manual approval before test execution
- 🌐 **Browser Automation**: Real browser-based testing using Playwright
- 📊 **Structured Logging**: Comprehensive logging throughout the pipeline

## Input

Plain-English business requirements provided by the user.

**Example:**
```
"A user should be able to log in successfully and see the dashboard."
```

## Output

- Generated Gherkin `.feature` files
- Automated BDD test execution results
- Real browser-based functional testing
- Validation and approval logs

## System Architecture

The system is designed using modular components:

- **LLM Module**: Generates BDD scenarios from natural language requirements
- **Validation Module**: Ensures generated scenarios follow safe and supported actions
- **Approval Module**: Requires manual approval before automation
- **Execution Module**: Executes approved scenarios using Behave
- **Automation Layer**: Uses Playwright to perform real browser-based testing

## Workflow

1. User provides a plain-English business requirement
2. The LLM generates a BDD scenario in Gherkin format
3. The scenario is validated for correctness and safety
4. Only happy-path scenarios are selected
5. The scenario is saved as a `.feature` file
6. Manual approval is recorded
7. Behave executes the approved scenario
8. Playwright launches a real browser to run the test
9. Browser closes and execution completes successfully

## Technologies Used

- **Python 3.8+**
- **OpenAI GPT-4** (Large Language Model)
- **Gherkin / BDD** (Behavior-Driven Development)
- **Behave** (Python BDD framework)
- **Playwright** (Browser automation)
- **PyYAML** (Configuration management)

## Project Structure

```
llm-bdd-testing/
│
├── app/
│   ├── __init__.py
│   ├── approval/
│   │   ├── __init__.py
│   │   └── approval_manager.py
│   ├── execution/
│   │   ├── __init__.py
│   │   ├── executor.py
│   │   └── happy_path_filter.py
│   ├── features/
│   │   ├── login.feature
│   │   └── steps/
│   │       └── login_steps.py
│   ├── llm/
│   │   ├── __init__.py
│   │   ├── prompt_templates.py
│   │   └── scenario_generator.py
│   ├── reports/
│   ├── utils/
│   │   ├── __init__.py
│   │   └── logger.py
│   └── validation/
│       ├── __init__.py
│       ├── action_whitelist.py
│       └── scenario_validator.py
│
├── main.py
├── requirements.txt
├── README.md
└── .env
```

## Installation

### Prerequisites

- Python 3.8 or higher
- OpenAI API key
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/llm-bdd-testing.git
cd llm-bdd-testing
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Playwright Browsers

```bash
playwright install
```

### 5. Set Up Environment Variables

Create a `.env` file in the root directory:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

## Usage

### Running the Framework

```bash
python main.py "A user should be able to log in successfully and see the dashboard."
```

### Command Line Options

- `requirement`: Business requirement to generate BDD scenarios for (required)
- `--approver`: Name of the approver (default: auto)
- `--skip-execution`: Skip test execution
- `--skip-approval`: Skip approval workflow

### Examples

```bash
# Basic usage
python main.py "User login functionality"

# Skip execution for review only
python main.py "User registration" --skip-execution

# Custom approver
python main.py "Password reset" --approver "John Doe"
```

## Expected Output

When you run the framework, you should see:

1. **LLM generates a happy-path BDD scenario**
2. **Scenario validation passes**
3. **Feature file is created automatically**
4. **Approved scenario is executed**
5. **Browser opens and closes successfully**
6. **All scenarios pass without errors**

## Key Highlights

- 🤖 **AI-assisted test scenario generation**
- ✅ **Safe automation with validation and approval gates**
- 🎯 **Robust handling of natural language variations**
- 📋 **Industry-aligned BDD and automation practices**
- 🌐 **End-to-end functional testing using a real browser**

## Configuration

### Action Whitelist

The framework only allows specific actions to ensure safe execution:

- `login`
- `submit`
- `approve`
- `open`

### LLM Configuration

Modify `app/llm/prompt_templates.py` to customize:
- Prompt templates
- Scenario generation rules
- Action restrictions

## Troubleshooting

### Common Issues

1. **OpenAI API Key Error**
   - Ensure your `.env` file contains a valid `OPENAI_API_KEY`

2. **Playwright Browser Not Found**
   - Run `playwright install` to install browser binaries

3. **Import Errors**
   - Ensure you're running from the project root directory
   - Activate your virtual environment

4. **Scenario Validation Failures**
   - Check that generated scenarios use only whitelisted actions
   - Review the action whitelist in `app/validation/action_whitelist.py`

## Future Enhancements

- 🔄 Support for negative-path automation
- 🚀 CI/CD pipeline integration
- 📄 Multi-page and multi-feature testing
- 📊 Advanced test reporting and dashboards
- 🎛️ Web-based UI for scenario management

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

**Thipirishetty Dhan Raj**

---

*This project demonstrates a safe and structured approach to integrating Large Language Models into functional test automation. By combining LLM-generated BDD scenarios with validation, approval, and controlled execution, the framework reduces manual effort while maintaining reliability and execution safety.*