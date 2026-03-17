from connection import con
# from maps_data.DigitalHunter_map import plot_map_with_geometry

cursor = con.cursor()


def get_movement_alerts():
    query = ("""
        select entity_id, target_name, priority_level, movement_distance_km 
        from targets
        where priority_level in (1,2)
        and movement_distance_km > 5
    """)

    cursor.execute(query)
    result = cursor.fetchall()
    return result


def analysis_of_collection_sources():
    query = ("""
        select count(signal_type) as count_signals, signal_type
        from intel_signals
        group by signal_type
        order by count_signals desc
    """)

    cursor.execute(query)
    result = cursor.fetchall()
    return result


def finding_new_targets():
    query = ("""
        select entity_id, count(priority_level) as count_unknow_priority_level
        from intel_signals
        where priority_level = 99
        group by entity_id
        order by count_unknow_priority_level desc
        limit 3
    """)

    cursor.execute(query)
    result = cursor.fetchall()
    return result


def identifying_awakened_sleeping_cells():
    query = ("""
        select f.entity_id
        from (
            select entity_id
            from intel_signals
            where time(`timestamp`) >= '08:00:00' and time(`timestamp`) < '20:00:00'
            group by entity_id
            having max(distance_from_last) = 0 ) f
        join (
            select entity_id
            from intel_signals
            where time(`timestamp`) >= '20:00:00' and time(`timestamp`) < '08:00:00'
            group by entity_id
            having sum(distance_from_last) = 0 ) h
            on f.entity_id = h.entity_id
    """)

    cursor.execute(query)
    result = cursor.fetchall()
    return result


def visualization_of_a_target_trajectory(id):
    query = (f"""
        select reported_lat, reported_lon
        from intel_signals
        where entity_id = {id}
        order by `timestamp` asc
    """)

    cursor.execute(query)
    result = cursor.fetchall()
    point_list = []
    for item in result:
        point_list.append((item[0], item[1]))

    # plot_map_with_geometry(point_list)

    return result
