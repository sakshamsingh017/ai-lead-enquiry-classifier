PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS programmes (
    programme_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    category TEXT,
    description TEXT,
    is_active INTEGER DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS routing_rules (
    rule_id INTEGER PRIMARY KEY AUTOINCREMENT,
    programme_id INTEGER,
    enquiry_type TEXT,
    priority TEXT CHECK(priority IN ('High', 'Medium', 'Low')),
    assigned_team TEXT NOT NULL,
    is_active INTEGER DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (programme_id) REFERENCES programmes(programme_id)
);

CREATE TABLE IF NOT EXISTS enquiries (
    enquiry_id INTEGER PRIMARY KEY AUTOINCREMENT,
    raw_text TEXT NOT NULL,
    source TEXT DEFAULT 'web_form',
    status TEXT DEFAULT 'received' CHECK(status IN ('received', 'processing', 'classified', 'assigned', 'closed')),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS leads (
    lead_id INTEGER PRIMARY KEY AUTOINCREMENT,
    enquiry_id INTEGER NOT NULL,
    programme_interest TEXT,
    location TEXT,
    urgency TEXT,
    contact_intent TEXT,
    enquiry_type TEXT,
    priority TEXT,
    llm_category TEXT,
    llm_rationale TEXT,
    suggested_owner TEXT,
    llm_model TEXT,
    confidence_score REAL,
    status TEXT DEFAULT 'new' CHECK(status IN ('new', 'assigned', 'contacted', 'converted', 'lost')),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (enquiry_id) REFERENCES enquiries(enquiry_id)
);

CREATE TABLE IF NOT EXISTS lead_assignments (
    assignment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    lead_id INTEGER NOT NULL,
    assigned_to TEXT NOT NULL,
    assigned_by TEXT DEFAULT 'system',
    assignment_reason TEXT,
    status TEXT DEFAULT 'pending' CHECK(status IN ('pending', 'accepted', 'rejected', 'completed')),
    assigned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (lead_id) REFERENCES leads(lead_id)
);

INSERT OR IGNORE INTO programmes (name, category, description) VALUES
('Data Science', 'Tech', 'Full stack Data Science programme'),
('Digital Marketing', 'Marketing', 'Digital Marketing and SEO programme'),
('Full Stack Development', 'Tech', 'MERN / Full Stack Web Development'),
('Business Analytics', 'Analytics', 'Business Analytics and Visualization'),
('AI & Machine Learning', 'Tech', 'Advanced AI and ML programme'),
('UI/UX Design', 'Design', 'User Interface and Experience Design');

INSERT OR IGNORE INTO routing_rules (programme_id, enquiry_type, priority, assigned_team) VALUES
(1, 'Course Enquiry', 'High', 'Data Science Sales Team'),
(1, 'Fees Enquiry', 'Medium', 'Data Science Counsellor'),
(2, 'Course Enquiry', 'High', 'Digital Marketing Sales Team'),
(2, 'Demo Request', 'High', 'Digital Marketing Demo Team'),
(3, 'Course Enquiry', 'High', 'Full Stack Sales Team'),
(4, 'Course Enquiry', 'Medium', 'Analytics Sales Team'),
(5, 'Course Enquiry', 'High', 'AI/ML Sales Team'),
(6, 'Course Enquiry', 'Medium', 'Design Sales Team');
