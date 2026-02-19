import React from 'react';
import {
  Container,
  Typography,
  Box,
  Button,
  Grid,
  Card,
  CardContent,
  CardActions,
  Avatar,
  Chip,
} from '@mui/material';
import { VolunteerActivism, CheckCircle } from '@mui/icons-material';

const VolunteersPage: React.FC = () => {
  const volunteers = [
    { 
      id: 1, 
      name: 'John Doe', 
      deliveries: 45, 
      rating: 4.9,
      status: 'available',
      vehicle: 'Car'
    },
    { 
      id: 2, 
      name: 'Jane Smith', 
      deliveries: 32, 
      rating: 4.8,
      status: 'on_delivery',
      vehicle: 'Bike'
    },
    { 
      id: 3, 
      name: 'Mike Johnson', 
      deliveries: 28, 
      rating: 4.7,
      status: 'available',
      vehicle: 'Scooter'
    },
  ];

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'available':
        return 'success';
      case 'on_delivery':
        return 'warning';
      default:
        return 'default';
    }
  };

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      <Typography variant="h4" gutterBottom>
        Our Volunteers
      </Typography>
      <Typography variant="body1" color="text.secondary" gutterBottom>
        Meet the heroes making food rescue possible every day.
      </Typography>

      <Grid container spacing={3}>
        {volunteers.map((volunteer) => (
          <Grid item xs={12} sm={6} md={4} key={volunteer.id}>
            <Card>
              <CardContent>
                <Box display="flex" alignItems="center" mb={2}>
                  <Avatar sx={{ bgcolor: 'secondary.main', mr: 2 }}>
                    <VolunteerActivism />
                  </Avatar>
                  <Box>
                    <Typography variant="h6">{volunteer.name}</Typography>
                    <Typography variant="body2" color="text.secondary">
                      Vehicle: {volunteer.vehicle}
                    </Typography>
                  </Box>
                </Box>
                <Box display="flex" justifyContent="space-between" alignItems="center" mb={1}>
                  <Typography variant="body2">
                    Deliveries: {volunteer.deliveries}
                  </Typography>
                  <Typography variant="body2">
                    ⭐ {volunteer.rating}
                  </Typography>
                </Box>
                <Chip
                  label={volunteer.status.replace('_', ' ')}
                  color={getStatusColor(volunteer.status) as any}
                  size="small"
                  icon={volunteer.status === 'available' ? <CheckCircle /> : undefined}
                />
              </CardContent>
              <CardActions>
                <Button size="small">View Profile</Button>
                <Button size="small" variant="contained" disabled={volunteer.status !== 'available'}>
                  Assign Delivery
                </Button>
              </CardActions>
            </Card>
          </Grid>
        ))}
      </Grid>
    </Container>
  );
};

export default VolunteersPage;
