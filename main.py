from flask import Flask, render_template, request
import requests
from datetime import datetime

app = Flask(__name__)

# Topic to Dev.to tag mapping
TOPIC_TAGS = {
    "AI/ML": "machinelearning",
    "Azure": "azure",
    "Python": "python",
    "DevOps": "devops",
    "JavaScript": "javascript",
    "Cloud": "cloud",
    "Travel": "travel",
    "Lifestyle": "lifestyle",
    "Productivity": "productivity"
}

# Default images for topics
TOPIC_IMAGES = {
    "AI/ML": "/static/assets/img/post-bg.jpg",
    "Azure": "/static/assets/img/post-bg.jpg",
    "Python": "/static/assets/img/post-bg.jpg",
    "DevOps": "/static/assets/img/post-bg.jpg",
    "JavaScript": "/static/assets/img/post-bg.jpg",
    "Cloud": "/static/assets/img/post-bg.jpg",
    "Travel": "/static/assets/img/post-bg.jpg",
    "Lifestyle": "/static/assets/img/post-bg.jpg",
    "Productivity": "/static/assets/img/post-bg.jpg",
    "default": "/static/assets/img/post-bg.jpg"
}

def get_topic_from_tags(tags):
    """Map Dev.to tags to our topics"""
    tag_to_topic = {v: k for k, v in TOPIC_TAGS.items()}
    for tag in tags:
        if tag in tag_to_topic:
            return tag_to_topic[tag]
    # Default mappings for common tags
    if "ai" in tags or "artificialintelligence" in tags or "openai" in tags:
        return "AI/ML"
    if "aws" in tags or "gcp" in tags or "cloud" in tags:
        return "Cloud"
    if "docker" in tags or "kubernetes" in tags or "cicd" in tags:
        return "DevOps"
    if "travel" in tags or "vacation" in tags or "adventure" in tags:
        return "Travel"
    if "lifestyle" in tags or "life" in tags or "health" in tags or "fitness" in tags or "wellness" in tags:
        return "Lifestyle"
    if "productivity" in tags or "career" in tags or "tips" in tags or "motivation" in tags:
        return "Productivity"
    return "Python"  # Default topic

def fetch_posts_from_api():
    """Fetch blog posts from Dev.to API"""
    try:
        # Fetch top articles from multiple tags
        all_articles = []
        tags_to_fetch = ["python", "azure", "machinelearning", "devops", "javascript", "travel", "lifestyle", "productivity"]
        
        for tag in tags_to_fetch:
            response = requests.get(
                f"https://dev.to/api/articles?tag={tag}&per_page=5&top=7",
                timeout=10
            )
            if response.status_code == 200:
                all_articles.extend(response.json())
        
        # Remove duplicates based on id and filter non-English posts
        seen_ids = set()
        unique_articles = []
        for article in all_articles:
            # Only include English posts (language is None or empty for English on Dev.to)
            lang = article.get("language", "en") or "en"
            if article["id"] not in seen_ids and lang.lower() in ["en", "english", ""]:
                seen_ids.add(article["id"])
                unique_articles.append(article)
        
        # Sort by published date and take top 12
        unique_articles.sort(key=lambda x: x.get("published_at", ""), reverse=True)
        unique_articles = unique_articles[:12]
        
        # Transform to our format
        posts = []
        for idx, article in enumerate(unique_articles, 1):
            tags = article.get("tag_list", [])
            topic = get_topic_from_tags(tags)
            
            # Parse date
            pub_date = article.get("published_at", "")
            if pub_date:
                try:
                    dt = datetime.fromisoformat(pub_date.replace("Z", "+00:00"))
                    formatted_date = dt.strftime("%B %d, %Y")
                except:
                    formatted_date = pub_date[:10]
            else:
                formatted_date = "Recently"
            
            posts.append({
                "id": idx,
                "title": article.get("title", "Untitled"),
                "subtitle": article.get("description", "")[:150] + "..." if len(article.get("description", "")) > 150 else article.get("description", ""),
                "author": article.get("user", {}).get("name", "Unknown"),
                "date": formatted_date,
                "topic": topic,
                "body": article.get("description", "") + "\n\n" + f"Read the full article on Dev.to: {article.get('url', '')}",
                "image_url": article.get("cover_image") or article.get("social_image") or TOPIC_IMAGES.get(topic, TOPIC_IMAGES["default"]),
                "external_url": article.get("url", ""),
                "reading_time": article.get("reading_time_minutes", 5),
                "reactions": article.get("public_reactions_count", 0)
            })
        
        return posts
    except Exception as e:
        print(f"Error fetching from API: {e}")
        return get_fallback_posts()

