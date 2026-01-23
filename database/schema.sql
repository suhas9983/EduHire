CREATE TABLE students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    password VARCHAR(200),
    branch VARCHAR(100),
    skills TEXT,
    cgpa FLOAT
);

CREATE TABLE companies (
    id SERIAL PRIMARY KEY,
    name VARCHAR(150),
    email VARCHAR(100) UNIQUE,
    password VARCHAR(200),
    location VARCHAR(100)
);

CREATE TABLE jobs (
    id SERIAL PRIMARY KEY,
    title VARCHAR(150),
    description TEXT,
    required_skills TEXT,
    min_cgpa FLOAT,
    company_id INTEGER REFERENCES companies(id)
);

CREATE TABLE applications (
    id SERIAL PRIMARY KEY,
    student_id INTEGER REFERENCES students(id),
    job_id INTEGER REFERENCES jobs(id),
    status VARCHAR(50)
);


CREATE TABLE skills (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    level VARCHAR(50),
    student_id INTEGER REFERENCES students(id)
);
