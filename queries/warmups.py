def q1_list_recipes() -> str:
    """Match every :Recipe and return its name.
    Result-set shape: one column 'name', one row per recipe.
    """
    return """
    MATCH (r:Recipe)
    RETURN r.name AS name
    """


def q2_filter_by_cuisine(cuisine_name: str) -> tuple[str, dict]:
    """Match recipes whose direct cuisine equals $cuisine (no hierarchy traversal).
    Result-set shape: one column 'name'.
    """
    cypher = """
    MATCH (r:Recipe)-[:OF_CUISINE]->(c:Cuisine {name: $cuisine})
    RETURN r.name AS name
    """
    return cypher, {"cuisine": cuisine_name}


def q3_subclass_traversal(cuisine_name: str) -> tuple[str, dict]:
    """Match recipes whose cuisine is $cuisine OR a sub-cuisine of it
    (via :SUBCLASS_OF, zero or more hops). Result-set shape: one column 'name'.
    """
    cypher = """
    MATCH (r:Recipe)-[:OF_CUISINE]->(:Cuisine)-[:SUBCLASS_OF*0..]->(:Cuisine {name: $cuisine})
    RETURN r.name AS name
    """
    return cypher, {"cuisine": cuisine_name}