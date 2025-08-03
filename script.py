"""
Python Portfolio Backend Script
Handles form submissions and serves the portfolio website
"""

from http.server import HTTPServer, SimpleHTTPRequestHandler
import urllib.parse
import json
import os
from datetime import datetime

class PortfolioHandler(SimpleHTTPRequestHandler):
    """Custom handler for portfolio website"""
    
    def do_GET(self):
        """Handle GET requests"""
        if self.path == '/':
            self.path = '/index.html'
        return SimpleHTTPRequestHandler.do_GET(self)
    
    def do_POST(self):
        """Handle POST requests (form submissions)"""
        if self.path == '/submit-contact':
            self.handle_contact_form()
        else:
            self.send_error(404)
    
    def handle_contact_form(self):
        """Process contact form submission"""
        try:
            # Get form data
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            form_data = urllib.parse.parse_qs(post_data.decode('utf-8'))
            
            # Extract form fields
            name = form_data.get('name', [''])[0]
            email = form_data.get('email', [''])[0]
            message = form_data.get('message', [''])[0]
            
            # Save to file (you could also send email, save to database, etc.)
            self.save_contact_submission(name, email, message)
            
            # Send success response
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            
            # Simple success page
            success_html = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <title>Message Sent</title>
                <style>
                    body {{ font-family: Arial, sans-serif; text-align: center; padding: 50px; }}
                    .success {{ color: #27ae60; }}
                </style>
            </head>
            <body>
                <h1 class="success">Thank you, {name}!</h1>
                <p>Your message has been received. I'll get back to you soon!</p>
                <a href="/">← Back to Portfolio</a>
            </body>
            </html>
            """
            self.wfile.write(success_html.encode())
            
        except Exception as e:
            self.send_error(500, f"Server Error: {str(e)}")
    
    def save_contact_submission(self, name, email, message):
        """Save contact form submission to a file"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Create contacts directory if it doesn't exist
        if not os.path.exists('contacts'):
            os.makedirs('contacts')
        
        # Save to JSON file
        submission = {
            'timestamp': timestamp,
            'name': name,
            'email': email,
            'message': message
        }
        
        filename = f"contacts/contact_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, 'w') as f:
            json.dump(submission, f, indent=2)
        
        print(f"Contact form submission saved: {filename}")
        print(f"From: {name} ({email})")
        print(f"Message: {message}")

def start_server(port=8000):
    """Start the portfolio web server"""
    server_address = ('localhost', port)
    httpd = HTTPServer(server_address, PortfolioHandler)
    
    print(f"Portfolio server starting on http://localhost:{port}")
    print("Press Ctrl+C to stop the server")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        httpd.server_close()

def generate_portfolio_stats():
    """Generate some stats for the portfolio"""
    stats = {
        'projects_completed': 5,
        'lines_of_code': 1500,
        'technologies': ['Python', 'HTML', 'CSS'],
        'experience_months': 12
    }
    
    return stats

def main():
    """Main function"""
    print("Josephine's Portfolio Management System")
    print("=====================================")
    
    while True:
        print("\nOptions:")
        print("1. Start web server")
        print("2. View portfolio stats")
        print("3. Check contact submissions")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == '1':
            start_server()
        elif choice == '2':
            stats = generate_portfolio_stats()
            print("\nPortfolio Statistics:")
            for key, value in stats.items():
                print(f"  {key.replace('_', ' ').title()}: {value}")
        elif choice == '3':
            check_contact_submissions()
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

def check_contact_submissions():
    """Check and display contact form submissions"""
    if not os.path.exists('contacts'):
        print("No contact submissions found.")
        return
    
    contact_files = [f for f in os.listdir('contacts') if f.endswith('.json')]
    
    if not contact_files:
        print("No contact submissions found.")
        return
    
    print(f"\nFound {len(contact_files)} contact submission(s):")
    print("-" * 50)
    
    for filename in sorted(contact_files):
        with open(f'contacts/{filename}', 'r') as f:
            submission = json.load(f)
        
        print(f"Date: {submission['timestamp']}")
        print(f"Name: {submission['name']}")
        print(f"Email: {submission['email']}")
        print(f"Message: {submission['message'][:100]}{'...' if len(submission['message']) > 100 else ''}")
        print("-" * 50)

if __name__ == "__main__":
    main()