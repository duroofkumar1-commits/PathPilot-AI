const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api'

export async function api(path, options = {}) {
  const response = await fetch(`${API_URL}${path}`, {
    ...options,
    headers: options.body instanceof FormData
      ? options.headers
      : { 'Content-Type': 'application/json', ...options.headers },
  })
  const data = await response.json().catch(() => ({}))
  if (!response.ok) throw new Error(data.detail || `Request failed (${response.status})`)
  return data
}

export const demoDashboard = {
  student: { name: 'Alex Morgan', program: 'Computer Science', semester: 'Semester 3', avatar: 'AM' },
  summary: { average_score: 76, assessments: 3, goals_completed: 1, goals_total: 3, weekly_study_hours: 18.5 },
  recent_assessments: [
    { id: 1, title: 'Data Structures Quiz', subject: 'Computer Science', score: 82, max_score: 100 },
    { id: 2, title: 'Python Fundamentals', subject: 'Programming', score: 76, max_score: 100 },
    { id: 3, title: 'Linear Algebra Test', subject: 'Mathematics', score: 69, max_score: 100 },
  ],
  goals: [
    { id: 1, title: 'Finish a Python mini project', category: 'Projects', completed: 0 },
    { id: 2, title: 'Revise data structures for 30 minutes', category: 'Study', completed: 1 },
    { id: 3, title: 'Update my technical resume', category: 'Career', completed: 0 },
  ],
  weekly_activity: [{day:'Mon',hours:2.2},{day:'Tue',hours:3.1},{day:'Wed',hours:1.4},{day:'Thu',hours:3.8},{day:'Fri',hours:2.6},{day:'Sat',hours:3.4},{day:'Sun',hours:2.0}],
}