def get_fallback_posts():
    """Fallback posts if API fails"""
    return [
    {
        "id": 2,
        "title": "Building AI Agents with Python",
        "subtitle": "From simple chatbots to autonomous agents using modern frameworks",
        "author": "Arjun Sridharan",
        "date": "January 3, 2026",
        "topic": "AI/ML",
        "body": """AI agents are revolutionizing how we build intelligent applications. Unlike traditional chatbots, agents can reason, plan, and execute multi-step tasks autonomously.

Modern agent frameworks provide:
- **Tool Integration**: Connect agents to APIs, databases, and external services
- **Memory Systems**: Short-term and long-term memory for contextual conversations
- **Planning Capabilities**: Break down complex tasks into manageable steps
- **Multi-Agent Orchestration**: Coordinate multiple specialized agents

Best practices for agent development:
1. Start with clear task definitions and boundaries
2. Implement robust error handling and fallbacks
3. Use structured outputs for reliable tool calling
4. Add observability and tracing for debugging
5. Test with diverse scenarios and edge cases

Popular frameworks include LangChain, Semantic Kernel, and the OpenAI Agents SDK. Each offers unique strengths for different use cases.""",
        "image_url": "https://images.unsplash.com/photo-1677442136019-21780ecad995?ixlib=rb-1.2.1&auto=format&fit=crop&w=1352&q=80"
    },
    {
        "id": 3,
        "title": "Flask Web Development Best Practices",
        "subtitle": "Building scalable and maintainable Python web applications",
        "author": "Arjun Sridharan",
        "date": "January 2, 2026",
        "topic": "Python",
        "body": """Flask is a lightweight WSGI web application framework that gives you the flexibility to build web applications your way. Here are best practices I've learned over the years.

**Project Structure**:
Organize your Flask app with blueprints for modularity. Separate concerns: routes, models, services, and templates should have their own directories.

**Configuration Management**:
Use environment variables for sensitive data. Create separate config classes for development, testing, and production environments.

**Database Integration**:
SQLAlchemy is the go-to ORM for Flask. Use Flask-Migrate for database migrations and always version control your schema changes.

**Security Essentials**:
- Enable CSRF protection with Flask-WTF
- Use secure session cookies
- Sanitize all user inputs
- Implement rate limiting for APIs

**Performance Tips**:
- Use caching with Flask-Caching
- Implement connection pooling for databases
- Serve static files through a CDN in production
- Use async views with Flask 2.0+ for I/O-bound operations""",
        "image_url": "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?ixlib=rb-1.2.1&auto=format&fit=crop&w=1350&q=80"
    },
    {
        "id": 4,
        "title": "Introduction to Vector Databases",
        "subtitle": "Powering semantic search and RAG applications",
        "author": "Arjun Sridharan",
        "date": "December 28, 2025",
        "topic": "AI/ML",
        "body": """Vector databases have become essential infrastructure for modern AI applications, enabling semantic search, recommendation systems, and Retrieval-Augmented Generation (RAG).

**What are Vector Embeddings?**
Embeddings are numerical representations of data (text, images, audio) that capture semantic meaning. Similar items have similar vector representations.

**Key Concepts**:
- **Dimensionality**: Modern embeddings typically have 768-1536 dimensions
- **Similarity Metrics**: Cosine similarity, Euclidean distance, dot product
- **Indexing Algorithms**: HNSW, IVF, and others optimize search performance

**Popular Vector Database Options**:
1. Azure Cosmos DB with Vector Search - Great for existing Azure workloads
2. Pinecone - Fully managed, easy to start
3. Weaviate - Open source with rich features
4. Qdrant - High performance, Rust-based

**RAG Architecture**:
Combine vector search with LLMs: embed your documents, store vectors, retrieve relevant context at query time, and augment your prompts with this context for accurate, grounded responses.""",
        "image_url": "https://images.unsplash.com/photo-1558494949-ef010cbdcc31?ixlib=rb-1.2.1&auto=format&fit=crop&w=1350&q=80"
    },
    {
        "id": 5,
        "title": "Mastering Git Workflows",
        "subtitle": "Collaborative development strategies for modern teams",
        "author": "Arjun Sridharan",
        "date": "December 25, 2025",
        "topic": "DevOps",
        "body": """Effective Git workflows are crucial for team productivity and code quality. Here's a guide to the most popular strategies.

**Git Flow**:
Best for projects with scheduled releases. Uses feature, develop, release, and hotfix branches. Provides clear separation but can be complex for small teams.

**GitHub Flow**:
Simpler alternative - everything branches from main, and pull requests are the unit of work. Great for continuous deployment.

**Trunk-Based Development**:
Developers work in short-lived branches or directly on trunk. Requires excellent CI/CD and feature flags. Used by high-performing teams at Google, Facebook.

**Best Practices**:
- Write meaningful commit messages (use conventional commits)
- Keep PRs small and focused
- Review code promptly
- Use branch protection rules
- Automate testing in CI pipelines
- Squash commits when merging for cleaner history

**Advanced Tips**:
- Use git bisect to find bugs
- Master interactive rebase for commit cleanup
- Set up pre-commit hooks for linting
- Use git worktrees for parallel development""",
        "image_url": "https://images.unsplash.com/photo-1556075798-4825dfaaf498?ixlib=rb-1.2.1&auto=format&fit=crop&w=1350&q=80"
    },
    {
        "id": 6,
        "title": "Azure Functions: Serverless Computing",
        "subtitle": "Build event-driven applications without managing infrastructure",
        "author": "Arjun Sridharan",
        "date": "December 20, 2025",
        "topic": "Azure",
        "body": """Azure Functions lets you run code without provisioning or managing servers. Pay only for the compute time you consume.

**Trigger Types**:
- HTTP triggers for REST APIs
- Timer triggers for scheduled jobs
- Queue triggers for async processing
- Blob triggers for file processing
- Cosmos DB triggers for change feed processing
- Event Hub triggers for streaming data

**Development Options**:
Write functions in C#, JavaScript, Python, Java, or PowerShell. Use VS Code with the Azure Functions extension for the best development experience.

**Durable Functions**:
Extend Azure Functions for stateful workflows:
- Function chaining
- Fan-out/fan-in patterns
- Async HTTP APIs
- Human interaction workflows

**Best Practices**:
1. Keep functions small and focused
2. Use dependency injection
3. Implement proper error handling
4. Configure appropriate timeout values
5. Use Application Insights for monitoring
6. Secure functions with Azure AD or function keys""",
        "image_url": "https://images.unsplash.com/photo-1667372393119-3d4c48d07fc9?ixlib=rb-1.2.1&auto=format&fit=crop&w=1350&q=80"
    },
    {
        "id": 7,
        "title": "Python Type Hints Deep Dive",
        "subtitle": "Write safer, more maintainable Python code",
        "author": "Arjun Sridharan",
        "date": "December 15, 2025",
        "topic": "Python",
        "body": """Type hints transform Python development by catching bugs early and improving code documentation. Here's how to use them effectively.

**Basic Type Hints**:
```python
def greet(name: str) -> str:
    return f"Hello, {name}!"

age: int = 25
scores: list[float] = [95.5, 87.0, 92.3]
```

**Advanced Types**:
- `Optional[T]` for nullable values
- `Union[A, B]` for multiple types
- `TypeVar` for generics
- `Protocol` for structural subtyping
- `Literal` for specific values

**Tools**:
- **mypy**: The standard type checker
- **Pylance**: VS Code's powerful language server
- **pyright**: Fast type checker from Microsoft

**Best Practices**:
1. Start with function signatures
2. Use strict mode in type checkers
3. Create type aliases for complex types
4. Don't over-annotate - trust inference
5. Use `typing.TYPE_CHECKING` for import cycles

Type hints don't affect runtime but dramatically improve developer experience and code quality.""",
        "image_url": "https://images.unsplash.com/photo-1515879218367-8466d910aaa4?ixlib=rb-1.2.1&auto=format&fit=crop&w=1350&q=80"
    },
    {
        "id": 8,
        "title": "Kubernetes for Developers",
        "subtitle": "Container orchestration fundamentals you need to know",
        "author": "Arjun Sridharan",
        "date": "December 10, 2025",
        "topic": "DevOps",
        "body": """Kubernetes (K8s) has become the standard for container orchestration. Here's what developers need to know.

**Core Concepts**:
- **Pods**: Smallest deployable units, one or more containers
- **Deployments**: Manage pod replicas and updates
- **Services**: Expose pods with stable networking
- **ConfigMaps/Secrets**: External configuration
- **Namespaces**: Logical cluster partitioning

**Essential Commands**:
```bash
kubectl get pods
kubectl describe pod <name>
kubectl logs <pod-name>
kubectl exec -it <pod> -- /bin/bash
kubectl apply -f deployment.yaml
```

**Development Workflow**:
1. Containerize your application with Docker
2. Write Kubernetes manifests (or use Helm charts)
3. Test locally with minikube or kind
4. Deploy to AKS, EKS, or GKE

**Azure Kubernetes Service (AKS)**:
Microsoft's managed Kubernetes offering handles control plane management, upgrades, and scaling. Integrates seamlessly with Azure DevOps, Container Registry, and monitoring tools.

**Tips**:
- Use resource limits to prevent noisy neighbors
- Implement health checks (liveness/readiness probes)
- Set up horizontal pod autoscaling
- Use namespaces for environment separation""",
        "image_url": "https://images.unsplash.com/photo-1605745341112-85968b19335b?ixlib=rb-1.2.1&auto=format&fit=crop&w=1350&q=80"
    },
    {
        "id": 9,
        "title": "Remote Work Travel Guide 2026",
        "subtitle": "Best destinations for digital nomads and remote developers",
        "author": "Arjun Sridharan",
        "date": "January 2, 2026",
        "topic": "Travel",
        "body": """Working remotely has opened up incredible opportunities to explore the world while maintaining your career. Here are the top destinations for 2026.

**Top Digital Nomad Destinations**:

1. **Lisbon, Portugal**
   - Excellent co-working spaces
   - Affordable cost of living
   - Great weather year-round
   - Strong tech community

2. **Bali, Indonesia**
   - Inspiring natural beauty
   - Low cost of living
   - Vibrant nomad community
   - Fast internet in major hubs

3. **Mexico City, Mexico**
   - Rich culture and cuisine
   - Affordable lifestyle
   - Overlap with US time zones
   - Growing startup ecosystem

4. **Barcelona, Spain**
   - World-class architecture
   - Beach and city lifestyle
   - Strong expat community
   - Excellent food scene

**Tips for Working While Traveling**:
- Always have a backup internet solution (mobile hotspot)
- Respect time zone differences for meetings
- Find accommodations with dedicated workspaces
- Join local co-working spaces to network
- Take advantage of shoulder seasons for better rates""",
        "image_url": "https://images.unsplash.com/photo-1488085061387-422e29b40080?ixlib=rb-1.2.1&auto=format&fit=crop&w=1350&q=80"
    },
    {
        "id": 10,
        "title": "Work-Life Balance for Developers",
        "subtitle": "Avoiding burnout while staying productive in tech",
        "author": "Arjun Sridharan",
        "date": "December 30, 2025",
        "topic": "Lifestyle",
        "body": """Burnout is real in the tech industry. Here's how to maintain a healthy work-life balance while excelling in your development career.

**Recognizing Burnout Signs**:
- Constant fatigue despite adequate sleep
- Decreased motivation and creativity
- Cynicism about work and projects
- Difficulty concentrating
- Physical symptoms like headaches

**Prevention Strategies**:

1. **Set Clear Boundaries**
   - Define working hours and stick to them
   - Turn off notifications after hours
   - Create a dedicated workspace

2. **Prioritize Physical Health**
   - Regular exercise (even 20-minute walks help)
   - Ergonomic workspace setup
   - Take regular breaks (Pomodoro technique)
   - Stay hydrated and eat well

3. **Mental Wellness**
   - Practice mindfulness or meditation
   - Pursue hobbies outside of coding
   - Maintain social connections
   - Take real vacations (no laptop!)

4. **Career Sustainability**
   - Learn to say no to extra commitments
   - Delegate when possible
   - Focus on impactful work, not busy work
   - Celebrate wins, big and small

Remember: Your best code comes when you're rested and energized.""",
        "image_url": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?ixlib=rb-1.2.1&auto=format&fit=crop&w=1350&q=80"
    },
    {
        "id": 11,
        "title": "Developer Productivity Hacks",
        "subtitle": "Tools and techniques to 10x your coding efficiency",
        "author": "Arjun Sridharan",
        "date": "December 28, 2025",
        "topic": "Productivity",
        "body": """After years of optimizing my development workflow, here are the productivity techniques that actually work.

**Essential Tools**:

1. **VS Code Extensions**
   - GitHub Copilot for AI-assisted coding
   - GitLens for version control insights
   - Prettier for consistent formatting
   - Thunder Client for API testing

2. **Terminal Enhancements**
   - Oh My Zsh or Starship prompt
   - fzf for fuzzy finding
   - ripgrep for fast searching
   - tmux for session management

3. **Automation**
   - Shell aliases for common commands
   - Git hooks for pre-commit checks
   - Task runners (Make, Just, Task)
   - CI/CD pipelines for everything

**Time Management Techniques**:

- **Time Blocking**: Dedicate 2-4 hour blocks for deep work
- **Pomodoro**: 25-minute focused sprints
- **Eat the Frog**: Tackle hardest tasks first
- **Two-Minute Rule**: Do it now if it takes < 2 min

**Focus Strategies**:
- Disable all non-essential notifications
- Use website blockers during focus time
- Single-task, don't context switch
- Document decisions to avoid revisiting them

**Pro Tip**: Invest time in learning keyboard shortcuts - they compound over time into massive productivity gains.""",
        "image_url": "https://images.unsplash.com/photo-1484480974693-6ca0a78fb36b?ixlib=rb-1.2.1&auto=format&fit=crop&w=1350&q=80"
    },
    {
        "id": 12,
        "title": "Weekend Adventures: Tech-Free Escapes",
        "subtitle": "Disconnecting to recharge your creative batteries",
        "author": "Arjun Sridharan",
        "date": "December 22, 2025",
        "topic": "Travel",
        "body": """Sometimes the best thing you can do for your code is to step away from it completely. Here are perfect weekend getaways for developers.

**Nature Retreats**:

1. **Camping**
   - Zero cell service = zero distractions
   - Fresh air and stargazing
   - Campfire conversations

2. **Hiking**
   - Physical exercise clears the mind
   - Problem-solving happens subconsciously
   - Beautiful scenery inspires creativity

3. **Beach Getaways**
   - Sound of waves is naturally relaxing
   - Vitamin D boosts mood
   - Sand and surf reset perspective

**Activities to Try**:
- Rock climbing (problem-solving in physical form!)
- Kayaking or paddleboarding
- Photography walks
- Cooking classes in new cities
- Local food tours

**Digital Detox Tips**:
- Set an out-of-office message
- Use a basic phone or leave yours behind
- Tell teammates you'll be unreachable
- Resist the urge to "just check" emails
- Bring a physical book instead of a Kindle

**Benefits You'll Notice**:
- Renewed enthusiasm for projects
- Fresh solutions to stuck problems
- Better sleep quality
- Improved relationships
- Creative ideas from new experiences

Your brain needs downtime to consolidate learning and make creative connections. Give it that gift.""",
        "image_url": "https://images.unsplash.com/photo-1501785888041-af3ef285b470?ixlib=rb-1.2.1&auto=format&fit=crop&w=1350&q=80"
    }
]


