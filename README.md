# Travel Log Pro 🌍

A personal web GIS application for logging and managing travel destinations on an interactive map.

## Overview

Travel Log Pro is a decoupled client-server web application that allows users to record their travel journeys and store favorite places on a digital map. The app focuses on smooth user experience, hierarchical data management, and absolute data security.

## Features

- **User Authentication**: Secure registration and login with JWT tokens
- **Interactive Map**: Click-to-pin locations using Leaflet.js and OpenStreetMap
- **Hierarchical Organization**: Organize places into categories/folders
- **Real-time Sync**: Accordion sidebar synchronized with backend
- **Full CRUD Operations**: Create, read, update, delete users, categories, and places
- **Map Navigation**: Smooth fly-to animations when selecting locations
- **Responsive Design**: Modern glassmorphism UI with Tailwind CSS

## Tech Stack

### Backend
- **FastAPI**: High-performance web framework for building APIs
- **SQLAlchemy**: ORM for database operations
- **PostgreSQL**: Relational database
- **Pydantic**: Data validation and serialization
- **JWT**: JSON Web Tokens for authentication
- **Bcrypt**: Password hashing

### Frontend
- **Vanilla JavaScript**: No frameworks for lightweight implementation
- **Leaflet.js**: Interactive maps
- **Tailwind CSS**: Utility-first CSS framework
- **HTML5**: Semantic markup

### DevOps
- **Docker Compose**: Containerized development environment

## Architecture

The application follows a layered architecture:

- **Presentation Layer**: Frontend handles map rendering and user interactions
- **Security Layer**: JWT authentication and password encryption
- **Business Logic Layer**: FastAPI routers handle API endpoints and ownership validation
- **Validation Layer**: Pydantic schemas ensure data integrity
- **Data Access Layer**: SQLAlchemy models interface with PostgreSQL

## Database Schema

- **Users**: Store user credentials and ownership
- **Categories**: Hierarchical folders for organizing places (belongs to users)
- **Places**: Geographic locations with coordinates and descriptions (belongs to categories and users)

Relationships: Users → Categories → Places (1:N:N)

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/ngocthienluu/My-Travel.git
   cd My-Travel
   ```

2. Start the development environment:
   ```bash
   docker-compose up
   ```

3. The application will be available at:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000

## Usage

1. Register a new account or login
2. Create categories to organize your travel places
3. Click on the map to add new locations
4. Use the sidebar to navigate and manage your places
5. Click on any place in the sidebar to fly to its location on the map

## API Endpoints

- `POST /auth/register` - User registration
- `POST /auth/login` - User login
- `GET /users/me` - Get current user info
- `GET /categories/` - List user categories
- `POST /categories/` - Create new category
- `GET /places/` - List places in category
- `POST /places/` - Add new place
- `PUT /places/{id}` - Update place
- `DELETE /places/{id}` - Delete place

## Development

### Backend Setup
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend Setup
Open `frontend/index.html` in a browser or serve with a local server.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Future Plans

- [ ] Image upload for places
- [ ] Search and filter functionality
- [ ] Database migrations with Alembic
- [ ] User groups for sharing places
- [ ] AI-powered place recommendations

## License

This project is licensed under the MIT License - see the LICENSE file for details.