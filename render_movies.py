from bs4 import BeautifulSoup as bs
from urllib.request import urlopen, Request
from jinja2 import Environment, FileSystemLoader
import time

# Scraping function
def scrape_movies():
    movie_url = "https://hdhub4u.florist/?utm=mn&t=6"  # Define here
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    req = Request(
        movie_url,
        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                              "AppleWebKit/537.36 (KHTML, like Gecko) "
                              "Chrome/120.0.0.0 Safari/537.36"}
    )

    response = urlopen(req)
    data = response.read().decode("utf-8")
    movie_html = bs(data, "html.parser")
    big_box = movie_html.find_all("li", {"class": "thumb col-md-2 col-sm-4 col-xs-6"})
    
    movies = []
    for i in big_box:
        movie_data = {
            'a': {'href': i.a['href']},
            'img': {'src': i.img['src']},
            'p': {'text': i.p.text},
            'details': i.get_text(strip=True).replace(i.p.text, '').strip() or 'No details available'  # Extract details if any
        }
        movies.append(movie_data)
    return movies

# Render function
def render_html(movies):
    env = Environment(loader=FileSystemLoader('.'))  # Current directory
    template = env.get_template('template.html')
    
    output = template.render(movies=movies)
    
    with open('output.html', 'w', encoding='utf-8') as f:
        f.write(output)
    
    print("Data rendered successfully! Check 'output.html' to see the result.")

# Main execution
if __name__ == "__main__":
    movie_url = "https://hdhub4u.florist/?utm=mn&t=6"  # Define globally
    print(f"Scraping {movie_url} for educational purposes... (Time: {time.strftime('%I:%M %p IST, %b %d, %Y')})")
    movies_data = scrape_movies()
    render_html(movies_data)