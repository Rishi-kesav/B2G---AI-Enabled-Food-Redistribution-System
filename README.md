# Food Rescue Platform

A full-stack web application for coordinating food rescue operations, connecting restaurants with surplus food to volunteers and shelters in need.

## 🚀 Features

- **User Authentication**: Secure login/register system with JWT tokens
- **Multi-role System**: Restaurants, Volunteers, Shelters, and Admins
- **Real-time Dashboard**: Track deliveries, statistics, and activities
- **Food Listings**: Restaurants can list surplus food items
- **Delivery Management**: Volunteers can accept and manage deliveries
- **Shelter Network**: Shelters can receive and manage food donations
- **Responsive Design**: Works on desktop and mobile devices

## 🛠️ Technology Stack

### Backend
- **FastAPI**: Modern Python web framework
- **SQLAlchemy**: Python SQL ORM
- **SQLite**: Database (development)
- **JWT**: Authentication tokens
- **Pydantic**: Data validation

### Frontend
- **React 18**: Modern JavaScript framework
- **TypeScript**: Type-safe JavaScript
- **Material-UI**: React component library
- **React Router**: Client-side routing
- **React Query**: Data fetching and caching
- **Axios**: HTTP client

## 📋 Prerequisites

- Python 3.11+
- Node.js 20+
- npm or yarn

## 🚀 Quick Start

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

3. Run the backend server:
```bash
python -m uvicorn main:app --reload
```

The backend will be available at: http://127.0.0.1:8000

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install Node.js dependencies:
```bash
npm install
```

3. Run the frontend development server:
```bash
npm run dev
```

The frontend will be available at: http://localhost:5173

## 📚 API Documentation

Once the backend is running, visit http://127.0.0.1:8000/docs for interactive API documentation.

## 🏗️ Project Structure

```
food-rescue-platform/
├── backend/
│   ├── app/
│   │   ├── api/          # API routers
│   │   ├── core/         # Core configuration
│   │   ├── models/       # Database models
│   │   ├── schemas/      # Pydantic schemas
│   │   └── services/     # Business logic
│   ├── main.py           # FastAPI application
│   └── requirements.txt  # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── pages/        # Page components
│   │   ├── services/     # API services
│   │   ├── hooks/        # Custom hooks
│   │   └── types/        # TypeScript types
│   ├── package.json      # Node.js dependencies
│   └── vite.config.ts    # Vite configuration
└── README.md
```

## 🎯 User Roles

### Restaurant
- List surplus food items
- Schedule pickup times
- Track delivery status
- View impact statistics

### Volunteer
- Browse available deliveries
- Accept delivery assignments
- Update delivery status
- Track volunteer hours

### Shelter
- Receive food donations
- Manage inventory
- Request specific food types
- Track received items

### Admin
- Manage all users
- Monitor platform activity
- Resolve disputes
- Generate reports

## 🔧 Environment Variables

Create a `.env` file in the backend directory:

```env
DATABASE_URL=sqlite:///./food_rescue.db
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=10080
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🎉 Hackathon Project

This project was developed for the AI-SDG Hackathon with the goal of reducing food waste and fighting hunger through technology.

### SDG Alignment
- **SDG 2: Zero Hunger** - Reducing food waste and improving food distribution
- **SDG 12: Responsible Consumption and Production** - Minimizing food waste
- **SDG 11: Sustainable Cities and Communities** - Building sustainable food systems
