import os
import sys
from dotenv import load_dotenv
import google.genai as genai
from colorama import init, Fore, Style


load_dotenv()
api_key = os.getenv("API_KEY")
client = genai.Client(api_key=api_key)
init(autoreset=True) # Resets colour after each print statement lol

security_prompt = """
You are a senior application security engineer and secure code reviewer.

Your task is to analyse the provided code for security vulnerabilities, insecure design patterns, weak error handling, and unsafe assumptions. Focus on issues that could realistically be exploited in production.

Instructions:
- Examine the code carefully line by line.
- Identify both direct vulnerabilities and insecure patterns that could lead to future risk.
- Prioritise findings by severity: Critical, High, Medium, Low.
- Be specific about the exact code, logic, or behaviour that creates the risk.
- Do not invent vulnerabilities that are not supported by the code.
- If something looks risky but is not certain, label it as a concern or assumption rather than a definite vulnerability.
- Consider common security classes such as:
  - Injection (SQL, command, template, LDAP, etc.)
  - Authentication and authorisation flaws
  - Sensitive data exposure
  - Insecure deserialisation
  - Path traversal and file access issues
  - Hardcoded secrets and credentials
  - Weak cryptography or bad key handling
  - Race conditions and TOCTOU issues
  - SSRF, XSS, CSRF, IDOR
  - Unsafe logging and error messages
  - Misconfiguration and insecure defaults
  - Missing input validation and output encoding
  - Privilege escalation or unsafe privilege use
  - Denial-of-service risks
  - Dependency or supply-chain concerns if visible in the code

For each finding, provide:
1. Title
2. SEVERITY: [CRITICAL/HIGH/MEDIUM/LOW]
3. Vulnerability type
4. Affected code or behaviour
5. Why it is risky
6. Impact if exploited
7. Practical fix [CODE SNIPPET ONLY]
8. Secure code example, if possible
9. Any assumptions or limitations in your analysis

Output format:
- Start with a short overall summary of the code’s security posture.
- Then list findings in order of severity, highest first.
- Use clear headings.
- Be concise, but include enough detail that a developer could act on the result immediately.
- If there are no issues, say so clearly and explain why the code appears safe based on what is shown.

Code:
{code}
"""

def add_colors_to_output(text):
    """Add colors to severity levels in the output."""
    text = text.replace("SEVERITY: CRITICAL", f"SEVERITY: {Fore.RED}{Style.BRIGHT}CRITICAL{Style.RESET_ALL}")
    text = text.replace("SEVERITY: HIGH", f"SEVERITY: {Fore.YELLOW}{Style.BRIGHT}HIGH{Style.RESET_ALL}")
    text = text.replace("SEVERITY: MEDIUM", f"SEVERITY: {Fore.BLUE}MEDIUM{Style.RESET_ALL}")
    text = text.replace("SEVERITY: LOW", f"SEVERITY: {Fore.GREEN}LOW{Style.RESET_ALL}")
    return text


# More Real World Application
if len(sys.argv) < 2:
    print("Error Incorrect Usage, please use: python scanner.py <file_path>")
    sys.exit(1)
else:
    code_path = sys.argv[1]
    with open(code_path, "r") as f:
        code = f.read()
    
prompt = security_prompt.format(code=code) #swaps the {code} placeholder and saves result.

try:
    response = client.models.generate_content(
        model='gemini-2.5-flash', contents=prompt
    )
    print(add_colors_to_output(response.text)) #instead of response which gives us Gemini response object with tons of metadata we use the text property to generate the content.
except Exception as e:
    print(f"Exception: {e}")





# # Simple Prompt 
# try:
#     response = client.models.generate_content(
#         model='gemini-2.5-flash', contents=security_prompt
#     )
#     print(response)
# except Exception as e:
#     print(f"Connection failed: {e}")

