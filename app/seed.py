from .models import Project


PROFILE = {
    'name': 'Hafzan Ahamed',
    'title': 'Software Engineer | AI & Machine Learning Enthusiast',
    'headline': (
        'BSc (Hons) Information Technology undergraduate at SLIIT with hands-on '
        'experience across AI, machine learning, full-stack web development, and '
        'cross-platform product delivery.'
    ),
    'location': 'Colombo, Sri Lanka',
    'email': 'hafzanahamed99@gmail.com',
    'phone': '+94 76 553 5846',
    'github': 'https://github.com/HafzanAhamed',
    'linkedin': 'https://www.linkedin.com/in/hafzan-ahamed-36a415290',
    'availability': 'Available to start immediately for remote or on-site roles.',
    'summary': (
        'Software Engineer with a strong focus on AI, machine learning, and full-stack '
        'development. I build practical, user-focused software using modern web stacks, '
        'database-backed architectures, and intelligent systems while continuously expanding '
        'my depth in data science, cloud tooling, and scalable application delivery.'
    ),
    'education': {
        'institution': 'Sri Lanka Institute of Information Technology (SLIIT)',
        'degree': 'BSc (Hons) in Information Technology',
        'period': '2023 - 2027',
        'relevant_courses': [
            'Software Engineering',
            'Machine Learning',
            'Artificial Intelligence',
            'Cloud Computing',
            'Data Structures',
            'Algorithms',
        ],
        'final_project': (
            'AI-powered recommendation system for educational content based on '
            'user behavior analysis.'
        ),
    },
    'experience': [
        {
            'title': 'Web Developer Intern',
            'company': 'Puram Digital',
            'period': 'Feb 2026 - Present',
            'description': (
                'Develop and enhance responsive web pages, improve usability, and '
                'deliver maintainable frontend work in a collaborative Agile workflow.'
            ),
            'bullets': [
                'Build responsive web pages with modern web technologies and clean UI thinking.',
                'Use TypeScript to improve maintainability and code quality in frontend components.',
                'Track assigned work and collaborate with the team using Jira in an Agile process.',
                'Fix UI issues, improve layouts, and test functionality across screen sizes.',
            ],
            'repository': 'https://github.com/PuramConsultancy/puram-consultancy-website.git',
        }
    ],
    'project_experience': [
        {
            'title': 'Smart Campus Operations Hub',
            'role': 'Full-Stack Developer',
            'type': 'Academic Group Project',
            'description': (
                'Built a web-based smart campus platform to streamline resource booking, '
                'incident reporting, student support workflows, and role-based operations.'
            ),
            'bullets': [
                'Built responsive user and admin interfaces for booking, ticket tracking, notifications, and dashboards.',
                'Implemented API-connected modules for booking approvals, support workflows, and campus check-in verification.',
                'Contributed to a scalable full-stack architecture prepared for analytics and OAuth-based access control.',
            ],
            'technologies': [
                'React',
                'Vite',
                'Java',
                'Spring Boot',
                'MongoDB',
                'Tailwind CSS',
                'Axios',
                'Chart.js',
                'Maven',
                'REST API',
            ],
            'repository': 'https://github.com/HafzanAhamed/smart-campus-group.git',
        },
        {
            'title': 'UniLocate Platform',
            'role': 'Full-Stack Developer',
            'type': 'Academic Group Project',
            'description': (
                'Developed a cross-platform campus assistance application to help students '
                'navigate campus services and location-aware resources more efficiently.'
            ),
            'bullets': [
                'Designed mobile UI flows for campus map navigation, zone selection, and resource discovery.',
                'Implemented lost-and-found workflows with secure in-app chat and status resolution.',
                'Integrated geolocation, notifications, and backend API communication in a modular monorepo architecture.',
            ],
            'technologies': [
                'React Native',
                'Expo',
                'TypeScript',
                'NestJS',
                'Node.js',
                'Flutter',
                'Prisma',
            ],
            'repository': 'https://github.com/iszzyOwijesinghe/UniLocate.git',
        },
    ],
    'contributions': [
        'Active participant in hackathons and open-source contributions.',
        'Quick learner with strong problem-solving ability and a research-driven mindset.',
        'Strong collaboration, leadership, and communication skills across team projects.',
    ],
    'career_goals': (
        'Seeking software engineering, AI/ML, data science, or full-stack opportunities '
        'where I can build scalable products, contribute quickly, and apply intelligent '
        'systems to real user and business problems.'
    ),
    'languages': [
        'Fluent in English',
        'Native in Tamil',
        'Manageable in Sinhala',
    ],
    'soft_skills': [
        'Problem solving',
        'Research-driven learning',
        'Team collaboration',
        'Leadership',
        'Communication',
    ],
    'skills': {
        'programming': ['Python', 'Java', 'C++', 'JavaScript', 'TypeScript', 'SQL', 'MATLAB'],
        'frontend': ['HTML5', 'CSS3', 'React.js', 'Angular', 'React Native', 'Expo', 'Tailwind CSS', 'Bootstrap'],
        'backend': ['Node.js', 'Express.js', 'NestJS', 'Java Spring Boot', 'REST APIs', 'JWT Authentication', 'MVC Architecture'],
        'databases': ['MongoDB', 'PostgreSQL', 'MySQL', 'Redis', 'SQLite'],
        'cloud': ['AWS', 'Azure', 'Google Cloud'],
        'ai_ml': ['TensorFlow', 'Keras', 'PyTorch', 'Scikit-learn', 'XGBoost', 'BERT', 'GPT', 'OpenAI Gym'],
        'data_science': ['Pandas', 'NumPy', 'Matplotlib', 'Seaborn', 'EDA', 'Feature Engineering', 'Statistical Analysis'],
        'devops': ['Docker', 'Kubernetes', 'Jenkins', 'Terraform', 'GitHub Actions', 'Travis CI', 'Kafka', 'RabbitMQ'],
        'testing': ['Selenium', 'Pytest', 'Mocha', 'Postman'],
        'tools': ['Git', 'GitHub', 'GitLab', 'Jupyter Notebook', 'VS Code', 'IntelliJ IDEA', 'Jira'],
    },
}


