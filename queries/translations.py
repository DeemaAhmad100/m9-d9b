"""SPARQL -> Cypher Translation Task.

Each function returns a Cypher **string** whose executed result is
equivalent to the corresponding W9A SPARQL query (see the W9A drill at
`drill-9a-sparql/starter/queries/drill.py`). Equivalence is asserted by
the autograder as set-of-tuples equality on the named result columns,
ignoring row order (except where ORDER BY is part of the contract).

Run against the books mini-graph in `data/books_kg.cypher`.
"""


def q1() -> str:
    """Columns: book (id string), title (string). All books."""
    return """
    MATCH (b:Book)
    RETURN b.id AS book, b.title AS title
    """


def q2() -> str:
    """Columns: book (id string), year (int). Books with year > 2010."""
    return """
    MATCH (b:Book)
    WHERE b.year > 2010
    RETURN b.id AS book, b.year AS year
    """


def q3() -> str:
    """Columns: book (id string), author_name (string).
    One row per (book, author) pair; books with multiple authors -> multiple rows.
    """
    return """
    MATCH (b:Book)-[:AUTHORED_BY]->(a:Author)
    RETURN b.id AS book, a.name AS author_name
    """


def q4() -> str:
    """Columns: book (id string), topic (string or NULL).
    Every book appears; books with no topic edge get NULL.
    Canonical source: the :ON_TOPIC edge to a :Topic node (not the topic property),
    using the Topic's id to stay consistent with the id-string convention used
    elsewhere (book:1, author:3, topic:1).
    """
    return """
    MATCH (b:Book)
    OPTIONAL MATCH (b)-[:ON_TOPIC]->(t:Topic)
    RETURN b.id AS book, t.name AS topic
    """


def q5() -> str:
    """Column: result (boolean). True iff some book has two distinct authors."""
    return """
    RETURN EXISTS {
        MATCH (b:Book)-[:AUTHORED_BY]->(a1:Author), (b)-[:AUTHORED_BY]->(a2:Author)
        WHERE a1 <> a2
    } AS result
    """