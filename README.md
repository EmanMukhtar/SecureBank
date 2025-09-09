# SecureBank Loan Management System

A modern, AI-powered loan management system with a React frontend and Flask backend API.

## Features

- **Dashboard**: Real-time statistics and analytics
- **Applications Management**: View, filter, and search loan applications
- **AI-Powered Review**: Machine learning-based loan approval system
- **Settings**: User preferences and system configuration
- **Responsive Design**: Modern UI that works on all devices

## Project Structure

```
SecureBank/
├── app.py                 # Flask backend API
├── requirements.txt       # Python dependencies
├── loan_pred.joblib      # Trained ML model
├── frontend/             # React frontend
│   ├── package.json
│   ├── public/
│   └── src/
│       ├── components/
│       ├── pages/
│       └── App.js
└── README.md
```

## Setup Instructions

### Backend Setup

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Start the Flask server:**
   ```bash
   python app.py
   ```
   The API will be available at `http://localhost:5000`

### Frontend Setup

1. **Navigate to the frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install Node.js dependencies:**
   ```bash
   npm install
   ```

3. **Start the React development server:**
   ```bash
   npm start
   ```
   The frontend will be available at `http://localhost:3000`

## API Endpoints

### Dashboard
- `GET /api/dashboard/stats` - Get dashboard statistics
- `GET /api/dashboard/charts` - Get chart data

### Applications
- `GET /api/applications` - Get all applications (with filtering)
- `GET /api/applications/<id>` - Get specific application details
- `POST /api/applications/<id>/approve` - Approve application
- `POST /api/applications/<id>/reject` - Reject application

### AI Prediction
- `POST /api/predict` - Get AI loan approval prediction

## Usage

1. **Dashboard**: View overall statistics and recent applications
2. **Applications**: Browse and filter all loan applications
3. **Loan Review**: Review individual applications with AI analysis
4. **Settings**: Configure user preferences and system settings

## Technology Stack

### Backend
- **Flask**: Python web framework
- **Joblib**: ML model loading
- **Pandas/NumPy**: Data processing
- **Scikit-learn**: Machine learning

### Frontend
- **React**: JavaScript framework
- **React Router**: Navigation
- **Recharts**: Data visualization
- **Tailwind CSS**: Styling
- **Lucide React**: Icons
- **Axios**: HTTP client

## Features in Detail

### Dashboard
- Real-time statistics cards
- Weekly application trends chart
- Loan type distribution pie chart
- Recent applications list

### Applications Management
- Comprehensive table view
- Search and filtering
- Status tracking
- Export functionality

### AI-Powered Review
- Machine learning risk assessment
- AI recommendation system
- Risk factor analysis
- Manual approval/rejection workflow

### Settings
- User profile management
- Security preferences
- Notification settings
- AI model configuration

## Development

### Adding New Features
1. Backend: Add new routes in `app.py`
2. Frontend: Create new components in `src/components/`
3. Pages: Add new pages in `src/pages/`
4. Routing: Update `App.js` with new routes

### Styling
The project uses Tailwind CSS for styling. All components are responsive and follow a consistent design system.

### Data Flow
1. Frontend makes API calls to Flask backend
2. Backend processes requests and returns JSON responses
3. Frontend updates UI based on API responses
4. ML model provides predictions for loan applications

## Deployment

### Backend Deployment
- Deploy Flask app to cloud platform (Heroku, AWS, etc.)
- Ensure ML model file is included
- Set up environment variables

### Frontend Deployment
- Build production version: `npm run build`
- Deploy to static hosting (Netlify, Vercel, etc.)
- Update API endpoint URLs for production

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License.
