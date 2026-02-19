import React from 'react';
import {
  Box,
  Container,
  Typography,
  Grid,
  Card,
  CardContent,
  CardActions,
  Button,
  Paper,
  Avatar,
  Chip,
  LinearProgress,
} from '@mui/material';
import {
  Restaurant,
  VolunteerActivism,
  Home,
  TrendingUp,
  AccessTime,
  LocalShipping,
} from '@mui/icons-material';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../hooks/useAuth';

const HomePage: React.FC = () => {
  const navigate = useNavigate();
  const { user, isAuthenticated } = useAuth();

  const stats = [
    { label: 'Meals Rescued', value: '12,456', icon: <Restaurant />, color: '#2e7d32' },
    { label: 'Active Volunteers', value: '342', icon: <VolunteerActivism />, color: '#ff8f00' },
    { label: 'Partner Shelters', value: '48', icon: <Home />, color: '#1976d2' },
    { label: 'Deliveries Today', value: '28', icon: <LocalShipping />, color: '#9c27b0' },
  ];

  const features = [
    {
      title: 'For Restaurants',
      description: 'Easily list surplus food and schedule pickups with verified volunteers.',
      icon: <Restaurant />,
      action: 'List Food',
      path: '/restaurants',
    },
    {
      title: 'For Volunteers',
      description: 'Join our network of heroes helping deliver food to those in need.',
      icon: <VolunteerActivism />,
      action: 'Become a Volunteer',
      path: '/volunteers',
    },
    {
      title: 'For Shelters',
      description: 'Receive fresh, nutritious food for your community members.',
      icon: <Home />,
      action: 'Register Shelter',
      path: '/shelters',
    },
  ];

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      {/* Hero Section */}
      <Box sx={{ textAlign: 'center', mb: 6 }}>
        <Typography variant="h2" component="h1" gutterBottom color="primary">
          Food Rescue Platform
        </Typography>
        <Typography variant="h5" color="text.secondary" paragraph>
          Connecting surplus food with those who need it most
        </Typography>
        {!isAuthenticated && (
          <Box sx={{ mt: 3 }}>
            <Button
              variant="contained"
              size="large"
              onClick={() => navigate('/register')}
              sx={{ mr: 2 }}
            >
              Get Started
            </Button>
            <Button
              variant="outlined"
              size="large"
              onClick={() => navigate('/login')}
            >
              Sign In
            </Button>
          </Box>
        )}
      </Box>

      {/* Stats Section */}
      <Grid container spacing={3} sx={{ mb: 6 }}>
        {stats.map((stat, index) => (
          <Grid item xs={12} sm={6} md={3} key={index}>
            <Paper
              sx={{
                p: 3,
                textAlign: 'center',
                height: '100%',
                display: 'flex',
                flexDirection: 'column',
                alignItems: 'center',
              }}
            >
              <Avatar sx={{ bgcolor: stat.color, mb: 2 }}>
                {stat.icon}
              </Avatar>
              <Typography variant="h4" component="div" gutterBottom>
                {stat.value}
              </Typography>
              <Typography variant="body2" color="text.secondary">
                {stat.label}
              </Typography>
            </Paper>
          </Grid>
        ))}
      </Grid>

      {/* Features Section */}
      <Typography variant="h4" component="h2" gutterBottom textAlign="center" sx={{ mb: 4 }}>
        How It Works
      </Typography>
      <Grid container spacing={4} sx={{ mb: 6 }}>
        {features.map((feature, index) => (
          <Grid item xs={12} md={4} key={index}>
            <Card sx={{ height: '100%', display: 'flex', flexDirection: 'column' }}>
              <CardContent sx={{ flexGrow: 1, textAlign: 'center' }}>
                <Avatar sx={{ bgcolor: 'primary.main', mx: 'auto', mb: 2 }}>
                  {feature.icon}
                </Avatar>
                <Typography variant="h5" component="h3" gutterBottom>
                  {feature.title}
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  {feature.description}
                </Typography>
              </CardContent>
              <CardActions sx={{ justifyContent: 'center', pb: 2 }}>
                <Button
                  variant="contained"
                  onClick={() => navigate(feature.path)}
                >
                  {feature.action}
                </Button>
              </CardActions>
            </Card>
          </Grid>
        ))}
      </Grid>

      {/* Recent Activity */}
      <Paper sx={{ p: 3 }}>
        <Typography variant="h5" gutterBottom>
          Recent Activity
        </Typography>
        <Box sx={{ mb: 2 }}>
          <Typography variant="body2" color="text.secondary" gutterBottom>
            Fresh Garden Restaurant - 15 meals available
          </Typography>
          <LinearProgress variant="determinate" value={75} />
        </Box>
        <Box sx={{ mb: 2 }}>
          <Typography variant="body2" color="text.secondary" gutterBottom>
            City Shelter - Low on supplies
          </Typography>
          <LinearProgress variant="determinate" value={30} color="warning" />
        </Box>
        <Box>
          <Typography variant="body2" color="text.secondary" gutterBottom>
            Downtown Cafe - 8 meals ready for pickup
          </Typography>
          <LinearProgress variant="determinate" value={90} color="success" />
        </Box>
      </Paper>
    </Container>
  );
};

export default HomePage;
