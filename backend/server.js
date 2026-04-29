const express = require('express')
const cors = require('cors')
const sqlite3 = require('sqlite3')
const bcrypt = require('bcryptjs')
const jwt = require('jsonwebtoken')

const app = express()
const port = 5000

app.use(cors())
app.use(express.json())

// Database
const db = new sqlite3.Database('./database.sqlite')

// Create tables
db.serialize(() => {
  db.run(`CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT UNIQUE,
    password TEXT,
    role TEXT,
    system TEXT
  )`)
  
  db.run(`CREATE TABLE IF NOT EXISTS projects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    location TEXT,
    progress INTEGER,
    budget REAL,
    spent REAL,
    startDate TEXT,
    endDate TEXT,
    manager TEXT,
    status TEXT,
    health TEXT
  )`)
  
  db.run(`CREATE TABLE IF NOT EXISTS workers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    role TEXT,
    salary REAL,
    phone TEXT,
    projectId INTEGER
  )`)
  
  db.run(`CREATE TABLE IF NOT EXISTS equipment (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    status TEXT,
    cost REAL,
    projectId INTEGER
  )`)
  
  db.run(`CREATE TABLE IF NOT EXISTS costs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    projectId INTEGER,
    type TEXT,
    amount REAL,
    date TEXT,
    description TEXT
  )`)
  
  db.run(`CREATE TABLE IF NOT EXISTS activity_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user TEXT,
    action TEXT,
    system TEXT,
    timestamp TEXT,
    details TEXT
  )`)
})

// API Routes
app.get('/api/projects', (req, res) => {
  db.all('SELECT * FROM projects', (err, rows) => {
    if (err) res.status(500).json({ error: err.message })
    else res.json(rows)
  })
})

app.post('/api/projects', (req, res) => {
  const { name, location, budget, endDate, manager } = req.body
  db.run(`INSERT INTO projects (name, location, budget, spent, startDate, endDate, manager, progress, status, health)
          VALUES (?, ?, ?, 0, date('now'), ?, ?, 0, 'active', 'good')`,
    [name, location, budget, endDate, manager],
    function(err) {
      if (err) res.status(500).json({ error: err.message })
      else res.json({ id: this.lastID })
    })
})

app.delete('/api/projects/:id', (req, res) => {
  db.run('DELETE FROM projects WHERE id = ?', req.params.id, (err) => {
    if (err) res.status(500).json({ error: err.message })
    else res.json({ message: 'deleted' })
  })
})

app.get('/api/workers', (req, res) => {
  db.all('SELECT * FROM workers', (err, rows) => {
    if (err) res.status(500).json({ error: err.message })
    else res.json(rows)
  })
})

app.post('/api/workers', (req, res) => {
  const { name, role, salary, phone, projectId } = req.body
  db.run(`INSERT INTO workers (name, role, salary, phone, projectId) VALUES (?, ?, ?, ?, ?)`,
    [name, role, salary, phone, projectId],
    function(err) {
      if (err) res.status(500).json({ error: err.message })
      else res.json({ id: this.lastID })
    })
})

app.delete('/api/workers/:id', (req, res) => {
  db.run('DELETE FROM workers WHERE id = ?', req.params.id, (err) => {
    if (err) res.status(500).json({ error: err.message })
    else res.json({ message: 'deleted' })
  })
})

app.get('/api/equipment', (req, res) => {
  db.all('SELECT * FROM equipment', (err, rows) => {
    if (err) res.status(500).json({ error: err.message })
    else res.json(rows)
  })
})

app.post('/api/equipment', (req, res) => {
  const { name, cost, projectId } = req.body
  db.run(`INSERT INTO equipment (name, status, cost, projectId) VALUES (?, 'operational', ?, ?)`,
    [name, cost, projectId],
    function(err) {
      if (err) res.status(500).json({ error: err.message })
      else res.json({ id: this.lastID })
    })
})

app.delete('/api/equipment/:id', (req, res) => {
  db.run('DELETE FROM equipment WHERE id = ?', req.params.id, (err) => {
    if (err) res.status(500).json({ error: err.message })
    else res.json({ message: 'deleted' })
  })
})

app.get('/api/costs', (req, res) => {
  db.all('SELECT * FROM costs', (err, rows) => {
    if (err) res.status(500).json({ error: err.message })
    else res.json(rows)
  })
})

app.post('/api/costs', (req, res) => {
  const { projectId, type, amount, description } = req.body
  db.run(`INSERT INTO costs (projectId, type, amount, date, description) VALUES (?, ?, ?, date('now'), ?)`,
    [projectId, type, amount, description],
    function(err) {
      if (err) res.status(500).json({ error: err.message })
      else {
        // Update project spent
        db.run('UPDATE projects SET spent = spent + ?, progress = MIN(ROUND((spent + ?) / budget * 100), 100) WHERE id = ?',
          [amount, amount, projectId])
        res.json({ id: this.lastID })
      }
    })
})

app.get('/api/activity-log', (req, res) => {
  db.all('SELECT * FROM activity_log ORDER BY id DESC LIMIT 100', (err, rows) => {
    if (err) res.status(500).json({ error: err.message })
    else res.json(rows)
  })
})

app.post('/api/activity-log', (req, res) => {
  const { user, action, system, details } = req.body
  db.run(`INSERT INTO activity_log (user, action, system, timestamp, details) VALUES (?, ?, ?, datetime('now'), ?)`,
    [user, action, system, details],
    (err) => {
      if (err) res.status(500).json({ error: err.message })
      else res.json({ message: 'logged' })
    })
})

// Login
app.post('/api/login', (req, res) => {
  const { email, password } = req.body
  db.get('SELECT * FROM users WHERE email = ?', [email], (err, user) => {
    if (err || !user) res.status(401).json({ error: 'Invalid credentials' })
    else if (bcrypt.compareSync(password, user.password)) {
      const token = jwt.sign({ id: user.id, email: user.email }, 'secret_key', { expiresIn: '24h' })
      res.json({ token, user: { id: user.id, name: user.name, email: user.email, role: user.role, system: user.system } })
    } else res.status(401).json({ error: 'Invalid credentials' })
  })
})

// Insert default user
const hash = bcrypt.hashSync('123456', 10)
db.run(`INSERT OR IGNORE INTO users (id, name, email, password, role, system) VALUES (1, 'أحمد محمد', 'ahmed@construction.com', ?, 'admin', 'construction')`, [hash])

app.listen(port, () => {
  console.log(`🚀 Backend running on http://localhost:${port}`)
})
