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
  LinearProgress,
} from '@mui/material';
import { Home } from '@mui/icons-material';

const SheltersPage: React.FC = () => {
  const shelters = [
    { 
      id: 1, 
      name: 'City Hope Shelter', 
      capacity: 100, 
      current: 75,
      needs: ['Fresh produce', 'Bread', 'Hot meals']
    },
    { 
      id: 2, 
      name: 'Community Kitchen', 
      capacity: 50, 
      current: 40,
      needs: ['Dairy products', 'Proteins']
    },
    { 
      id: 3, 
      name: 'St. Mary\'s Mission', 
      capacity: 80, 
      current: 60,
      needs: ['All food types welcome']
    },
  ];

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      <Typography variant="h4" gutterBottom>
        Partner Shelters
      </Typography>
      <Typography variant="body1" color="text.secondary" gutterBottom>
        Supporting our community shelters with fresh, nutritious food.
      </Typography>

      <Grid container spacing={3}>
        {shelters.map((shelter) => (
          <Grid item xs={12} sm={6} md={4} key={shelter.id}>
            <Card>
              <CardContent>
                <Box display="flex" alignItems="center" mb={2}>
                  <Avatar sx={{ bgcolor: 'success.main', mr: 2 }}>
                    <Home />
                  </Avatar>
                  <Box>
                    <Typography variant="h6">{shelter.name}</Typography>
                    <Typography variant="body2" color="text.secondary">
                      Capacity: {shelter.current}/{shelter.capacity}
                    </Typography>
                  </Box>
                </Box>
                <Box mb={2}>
                  <Typography variant="body2" gutterBottom>
                    Occupancy: {Math.round((shelter.current / shelter.capacity) * 100)}%
                  </Typography>
                  <LinearProgress 
                    variant="determinate" 
                    value={(shelter.current / shelter.capacity) * 100} 
                  />
                </Box>
                <Typography variant="body2" gutterBottom>
                  <strong>Current Needs:</strong>
                </Typography>
                {shelter.needs.map((need, index) => (
                  <Typography key={index} variant="body2" color="text.secondary">
                    • {need}
                  </Typography>
                ))}
              </CardContent>
              <CardActions>
                <Button size="small">View Details</Button>
                <Button size="small" variant="contained">
                  Donate Food
                </Button>
              </CardActions>
            </Card>
          </Grid>
        ))}
      </Grid>
    </Container>
  );
};

export default SheltersPage;
