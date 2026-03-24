## 📌 Web Accessibility Checker

The **Web Accessibility Checker** is a full-stack web application built using Django that helps evaluate the accessibility of websites. It analyzes a given URL using the WebAIM WAVE API and provides detailed insights into accessibility issues, ensuring websites are usable for people with disabilities.

This tool is designed to support developers, designers, and testers in building more inclusive and standards-compliant web applications.

---

## 🚀 Features

* 🔍 **URL-based Analysis**
  Users can enter any website URL to perform an accessibility scan.

* ⚠️ **Error & Warning Detection**
  Identifies accessibility errors and warnings such as missing alt text, low contrast, and structural issues.

* 📊 **Accessibility Score**
  Generates a score out of 100 to quickly understand overall accessibility performance.

* 📈 **Data Visualization**
  Displays results using charts and graphs for better interpretation.

* 🕘 **History Tracking**
  Stores previously checked URLs and their results for future reference.

* 🌐 **Live Deployment**
  Fully deployed and accessible online for real-time usage.

---

## 🛠️ Tech Stack

| Layer      | Technology            |
| ---------- | --------------------- |
| Backend    | Django (Python)       |
| Frontend   | HTML, CSS, JavaScript |
| API        | WebAIM WAVE API       |
| Database   | SQLite                |
| Deployment | Render                |

---

## ⚙️ How It Works

1. User enters a website URL
2. The application sends a request to the WebAIM WAVE API
3. The API analyzes the webpage for accessibility issues
4. The response is processed and displayed as:

   * Errors and warnings
   * Accessibility score
   * Visual charts

---

## 🌐 Live Demo

👉 https://web-accessibility-checker-rhs0.onrender.com

---

## 📂 Installation & Setup

Follow these steps to run the project locally:

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/web-accessibility-checker.git

# Navigate into the project directory
cd web-accessibility-checker

# Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Apply migrations
python manage.py migrate

# Run the development server
python manage.py runserver
```

---

## 📁 Project Structure

```
web_accessibility_project/
│
├── accessibility/        # Main app (views, models, APIs)
├── templates/            # HTML templates
├── static/               # CSS, JS, images
├── db.sqlite3            # Database
├── manage.py             # Django entry point
└── requirements.txt      # Dependencies
```

---

## 🎯 Use Cases

* Developers checking website accessibility
* UI/UX designers improving inclusivity
* Students learning web accessibility
* QA testers validating compliance

---

## ⚠️ Limitations

* Depends on external API response
* Free hosting may cause slow initial load
* Basic scoring logic (can be enhanced)

---

## 🔮 Future Enhancements

* 🔐 User authentication system
* 📄 Export reports (PDF/CSV)
* 🌍 Multi-language support
* ⚡ Performance optimization
* 🎨 Enhanced UI/UX design

---

## 🤝 Contributing

Contributions are welcome!
Feel free to fork this repository and submit pull requests.

---

## 📜 License

This project is for educational and demonstration purposes.

---

## 💡 Acknowledgements

* WebAIM WAVE API for accessibility analysis
* Django documentation and community