PROJECT_SEED = [
    {
        'title': 'Smart Campus Operations Hub',
        'short_description': 'A full-stack campus operations platform for resource booking, incident reporting, and student support workflows.',
        'long_description': (
            'Developed a web-based smart campus platform that unified resource booking, '
            'incident reporting, and support operations. The project included user and admin '
            'interfaces, API-connected workflows, role-based dashboards, and a scalable '
            'foundation for analytics and access control.'
        ),
        'tech_stack': 'React, Vite, Java, Spring Boot, MongoDB, Tailwind CSS, Axios, Chart.js, Maven, REST API',
        'github_url': 'https://github.com/HafzanAhamed/smart-campus-group.git',
        'live_url': None,
        'project_type': 'Academic Group Project',
        'sort_order': 1,
    },
    {
        'title': 'UniLocate Platform',
        'short_description': 'A cross-platform campus assistance app with maps, location-aware services, and lost-and-found workflows.',
        'long_description': (
            'Built a mobile-first campus assistance platform to help students navigate campus '
            'services more efficiently. It included navigation flows, zone selection, resource '
            'discovery, secure in-app chat, status tracking, and location-aware features '
            'integrated with backend APIs.'
        ),
        'tech_stack': 'React Native, Expo, TypeScript, NestJS, Node.js, Flutter, Prisma, Geolocation APIs',
        'github_url': 'https://github.com/iszywijesiinghe/UniLocate.git',
        'live_url': None,
        'project_type': 'Academic Group Project',
        'sort_order': 2,
    },
    {
        'title': 'AI-Powered Educational Recommendation System',
        'short_description': 'A recommendation engine project for educational content driven by user behavior analysis.',
        'long_description': (
            'Developed an AI-centered recommendation concept for educational content using user '
            'behavior analysis. The work focused on applying machine learning techniques to '
            'deliver more relevant learning suggestions and deepen practical understanding of '
            'intelligent system design.'
        ),
        'tech_stack': 'Python, TensorFlow, Keras, Scikit-learn, Pandas, NumPy, Data Analysis',
        'github_url': None,
        'live_url': None,
        'project_type': 'AI / Machine Learning Project',
        'sort_order': 3,
    },
    {
        'title': 'Portfolio Website and Projects API',
        'short_description': 'A Flask portfolio platform that presents resume-driven content through templates, SQLite, and a JSON API.',
        'long_description': (
            'Built this portfolio as a structured Flask application with Blueprints, SQLAlchemy, '
            'templating, project seeding, contact handling, and an API endpoint. It serves as a '
            'deployment-ready showcase for software engineering, web development, and content-driven presentation.'
        ),
        'tech_stack': 'Python, Flask, SQLite, SQLAlchemy, Jinja2, Bootstrap, Docker',
        'github_url': 'https://github.com/HafzanAhamed',
        'live_url': None,
        'project_type': 'Portfolio Platform',
        'sort_order': 4,
    },
]


PROJECT_DETAILS = {
    'Smart Campus Operations Hub': {
        'status': 'Active academic build',
        'highlights': [
            'Unified campus resource booking, incident reporting, and student support in one interface.',
            'Built responsive user and admin dashboards with API-connected workflows.',
            'Prepared the architecture for analytics, future OAuth integration, and operational scaling.',
        ],
        'outcome': (
            'The project demonstrates full-stack delivery across frontend architecture, Java backend work, '
            'REST integration, and MongoDB-backed service design.'
        ),
    },
    'UniLocate Platform': {
        'status': 'Active academic build',
        'highlights': [
            'Designed cross-platform flows for map navigation, zone selection, and campus resource discovery.',
            'Implemented lost-and-found workflows with secure in-app chat and status management.',
            'Integrated geolocation, notifications, and backend communication within a modular monorepo setup.',
        ],
        'outcome': (
            'The project highlights mobile product thinking, API integration, and practical collaboration '
            'across a multi-service architecture.'
        ),
    },
    'AI-Powered Educational Recommendation System': {
        'status': 'Final-year project direction',
        'highlights': [
            'Applied user behavior analysis to improve educational content relevance.',
            'Focused on recommendation-system thinking using machine learning workflows and data analysis.',
            'Strengthened practical understanding of AI-driven product design and experimentation.',
        ],
        'outcome': (
            'The work reflects a strong direction toward applied AI, machine learning, and data-driven '
            'decision systems in education-focused software.'
        ),
    },
    'Portfolio Website and Projects API': {
        'status': 'Live portfolio platform',
        'highlights': [
            'Built with Flask Blueprints, SQLAlchemy, templating, and a JSON projects API.',
            'Supports contact handling, resume presentation, and admin-based project management.',
            'Designed as a fast-to-update showcase for recruiters, collaborators, and internship applications.',
        ],
        'outcome': (
            'The platform demonstrates practical backend structure, content management, and deployment-oriented '
            'presentation for a personal engineering portfolio.'
        ),
    },
}


def sync_projects(db):
    if Project.query.count() > 0:
        return

    for project_data in PROJECT_SEED:
        db.session.add(Project(**project_data))

    db.session.commit()
