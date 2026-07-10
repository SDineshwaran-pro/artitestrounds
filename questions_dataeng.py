"""
questions.py — The question bank the scorer is 'trained' against.

Each question carries an ideal_answer (used to build a TF-IDF reference
vector) and an explicit keywords list (used for coverage scoring).
No external dataset download, no API — everything lives in this file.

Feel free to add/edit entries; the scorer automatically re-fits on
whatever is in QUESTION_BANK.
"""

QUESTION_BANK = [
    # ---------------- Behavioral ----------------
    {
        "id": "beh_01",
        "category": "Behavioral",
        "type": "behavioral",
        "question": "Tell me about a time you had to deliver a project under a tight deadline. What did you do?",
        "ideal_answer": (
            "In a previous project I was given a tight deadline to deliver a data pipeline. "
            "The situation required prioritizing critical tasks, so I broke the work into smaller "
            "milestones, communicated proactively with stakeholders about risks, and automated "
            "repetitive steps to save time. As a result, I delivered the pipeline on schedule and "
            "the team avoided last-minute issues."
        ),
        "keywords": ["deadline", "prioritize", "communicate", "stakeholders", "result", "automate", "risk"],
        "min_words": 40,
    },
    {
        "id": "beh_02",
        "category": "Behavioral",
        "type": "behavioral",
        "question": "Describe a situation where you disagreed with a teammate or manager. How did you handle it?",
        "ideal_answer": (
            "I once disagreed with a manager about the approach to a data validation step. "
            "I listened to their reasoning first, then presented data and a small proof of concept "
            "showing an alternative approach. We discussed trade-offs together and reached a compromise "
            "that improved data quality while meeting the timeline."
        ),
        "keywords": ["disagree", "listen", "data", "compromise", "trade-off", "discuss", "resolution"],
        "min_words": 35,
    },
    {
        "id": "beh_03",
        "category": "Behavioral",
        "type": "behavioral",
        "question": "Tell me about a mistake you made at work and what you learned from it.",
        "ideal_answer": (
            "I once pushed a change to a production ETL job without sufficient testing, which caused "
            "a data quality issue downstream. I immediately rolled back the change, root-caused the issue, "
            "and added automated tests and a staging environment check to prevent recurrence. I learned "
            "the importance of validating changes before production deployment."
        ),
        "keywords": ["mistake", "root cause", "rollback", "test", "learn", "prevent", "production"],
        "min_words": 35,
    },

    # ---------------- SQL ----------------
    {
        "id": "sql_01",
        "category": "SQL",
        "type": "technical",
        "question": "What is the difference between INNER JOIN and LEFT JOIN? Give an example use case.",
        "ideal_answer": (
            "An INNER JOIN returns only rows that have matching values in both tables, while a LEFT JOIN "
            "returns all rows from the left table plus matched rows from the right table, filling unmatched "
            "columns with NULL. For example, when joining an orders table to a customers table, a LEFT JOIN "
            "on customers ensures customers with no orders still appear in the result."
        ),
        "keywords": ["inner join", "left join", "matching", "null", "left table", "right table"],
        "min_words": 25,
    },
    {
        "id": "sql_02",
        "category": "SQL",
        "type": "technical",
        "question": "How would you find duplicate rows in a table using SQL?",
        "ideal_answer": (
            "I would group by the columns that define uniqueness and use HAVING COUNT(*) > 1 to identify "
            "groups with duplicates. Alternatively, I could use a window function like ROW_NUMBER() "
            "partitioned by those columns and filter rows where the row number is greater than 1."
        ),
        "keywords": ["group by", "having", "count", "row_number", "partition by", "duplicate"],
        "min_words": 20,
    },
    {
        "id": "sql_03",
        "category": "SQL",
        "type": "technical",
        "question": "Explain the difference between a clustered and a non-clustered index.",
        "ideal_answer": (
            "A clustered index determines the physical storage order of rows in a table, so there can only "
            "be one per table. A non-clustered index is a separate structure that stores pointers back to "
            "the actual rows, allowing multiple non-clustered indexes on the same table for faster lookups "
            "on different columns."
        ),
        "keywords": ["clustered index", "non-clustered", "physical order", "pointer", "lookup"],
        "min_words": 20,
    },

    # ---------------- Python ----------------
    {
        "id": "py_01",
        "category": "Python",
        "type": "technical",
        "question": "What is the difference between a list and a tuple in Python, and when would you use each?",
        "ideal_answer": (
            "A list is mutable, meaning its contents can be changed after creation, while a tuple is "
            "immutable. Lists are used when the collection may need to change, such as appending items, "
            "while tuples are used for fixed collections of values, like coordinates, and can be used as "
            "dictionary keys because they are hashable."
        ),
        "keywords": ["mutable", "immutable", "list", "tuple", "hashable", "dictionary key"],
        "min_words": 25,
    },
    {
        "id": "py_02",
        "category": "Python",
        "type": "technical",
        "question": "How does Python's garbage collection work, at a high level?",
        "ideal_answer": (
            "Python primarily uses reference counting, where each object tracks how many references point "
            "to it, and is deallocated once that count reaches zero. Python also has a cyclic garbage "
            "collector to detect and clean up reference cycles that reference counting alone cannot handle."
        ),
        "keywords": ["reference counting", "garbage collector", "cycle", "deallocate", "memory"],
        "min_words": 20,
    },
    {
        "id": "py_03",
        "category": "Python",
        "type": "technical",
        "question": "What are Python decorators and give an example of when you'd use one.",
        "ideal_answer": (
            "A decorator is a function that wraps another function to extend its behavior without modifying "
            "its source code. Common use cases include logging, timing execution, caching results, or "
            "enforcing authentication checks before a function runs."
        ),
        "keywords": ["decorator", "wrap", "function", "logging", "caching", "authentication"],
        "min_words": 20,
    },

    # ---------------- PySpark ----------------
    {
        "id": "spark_01",
        "category": "PySpark",
        "type": "technical",
        "question": "Explain the difference between a Spark transformation and an action.",
        "ideal_answer": (
            "Transformations, such as map, filter, or select, are lazy operations that build up a logical "
            "execution plan without immediately computing results. Actions, such as collect, count, or write, "
            "trigger the actual execution of the DAG and return or persist results."
        ),
        "keywords": ["transformation", "action", "lazy", "dag", "map", "filter", "collect", "execution plan"],
        "min_words": 20,
    },
    {
        "id": "spark_02",
        "category": "PySpark",
        "type": "technical",
        "question": "What is a shuffle in Spark and why is it expensive?",
        "ideal_answer": (
            "A shuffle occurs when data needs to be redistributed across partitions, such as during a "
            "groupBy or join. It is expensive because it involves disk I/O, network transfer between "
            "executors, and serialization, which can significantly slow down a job if not managed with "
            "proper partitioning."
        ),
        "keywords": ["shuffle", "partition", "groupby", "join", "network", "serialization", "disk i/o"],
        "min_words": 20,
    },
    {
        "id": "spark_03",
        "category": "PySpark",
        "type": "technical",
        "question": "How would you optimize a slow PySpark job processing a large healthcare dataset?",
        "ideal_answer": (
            "I would start by checking the Spark UI for skewed partitions and shuffle spill, then consider "
            "repartitioning or salting keys to fix data skew. I'd also cache intermediate results that are "
            "reused, use broadcast joins for small lookup tables, choose efficient file formats like Parquet, "
            "and tune executor memory and core allocation."
        ),
        "keywords": ["spark ui", "skew", "repartition", "broadcast join", "parquet", "cache", "executor"],
        "min_words": 30,
    },

    # ---------------- AWS / Cloud ----------------
    {
        "id": "aws_01",
        "category": "AWS",
        "type": "technical",
        "question": "What is the difference between Amazon S3 and Amazon EBS?",
        "ideal_answer": (
            "S3 is an object storage service designed for storing and retrieving any amount of data over "
            "the network, with high durability and used for things like data lakes. EBS is block storage "
            "attached to a single EC2 instance, used like a hard drive for that instance and offering lower "
            "latency for I/O-heavy workloads."
        ),
        "keywords": ["s3", "ebs", "object storage", "block storage", "ec2", "durability", "data lake"],
        "min_words": 20,
    },
    {
        "id": "aws_02",
        "category": "AWS",
        "type": "technical",
        "question": "How would you design a cost-efficient data pipeline using AWS Glue, EMR, and Athena?",
        "ideal_answer": (
            "I'd use AWS Glue for lightweight ETL and schema cataloging, EMR for heavier distributed "
            "processing with Spark on transient clusters to save cost, and Athena for ad-hoc SQL querying "
            "directly on data stored in S3 using the Glue Data Catalog, avoiding the need to keep a "
            "database running continuously."
        ),
        "keywords": ["glue", "emr", "athena", "s3", "data catalog", "transient cluster", "cost"],
        "min_words": 25,
    },
    {
        "id": "aws_03",
        "category": "AWS",
        "type": "technical",
        "question": "What is the purpose of IAM roles and why shouldn't you use root credentials for daily tasks?",
        "ideal_answer": (
            "IAM roles allow you to grant temporary, scoped permissions to users, services, or applications "
            "without sharing long-lived credentials. Using root credentials for daily tasks is risky because "
            "root has unrestricted access to the account, so if compromised it could lead to full account "
            "takeover; roles following least privilege reduce that blast radius."
        ),
        "keywords": ["iam", "role", "least privilege", "root", "temporary credentials", "permissions"],
        "min_words": 20,
    },

    # ---------------- Airflow / DataOps ----------------
    {
        "id": "airflow_01",
        "category": "Airflow",
        "type": "technical",
        "question": "What is a DAG in Airflow and how do you handle task failures within one?",
        "ideal_answer": (
            "A DAG, or Directed Acyclic Graph, defines a set of tasks and their dependencies with no cycles. "
            "To handle task failures, I use retries with exponential backoff, set up alerting through "
            "callbacks like on_failure_callback, and design idempotent tasks so reruns don't cause "
            "duplicate side effects."
        ),
        "keywords": ["dag", "dependency", "retry", "idempotent", "callback", "alert", "backoff"],
        "min_words": 20,
    },
    {
        "id": "airflow_02",
        "category": "Airflow",
        "type": "technical",
        "question": "How would you design an Airflow pipeline to process daily healthcare data with strict SLA requirements?",
        "ideal_answer": (
            "I'd design the DAG with clear task boundaries, use sensors or triggers to detect data "
            "availability, set SLA parameters on critical tasks with alerting, and add data quality checks "
            "between stages. I'd also use backfills carefully and ensure the pipeline is idempotent so "
            "reruns for a given date don't create duplicate or inconsistent data."
        ),
        "keywords": ["sla", "sensor", "data quality", "idempotent", "backfill", "alert", "trigger"],
        "min_words": 25,
    },

    # ---------------- System / Data Modeling ----------------
    {
        "id": "model_01",
        "category": "Data Modeling",
        "type": "technical",
        "question": "Explain the difference between a star schema and a snowflake schema.",
        "ideal_answer": (
            "A star schema has a central fact table connected directly to denormalized dimension tables, "
            "which is simple and fast to query. A snowflake schema normalizes those dimension tables into "
            "additional related tables, reducing redundancy but requiring more joins, which can slow down "
            "query performance."
        ),
        "keywords": ["star schema", "snowflake schema", "fact table", "dimension", "normalize", "denormalize"],
        "min_words": 20,
    },
    {
        "id": "model_02",
        "category": "Data Modeling",
        "type": "technical",
        "question": "How would you design a data quality audit process for a clinical/healthcare dataset?",
        "ideal_answer": (
            "I would define validation rules for completeness, uniqueness, referential integrity, and value "
            "ranges specific to clinical fields, then automate checks in the pipeline that flag or quarantine "
            "records failing those rules. I'd log metrics over time to detect drift, and set up alerting so "
            "the team is notified when data quality thresholds are breached."
        ),
        "keywords": ["data quality", "validation", "completeness", "referential integrity", "drift", "alert", "audit"],
        "min_words": 30,
    },

    # ---------------- Resume / Career ----------------
    {
        "id": "career_01",
        "category": "Career",
        "type": "behavioral",
        "question": "Why are you looking for a new role, and what are you looking for next?",
        "ideal_answer": (
            "I'm looking for a role where I can take on more ownership of end-to-end data pipelines and "
            "grow into more complex distributed systems and cloud architecture problems. I want to work on "
            "impactful data products, ideally continuing to combine strong engineering fundamentals with "
            "exposure to AI and analytics."
        ),
        "keywords": ["ownership", "growth", "impact", "cloud", "pipeline", "learn"],
        "min_words": 25,
    },
    {
        "id": "career_02",
        "category": "Career",
        "type": "behavioral",
        "question": "Walk me through a project you're proud of and the impact it had.",
        "ideal_answer": (
            "I built a data pipeline that automated ingestion and validation for a large dataset, reducing "
            "manual processing time significantly. It involved using PySpark for transformations, Airflow "
            "for orchestration, and AWS services for storage and querying, and it directly improved data "
            "reliability for downstream analytics teams."
        ),
        "keywords": ["pipeline", "automate", "impact", "pyspark", "airflow", "aws", "reliability"],
        "min_words": 30,
    },
]


for _q in QUESTION_BANK:
    _q.setdefault("level", "Experienced")
    _q.setdefault("track", "Data Engineer")


def get_categories():
    return sorted({q["category"] for q in QUESTION_BANK})


def get_questions(category=None):
    if category and category != "All":
        return [q for q in QUESTION_BANK if q["category"] == category]
    return list(QUESTION_BANK)
