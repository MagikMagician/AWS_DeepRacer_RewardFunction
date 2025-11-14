# AWS DeepRacer Reward Function

## Performance Results

This reward function achieved impressive results on the **Forever Raceway** track:
- **Best Lap Time**: 13 seconds
- **UK Ranking**: 30th place
- **Global Ranking**: 221st worldwide (virtual racing)

## Overview

This reward function is designed for AWS DeepRacer autonomous racing. It balances multiple driving objectives including track positioning, heading alignment, speed optimization, and aggressive cornering behavior.

## Key Features

The reward function evaluates and incentivizes:

1. **Progress Tracking**: Base reward proportional to track completion
2. **Track Positioning**: Rewards staying closer to the center of the track
3. **Heading Alignment**: Encourages the car to point in the direction of the track
4. **Speed Optimization**: Quadratic speed rewards to favor faster driving
5. **Aggressive Driving Bonus**: Extra multiplier for high-speed straight-line driving

## Important Note ⚠️

**This code represents the final iteration of a model that was trained incrementally over multiple sessions.** It will NOT produce the same results if used immediately on a fresh model. 

### Why This Matters

- This reward function was refined through iterative training and model cloning
- The model learned progressively, building on previous training sessions
- Simply plugging this code into a new training session will require significant training time
- **You need a stable base model first** before this reward function can achieve similar performance

### Recommended Approach

1. Start with a simpler reward function to establish basic track following
2. Train until the model consistently completes laps
3. Clone the model and gradually introduce more aggressive reward components
4. Iterate and refine based on performance metrics

## Reward Function Breakdown

### Parameters Used
- `track_width`: Width of the track
- `distance_from_center`: Distance from track centerline
- `all_wheels_on_track`: Boolean indicating if all wheels are on track
- `progress`: Percentage of track completed
- `steering_angle`: Current steering angle
- `speed`: Current speed
- `heading`: Direction the car is facing
- `waypoints`: Track waypoint coordinates
- `closest_waypoints`: Indices of nearest waypoints

### Reward Components

1. **Progress Reward**: `progress / 100.0` - Encourages forward movement
2. **Off-Track Penalty**: Returns minimal reward (0.001) if any wheel leaves track
3. **Centerline Bonus**: +0.2 for staying within 50% of track width, +0.01 otherwise
4. **Direction Alignment**: 
   - +0.5 for heading within 10° of track direction
   - +0.2 for heading within 20°
   - ×0.7 multiplier for larger deviations
5. **Speed Reward**: `(speed² × 0.5)` - Quadratic reward favoring higher speeds
6. **Aggressive Driving Bonus**: ×1.8 multiplier when:
   - Speed > 2.0
   - Steering < 10°
   - Direction difference < 15°

## Training Tips

- This reward function favors aggressive, high-speed racing
- Early training may result in frequent track departures
- Consider adjusting speed thresholds based on your action space
- Monitor the direction alignment component to prevent overfitting to specific track sections

## License

Feel free to use and modify this reward function for your own AWS DeepRacer experiments.

---

*Happy Racing! 🏁*