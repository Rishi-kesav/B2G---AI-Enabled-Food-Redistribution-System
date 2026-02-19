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
} from '@mui/material';
import { Restaurant } from '@mui/icons-material';

const RestaurantsPage: React.FC = () => {
  const restaurants = [
    { id: 1, name: 'Fresh Garden', cuisine: 'Italian', rating: 4.5 },
    { id: 2, name: 'City Cafe', cuisine: 'American', rating: 4.8 },
    { id: 3, name: 'Downtown Bistro', cuisine: 'French', rating: 4.6 },
  ];

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      <Typography variant="h4" gutterBottom>
        Partner Restaurants
      </Typography>
      <Typography variant="body1" color="text.secondary" gutterBottom>
        Browse our network of restaurants committed to reducing food waste.
      </Typography>

      <Grid container spacing={3}>
        {restaurants.map((restaurant) => (
          <Grid item xs={12} sm={6} md={4} key={restaurant.id}>
            <Card>
              <CardContent>
                <Box display="flex" alignItems="center" mb={2}>
                  <Avatar sx={{ bgcolor: 'primary.main', mr: 2 }}>
                    <Restaurant />
                  </Avatar>
                  <Box>
                    <Typography variant="h6">{restaurant.name}</Typography>
                    <Typography variant="body2" color="text.secondary">
                      {restaurant.cuisine}
                    </Typography>
                  </Box>
                </Box>
                <Typography variant="body2">
                  Rating: ⭐ {restaurant.rating}
                </Typography>
              </CardContent>
              <CardActions>
                <Button size="small">View Menu</Button>
                <Button size="small" variant="contained">
                  Order Pickup
                </Button>
              </CardActions>
            </Card>
          </Grid>
        ))}
      </Grid>
    </Container>
  );
};

export default RestaurantsPage;