# Cache for posts to avoid too many API calls
_cached_posts = None
_cache_time = None

def get_posts():
    """Get posts with caching (refresh every 5 minutes)"""
    global _cached_posts, _cache_time
    from datetime import timedelta
    
    now = datetime.now()
    if _cached_posts is None or _cache_time is None or (now - _cache_time) > timedelta(minutes=5):
        _cached_posts = fetch_posts_from_api()
        _cache_time = now
    
    return _cached_posts


# Extract unique topics for filtering
def get_topics(posts):
    return sorted(list(set(post["topic"] for post in posts)))


@app.route('/')
def get_all_posts():
    posts = get_posts()
    topic_filter = request.args.get('topic', None)
    topics = get_topics(posts)
    
    if topic_filter and topic_filter != 'All':
        filtered_posts = [post for post in posts if post["topic"] == topic_filter]
    else:
        filtered_posts = posts
    
    return render_template("index.html", all_posts=filtered_posts, topics=topics, current_topic=topic_filter)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.route("/post/<int:index>")
def show_post(index):
    posts = get_posts()
    requested_post = None
    for blog_post in posts:
        if blog_post["id"] == index:
            requested_post = blog_post
    return render_template("post.html", post=requested_post)


if __name__ == "__main__":
    app.run(debug=True, port=5001)
