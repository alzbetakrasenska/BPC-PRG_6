from circles_stats import has_intersection

circle_1 = {"x": 0, "y": 0, "r": 1}
circle_2 = {"x": 2, "y": 0, "r": 1}
result = has_intersection(circle_1, circle_2)
if result["Intersects"] == True:
    intersections = result["Intersections_count"]
    if intersections == 1:
        print(f"Kruznice se protinaji v {intersections} bode")
    else:
        print(f"Kruznice se protinaji ve {intersections} bodech")
else:
    print("Kruznice se neprotinaji")