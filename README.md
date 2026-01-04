# Aravind's Tech Blog 🚀

A modern, responsive tech blog built with Flask and Bootstrap, featuring dynamic content from the Dev.to API.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.2-purple.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

- **Dynamic Content**: Fetches latest tech articles from Dev.to API
- **Topic Filtering**: Filter posts by category (AI/ML, Azure, Python, DevOps, JavaScript, Cloud)
- **Responsive Design**: Beautiful Bootstrap 5 theme that works on all devices
- **Reading Time**: Shows estimated reading time for each article
- **Reaction Counts**: Displays community engagement metrics
- **External Links**: Direct links to full articles on Dev.to
- **Fallback Content**: Graceful degradation if API is unavailable
- **Smart Caching**: 5-minute cache to optimize API usage

## 🛠️ Tech Stack

- **Backend**: Python, Flask
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **API**: Dev.to Public API
- **Icons**: Font Awesome 6

## 📁 Project Structure

```
Day59-upgraded-blog-end/
├── main.py                 # Flask application & API integration
├── requirements.txt        # Python dependencies
├── README.md
├── static/
│   ├── css/
│   │   └── styles.css     # Custom styles
│   ├── js/
│   │   └── scripts.js     # JavaScript functionality
│   └── assets/
│       └── favicon.ico
└── templates/
    ├── header.html        # Navigation & head section
    ├── footer.html        # Footer with social links
    ├── index.html         # Home page with post listings
    ├── post.html          # Individual post view
    ├── about.html         # About page
    └── contact.html       # Contact page
```

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/arvie993/Blogs_w_Bootstrap.git
   cd Blogs_w_Bootstrap
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python main.py
   ```

5. **Open your browser**
   Navigate to `http://127.0.0.1:5001`

## 📝 Configuration

The blog fetches articles from the following Dev.to tags:
- `python`
- `azure`
- `machinelearning`
- `devops`
- `javascript`

You can modify the `TOPIC_TAGS` dictionary in `main.py` to customize the topics.

## 🎨 Customization

### Change Blog Owner Info

Update your information in the following template files:
- `templates/header.html` - Site title and navigation
- `templates/footer.html` - Social media links and copyright
- `templates/about.html` - About page content
- `templates/contact.html` - Contact information

### Modify Topics

Edit the `TOPIC_TAGS` and `TOPIC_IMAGES` dictionaries in `main.py` to change available topics and their default images.

## 📸 Screenshots

### Home Page
The home page displays a grid of blog posts with topic filtering.

### Post View
Individual posts show the full content with links to the original article.

## 🤝 Contributing

Contributions are welcome! Feel free to:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 👤 Author

**Aravind Sridharan**

- LinkedIn: [@aravinds93](https://www.linkedin.com/in/aravinds93/)
- GitHub: [@arvie993](https://github.com/arvie993)

## 🙏 Acknowledgments

- [Start Bootstrap](https://startbootstrap.com/) - Clean Blog theme
- [Dev.to](https://dev.to/) - Public API for blog content
- [Unsplash](https://unsplash.com/) - Beautiful stock images
- [Font Awesome](https://fontawesome.com/) - Icons

---

Made with ❤️ and Python
