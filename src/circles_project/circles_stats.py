import math

def radius_sum(r1, r2):
    return r1 + r2

def euclid_distance(x1, y1, x2, y2):
    e_dis = ((x2-x1)**2 + (y2-y1)**2)** 0.5
    return e_dis

def has_intersection(circle_1, circle_2):
    euclid_dict = {

    }
    r1 = circle_1["r"]
    r2 = circle_2["r"]
    x1 = circle_1["x"]
    x2 = circle_2["x"]
    y1 = circle_1["y"]
    y2 = circle_2["y"]
    radius = radius_sum(r1, r2)
    euclid = euclid_distance(x1, y1, x2, y2)
    if radius > euclid:
        euclid_dict["Intersects"] = True
        euclid_dict["Intersections_count"] = 2
        return euclid_dict
    elif euclid == radius:
        euclid_dict["Intersects"] = True
        euclid_dict["Intersections_count"] = 1
        return euclid_dict
    else:
        euclid_dict["Intersects"] = False
        euclid_dict["Intersections_count"] = 0
        return euclid_dict





