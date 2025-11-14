import math

def reward_function(params):
    reward = 0.0
    
    track_width = params['track_width']
    distance_from_center = params['distance_from_center']
    all_wheels_on_track = params['all_wheels_on_track']
    progress = params['progress']
    abs_steering = abs(params['steering_angle'])
    speed = params['speed']
    heading = params['heading']
    waypoints = params['waypoints']
    closest_waypoints = params['closest_waypoints']
    
    marker_3 = 0.5 * track_width

    reward += progress / 100.0

    if all_wheels_on_track == False:
        return 1e-3
    
    if distance_from_center <= marker_3:
        reward += 0.2
    else:
        reward += 0.01
    
    next_point = waypoints[closest_waypoints[1]]
    prev_point = waypoints[closest_waypoints[0]]
    
    track_direction = math.atan2(
        next_point[1] - prev_point[1],
        next_point[0] - prev_point[0]
    )
    track_direction = math.degrees(track_direction)
    
    direction_diff = abs(track_direction - heading)
    if direction_diff > 180:
        direction_diff = 360 - direction_diff
    
    if direction_diff < 10.0:
        reward += 0.5
    elif direction_diff < 20.0:
        reward += 0.2
    else:
        reward *= 0.7
    
    reward += (speed ** 2) * 0.5
    
    if speed > 2.0 and abs_steering < 10 and direction_diff < 15:
        reward *= 1.8

    return float(reward)