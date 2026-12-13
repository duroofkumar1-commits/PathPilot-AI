import { useEffect, useMemo, useState } from 'react'
import {
  Activity, ArrowDownRight, ArrowRight, ArrowUpRight, Award, BookOpen, BriefcaseBusiness,
  CalendarDays, Check, CheckCircle2, ChevronDown, ChevronRight, CircleHelp, Clock3,
  FileSearch, FileText, GraduationCap, LayoutDashboard, Lightbulb, Menu, MessageCircle,
  Plus, Search, Send, ShieldCheck, Sparkles, Target, TrendingUp, UploadCloud, X,
} from 'lucide-react'
import { api, demoDashboard } from './api'

const navItems = [
  { id: 'overview', label: 'Overview', icon: LayoutDashboard, section: 'Workspace' },
  { id: 'admissions', label: 'Admission assistant', icon: MessageCircle, section: 'AI tools', tag: 'AI' },
  { id: 'performance', label: 'Performance lab', icon: Activity, section: 'AI tools' },
  { id: 'careers', label: 'Career compass', icon: Target, section: 'AI tools' },
  { id: 'resume', label: 'Resume analyzer', icon: FileSearch, section: 'AI tools' },
  { id: 'goals', label: 'My goals', icon: CheckCircle2, section: 'Workspace' },
]

function App() {
  const [page, setPage] = useState('overview')
  const [dashboard, setDashboard] = useState(demoDashboard)
  const [apiOnline, setApiOnline] = useState(false)
  const [mobileOpen, setMobileOpen] = useState(false)
  const [toast, setToast] = useState('')

  useEffect(() => {
    api('/dashboard').then(data => { setDashboard(data); setApiOnline(true) }).catch(() => setApiOnline(false))
  }, [])

  function notify(message) {
    setToast(message)
    window.setTimeout(() => setToast(''), 3200)
  }
  function navigate(next) { setPage(next); setMobileOpen(false) }
  const current = navItems.find(item => item.id === page) || navItems[0]

  return (
    <div className="app-shell">
      {mobileOpen && <button className="mobile-scrim" aria-label="Close menu" onClick={() => setMobileOpen(false)} />}
      <aside className={`sidebar ${mobileOpen ? 'sidebar-open' : ''}`}>
        <div className="brand-lockup">
          <div className="brand-mark"><Sparkles size={21} strokeWidth={2.4} /></div>
          <div><div className="brand-name">pathpilot<span>ai</span></div><div className="brand-caption">YOUR GROWTH WORKSPACE</div></div>
          <button className="icon-btn sidebar-close" onClick={() => setMobileOpen(false)} aria-label="Close navigation"><X size={18}/></button>
        </div>
        <div className="workspace-switch">
          <div className="workspace-avatar">AM</div><div className="workspace-meta"><b>Alex's workspace</b><span>Student plan</span></div><ChevronDown size={15} className="muted-icon" />
        </div>
        {['Workspace', 'AI tools'].map(section => <div className="nav-section" key={section}>
          <div className="nav-section-title">{section}</div>
          {navItems.filter(item => item.section === section).map(item => {
            const Icon = item.icon
            return <button key={item.id} className={`nav-link ${page === item.id ? 'active' : ''}`} onClick={() => navigate(item.id)}>
              <Icon size={18} strokeWidth={1.8}/><span>{item.label}</span>{item.tag && <span className="nav-tag">{item.tag}</span>}
            </button>
          })}
        </div>)}
        <div className="sidebar-spacer" />
        <div className="mentor-card">
          <div className="mentor-orbit"><Lightbulb size={17}/></div>
          <b>Keep moving forward</b><p>Small, consistent steps build remarkable careers.</p>
          <button onClick={() => navigate('goals')}>View my goals <ArrowRight size={14}/></button>
        </div>
        <div className="sidebar-footer"><div className="profile-photo">AM</div><div className="profile-copy"><b>Alex Morgan</b><span>Computer Science · Sem 3</span></div><button className="icon-btn" aria-label="Profile options"><ChevronDown size={15}/></button></div>
      </aside>

      <main className="main-area">
        <header className="topbar">
          <div className="topbar-left"><button className="icon-btn mobile-menu" onClick={() => setMobileOpen(true)} aria-label="Open navigation"><Menu size={20}/></button><div className="breadcrumb">Workspace <ChevronRight size={14}/> <b>{current.label}</b></div></div>
          <div className="topbar-right"><div className={`connection-pill ${apiOnline ? 'online' : ''}`}><span/> {apiOnline ? 'Live data connected' : 'Demo preview'}</div><button className="icon-btn search-btn" aria-label="Search"><Search size={18}/></button><div className="top-avatar">AM</div></div>
        </header>

        {page === 'overview' && <DashboardPage data={dashboard} navigate={navigate} notify={notify} />}
        {page === 'admissions' && <AdmissionPage notify={notify} />}
        {page === 'performance' && <PerformancePage notify={notify} />}
        {page === 'careers' && <CareersPage notify={notify} />}
        {page === 'resume' && <ResumePage notify={notify} />}
        {page === 'goals' && <GoalsPage data={dashboard} setDashboard={setDashboard} notify={notify} />}
        <footer className="app-footer"><span>PathPilot AI <span className="footer-dot">·</span> Your next step, made clear.</span><span>Built for curious minds <Sparkles size={12}/></span></footer>
      </main>
      {toast && <div className="toast"><CheckCircle2 size={17}/>{toast}</div>}
    </div>
  )
}

function PageHeading({ eyebrow, title, subtitle, action }) {
  return <div className="page-heading"><div><div className="eyebrow">{eyebrow}</div><h1>{title}</h1><p>{subtitle}</p></div>{action}</div>
}

function DashboardPage({ data, navigate }) {
  const summary = data.summary || demoDashboard.summary
  const goals = data.goals || []
  const done = goals.filter(g => g.completed).length
  const activity = data.weekly_activity || demoDashboard.weekly_activity
  const maxHours = Math.max(...activity.map(x => x.hours), 1)
  return <div className="page-content">
    <PageHeading eyebrow="SUNDAY, YOUR PROGRESS AT A GLANCE" title={<>A little progress, <span className="text-gradient">every day.</span></>} subtitle="Your learning journey is taking shape. Here's where you stand today." action={<button className="secondary-btn" onClick={() => navigate('goals')}><CalendarDays size={16}/> Plan my week</button>} />
    <section className="welcome-banner"><div className="welcome-copy"><div className="welcome-label"><Sparkles size={14}/> YOUR WEEKLY CHECK-IN</div><h2>You're building momentum, Alex.</h2><p>You've logged <b>{summary.weekly_study_hours} hours</b> of focused study this week. Keep your rhythm going - consistency beats intensity.</p><button onClick={() => navigate('performance')}>Explore my progress <ArrowRight size={15}/></button></div><div className="banner-graphic"><div className="banner-ring ring-one"/><div className="banner-ring ring-two"/><div className="banner-orbit"><TrendingUp size={28}/></div><div className="banner-note note-top">+12% <span>this month</span></div><div className="banner-note note-bottom"><span className="note-dot"/>You're on track</div></div></section>
    <div className="section-heading"><div><h2>Your snapshot</h2><p>Key signals from your learning activity</p></div><span className="period-label">THIS SEMESTER <ChevronDown size={13}/></span></div>
    <div className="stats-grid">
      <StatCard label="Average score" value={`${summary.average_score}%`} change="+4.2%" detail="vs. last month" icon={Award} tone="violet" trend="up" />
      <StatCard label="Assessments" value={summary.assessments} detail="Completed so far" icon={BookOpen} tone="blue" />
      <StatCard label="Weekly study" value={`${summary.weekly_study_hours}h`} change="+2.5h" detail="vs. last week" icon={Clock3} tone="mint" trend="up" />
      <StatCard label="Goals completed" value={`${done}/${goals.length || summary.goals_total}`} detail="Your personal targets" icon={Target} tone="amber" />
    </div>
    <div className="dashboard-grid">
      <section className="panel activity-panel"><div className="panel-heading"><div><h3>Study activity</h3><p>Your focused hours over the last 7 days</p></div><button className="text-btn" onClick={() => navigate('performance')}>View insights <ArrowRight size={14}/></button></div><div className="chart-legend"><span><i/> Focused study hours</span><b>18.5h <small>total</small></b></div><div className="bar-chart">{activity.map((d, i) => <div className="bar-col" key={d.day}><div className="bar-track"><div className={`bar-fill ${i === 3 ? 'bar-highlight' : ''}`} style={{height:`${Math.max(8,(d.hours/maxHours)*100)}%`}}><span>{d.hours}h</span></div></div><small>{d.day}</small></div>)}</div></section>
      <section className="panel goals-panel"><div className="panel-heading"><div><h3>Today's focus</h3><p>Small steps add up</p></div><button className="round-icon" onClick={() => navigate('goals')} aria-label="Add or view goals"><ArrowUpRight size={16}/></button></div><div className="goal-progress"><div className="progress-copy"><b>{done} of {goals.length || summary.goals_total} completed</b><span>{Math.round(done/Math.max(1,goals.length || summary.goals_total)*100)}%</span></div><div className="progress-track"><div style={{width:`${done/Math.max(1,goals.length || summary.goals_total)*100}%`}}/></div></div><div className="goal-list">{goals.slice(0,3).map(goal => <div className="goal-row" key={goal.id}><span className={`goal-check ${goal.completed ? 'checked' : ''}`}>{goal.completed && <Check size={12}/>}</span><div><b className={goal.completed ? 'completed-text' : ''}>{goal.title}</b><small>{goal.category}</small></div><ChevronRight size={15}/></div>)}</div><button className="full-text-btn" onClick={() => navigate('goals')}>Manage all goals <ArrowRight size={14}/></button></section>
    </div>
    <div className="section-heading lower-heading"><div><h2>Pick up where you left off</h2><p>Tools designed to help you make your next move</p></div></div>
    <div className="quick-grid"><QuickTool icon={MessageCircle} tone="violet" title="Ask the admission guide" description="Get clarity on applications and scholarships." onClick={() => navigate('admissions')} /><QuickTool icon={Target} tone="mint" title="Explore career paths" description="Find roles that connect with your strengths." onClick={() => navigate('careers')} /><QuickTool icon={FileSearch} tone="amber" title="Review my resume" description="Get practical, skill-aware improvement tips." onClick={() => navigate('resume')} /></div>
    <div className="disclaimer-line"><ShieldCheck size={14}/> Insights are learning aids. Always verify admissions requirements with official institutions.</div>
  </div>
}

function StatCard({ label, value, change, detail, icon: Icon, tone, trend }) {
  return <div className="stat-card"><div className="stat-top"><span>{label}</span><div className={`stat-icon ${tone}`}><Icon size={18}/></div></div><div className="stat-value">{value}</div><div className="stat-bottom">{change && <span className="stat-change"><ArrowUpRight size={13}/>{change}</span>}<span>{detail}</span></div></div>
}
function QuickTool({ icon: Icon, tone, title, description, onClick }) { return <button className="quick-tool" onClick={onClick}><div className={`quick-icon ${tone}`}><Icon size={19}/></div><div><b>{title}</b><p>{description}</p></div><ArrowUpRight size={17} className="quick-arrow"/></button> }

function AdmissionPage({ notify }) {
  const [question, setQuestion] = useState('What documents do I need for a university scholarship?')
  const [messages, setMessages] = useState([{role:'assistant', text:'Hi Alex! I can help you make sense of admissions, scholarships, documents and language-test planning. What are you working towards?', topic:'Your admission guide'}])
  const [loading, setLoading] = useState(false)
  const suggestions = ['How do I check eligibility?', 'What documents are commonly needed?', 'How should I prepare for IELTS?', 'How can I find scholarships?']
  async function send(text = question) {
    if (!text.trim() || loading) return
    setMessages(prev => [...prev, {role:'user', text}]); setQuestion(''); setLoading(true)
    try { const result = await api('/admission-assistant', {method:'POST', body:JSON.stringify({question:text})}); setMessages(prev => [...prev, {role:'assistant', text:result.answer, topic:result.topic, confidence:result.confidence, source:result.source_note}]) }
    catch { setMessages(prev => [...prev, {role:'assistant', text:'The guidance service is not connected right now. Start the backend on port 8000, then try again. You can also review the admissions checklist in the project documentation.', topic:'Connection needed'}]) }
    finally { setLoading(false) }
  }
  return <div className="page-content tool-page"><PageHeading eyebrow="YOUR ADMISSION COPILOT" title={<>Make your next <span className="text-gradient">move clearer.</span></>} subtitle="A practical guide for applications, scholarships and study planning - grounded in a curated knowledge base." />
    <div className="assistant-layout"><section className="assistant-main panel"><div className="assistant-top"><div className="assistant-avatar"><Sparkles size={19}/></div><div><b>PathPilot Admission Guide</b><span><i/> Guidance library ready</span></div><div className="grounded-label"><ShieldCheck size={13}/> Grounded guidance</div></div><div className="chat-stream">{messages.map((m,i)=><div className={`chat-message ${m.role}`} key={i}><div className={`chat-avatar ${m.role}`}>{m.role === 'assistant' ? <Sparkles size={15}/> : 'AM'}</div><div className="chat-bubble-wrap">{m.topic && <div className="chat-topic">{m.topic}</div>}<div className="chat-bubble">{m.text}</div>{m.source && <small className="source-note">{m.source}</small>}</div></div>)}{loading && <div className="typing"><span/><span/><span/> Finding a helpful answer...</div>}</div><div className="chat-input-wrap"><textarea value={question} onChange={e=>setQuestion(e.target.value)} onKeyDown={e=>{if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();send()}}} placeholder="Ask about admissions, scholarships, documents..." rows="2"/><button className="send-btn" onClick={()=>send()} disabled={!question.trim()||loading}><Send size={16}/></button><div className="input-hint">Press Enter to send · Shift + Enter for a new line</div></div></section>
    <aside className="assistant-aside"><div className="panel aside-panel"><div className="aside-title"><Lightbulb size={17}/><h3>Try asking</h3></div><p>Start with one of these common questions.</p>{suggestions.map(s=><button className="suggestion-chip" onClick={()=>{setQuestion(s);send(s)}} key={s}>{s}<ArrowUpRight size={13}/></button>)}</div><div className="verify-card"><ShieldCheck size={19}/><b>Always verify the source</b><p>Admission criteria, fees and deadlines change. Confirm exact details on your university's official website before applying.</p></div></aside></div>
  </div>
}

function PerformancePage({ notify }) {
  const [form, setForm] = useState({study_hours:3, attendance:85, assignment_rate:.8, previous_score:70, sleep_hours:7})
  const [result, setResult] = useState(null); const [loading,setLoading]=useState(false)
  function update(k,v){setForm(p=>({...p,[k]:Number(v)}))}
  async function run(){setLoading(true);try{setResult(await api('/predict',{method:'POST',body:JSON.stringify(form)}))}catch{notify('Start the backend to run the performance model.')}finally{setLoading(false)}}
  return <div className="page-content tool-page"><PageHeading eyebrow="LEARNING ANALYTICS" title={<>Understand your <span className="text-gradient">learning rhythm.</span></>} subtitle="Explore how study habits, attendance and practice relate to a demonstration performance estimate." />
    <div className="performance-layout"><section className="panel form-panel"><div className="panel-heading"><div><h3>Your learning signals</h3><p>Adjust the inputs to explore a prediction</p></div><div className="model-pill"><Activity size={13}/> ML model</div></div><div className="range-field"><div><label>Focused study hours / day</label><b>{form.study_hours}h</b></div><input type="range" min="0" max="10" step="0.5" value={form.study_hours} onChange={e=>update('study_hours',e.target.value)}/><div className="range-ends"><span>0 hours</span><span>10 hours</span></div></div><div className="range-field"><div><label>Class attendance</label><b>{form.attendance}%</b></div><input type="range" min="0" max="100" step="1" value={form.attendance} onChange={e=>update('attendance',e.target.value)}/><div className="range-ends"><span>0%</span><span>100%</span></div></div><div className="range-field"><div><label>Assignments completed</label><b>{Math.round(form.assignment_rate*100)}%</b></div><input type="range" min="0" max="1" step="0.05" value={form.assignment_rate} onChange={e=>update('assignment_rate',e.target.value)}/><div className="range-ends"><span>0%</span><span>100%</span></div></div><div className="range-field"><div><label>Previous assessment score</label><b>{form.previous_score}%</b></div><input type="range" min="0" max="100" step="1" value={form.previous_score} onChange={e=>update('previous_score',e.target.value)}/><div className="range-ends"><span>0%</span><span>100%</span></div></div><div className="range-field"><div><label>Average sleep / night</label><b>{form.sleep_hours}h</b></div><input type="range" min="0" max="12" step="0.5" value={form.sleep_hours} onChange={e=>update('sleep_hours',e.target.value)}/><div className="range-ends"><span>0 hours</span><span>12 hours</span></div></div><button className="primary-btn full-btn" onClick={run} disabled={loading}>{loading?'Calculating...':'Generate my estimate'} <ArrowRight size={16}/></button></section>
    <section className="panel result-panel"><div className="result-panel-head"><div className="result-icon"><TrendingUp size={19}/></div><div><h3>Your learning outlook</h3><p>A snapshot based on the inputs</p></div></div>{result ? <><div className="result-score"><span>Predicted score</span><b>{result.predicted_score}<small>/100</small></b></div><div className={`risk-pill ${result.risk_level==='On track'?'low':result.risk_level==='At risk'?'high':'mid'}`}>{result.risk_level}</div><div className="recommendation-list"><h4>Suggested next steps</h4>{result.recommendations.map((r,i)=><div className="recommendation-row" key={i}><CheckCircle2 size={16}/><span>{r}</span></div>)}</div><small className="model-footnote">{result.disclaimer}</small></> : <div className="empty-result"><div className="empty-chart"><div/><div/><div/><div/><div/></div><h3>Your insight starts here</h3><p>Adjust your learning signals and generate an estimate to receive a practical study recommendation.</p><div className="empty-result-tip"><Lightbulb size={15}/> Use realistic inputs based on your recent routine.</div></div>}</section></div>
    <div className="notice-card"><ShieldCheck size={17}/><div><b>Transparent model, honest limitations</b><p>This demo uses linear regression trained on synthetic data to teach the workflow. It is not trained on real student records and must not be used for grading, admissions or high-stakes decisions.</p></div></div>
  </div>
}

const skillOptions = ['Python','JavaScript','React','Java','C++','SQL','Statistics','Machine Learning','Linux','Networking','HTML','CSS','Git','Docker','Figma','Data Analysis','Deep Learning','REST API']
function CareersPage({ notify }) {
  const [skills,setSkills]=useState(['Python','Java','C++','HTML','CSS']); const [interests,setInterests]=useState(['AI','web','research']); const [results,setResults]=useState([]); const [loading,setLoading]=useState(false)
  const interestOptions=['AI','web','data','security','design','research','automation','systems','product','business']
  function toggle(setter,item){setter(p=>p.includes(item)?p.filter(x=>x!==item):[...p,item])}
  async function getMatches(){setLoading(true);try{const data=await api('/career-recommendations',{method:'POST',body:JSON.stringify({skills,interests})});setResults(data.recommendations)}catch{notify('Career engine could not connect. Start the backend and try again.')}finally{setLoading(false)}}
  return <div className="page-content tool-page"><PageHeading eyebrow="CAREER DISCOVERY" title={<>Find a path that fits <span className="text-gradient">your strengths.</span></>} subtitle="Map the skills you already have to practical career directions and the gaps you can work on next." />
    <section className="panel career-input-panel"><div className="career-input-head"><div><h3>Build your skills profile</h3><p>Select skills you can currently demonstrate. Be honest - this makes the matches more useful.</p></div><div className="profile-strength"><b>{skills.length}</b><span>skills selected</span></div></div><h4>Technical skills</h4><div className="chip-picker">{skillOptions.map(s=><button key={s} className={`pick-chip ${skills.includes(s)?'selected':''}`} onClick={()=>toggle(setSkills,s)}>{skills.includes(s)&&<Check size={12}/>} {s}</button>)}</div><div className="chip-divider"/><h4>What interests you?</h4><div className="chip-picker">{interestOptions.map(s=><button key={s} className={`pick-chip ${interests.includes(s)?'selected':''}`} onClick={()=>toggle(setInterests,s)}>{interests.includes(s)&&<Check size={12}/>} {s}</button>)}</div><button className="primary-btn" onClick={getMatches} disabled={loading}>{loading?'Finding matches...':'Explore my career matches'} <Sparkles size={16}/></button></section>
    {results.length>0 && <section className="career-results"><div className="section-heading"><div><h2>Your suggested directions</h2><p>Explainable matches based on selected skills and interests</p></div><span className="result-count">{results.length} pathways</span></div><div className="career-grid">{results.map((c,i)=><CareerCard key={c.title} career={c} rank={i+1}/>)}</div></section>}
    {results.length===0 && <div className="career-prompt"><div className="career-prompt-icon"><Target size={22}/></div><div><b>Your next chapter starts with a skill.</b><p>Choose your skills and interests above to reveal career paths, missing skills and a 3-step starter roadmap.</p></div></div>}
  </div>
}
function CareerCard({career,rank}){const [expanded,setExpanded]=useState(false);return <article className="panel career-card"><div className="career-card-top"><span className="career-category">{career.category}</span><span className="career-rank">#{rank}</span></div><h3>{career.title}</h3><p>{career.description}</p><div className="match-meter"><div><span>Profile match</span><b>{career.match_score}%</b></div><div className="progress-track"><div style={{width:`${career.match_score}%`}}/></div></div><div className="career-skills"><b>Skills you have</b><div className="skill-pills">{career.matched_skills.length?career.matched_skills.map(s=><span key={s}>{s}</span>):<small>No direct matches yet - every path has a starting point.</small>}</div></div><div className="career-skills missing"><b>Skills to explore</b><div className="skill-pills">{career.skill_gaps.slice(0,3).map(s=><span key={s}>{s}</span>)}</div></div>{expanded&&<div className="career-roadmap"><b>Starter roadmap</b>{career.roadmap.map((s,i)=><div key={i}><span>{i+1}</span>{s}</div>)}</div>}<button className="full-text-btn" onClick={()=>setExpanded(!expanded)}>{expanded?'Hide roadmap':'View 3-step roadmap'} <ArrowRight size={14}/></button></article>}

function ResumePage({ notify }) {
  const [file,setFile]=useState(null); const [result,setResult]=useState(null); const [loading,setLoading]=useState(false)
  async function analyze(){if(!file){notify('Choose a resume file first.');return}const form=new FormData();form.append('file',file);setLoading(true);try{setResult(await api('/resume/analyze',{method:'POST',body:form}))}catch(e){notify(e.message||'Resume analysis failed.')}finally{setLoading(false)}}
  return <div className="page-content tool-page"><PageHeading eyebrow="CAREER READINESS" title={<>Make your resume <span className="text-gradient">work harder.</span></>} subtitle="Get a practical skills and structure review before you send your resume to an opportunity." />
    <div className="resume-layout"><section className="panel upload-panel"><div className="upload-icon"><UploadCloud size={23}/></div><h3>Upload your resume</h3><p>Share a text-based PDF, DOCX or TXT file. Your file is processed by this backend for this request only and is not saved to the database.</p><label className="drop-zone"><input type="file" accept=".pdf,.docx,.txt" onChange={e=>{setFile(e.target.files?.[0]||null);setResult(null)}}/><FileText size={23}/><b>{file?file.name:'Choose a file or drag it here'}</b><span>{file?`${(file.size/1024).toFixed(0)} KB · Ready to analyze`:'PDF, DOCX or TXT · 5 MB max'}</span><em>Browse files</em></label><button className="primary-btn full-btn" onClick={analyze} disabled={loading||!file}>{loading?'Analyzing resume...':'Analyze my resume'} <ArrowRight size={16}/></button><div className="privacy-note"><ShieldCheck size={14}/> Your uploaded file is not written to permanent storage by this demo.</div></section>
    <section className="panel resume-explainer"><div className="resume-explainer-icon"><FileSearch size={20}/></div><h3>What you'll get</h3><div className="explainer-row"><span>01</span><div><b>Skill extraction</b><p>Identify technical skills found in your resume text.</p></div></div><div className="explainer-row"><span>02</span><div><b>Structure check</b><p>Look for common sections such as education, projects and skills.</p></div></div><div className="explainer-row"><span>03</span><div><b>Actionable suggestions</b><p>Spot ways to improve clarity, evidence and role alignment.</p></div></div><div className="resume-tip"><Lightbulb size={15}/> Use a resume with selectable text for the best extraction results.</div></section></div>
    {result&&<section className="panel resume-results"><div className="panel-heading"><div><h3>Your resume review</h3><p>{result.word_count} words detected · {result.sections_found.length} common sections found</p></div><span className="heuristic-tag">Heuristic review</span></div><div className="resume-score-row"><div className="resume-score"><b>{result.ats_readiness_score}</b><span>/ 100</span></div><div><b>Readiness checklist score</b><p>This reflects visible skills and structure signals - not a real ATS ranking.</p></div></div><div className="resume-result-grid"><div><h4>Detected skills</h4><div className="skill-pills">{result.detected_skills.length?result.detected_skills.map(s=><span key={s}>{s}</span>):<small>No known skill terms were detected.</small>}</div></div><div><h4>Suggestions</h4>{result.suggestions.map((s,i)=><div className="recommendation-row" key={i}><CheckCircle2 size={15}/><span>{s}</span></div>)}</div></div><small className="model-footnote">{result.disclaimer}</small></section>}
  </div>
}

function GoalsPage({ data, setDashboard, notify }) {
  const [goals,setGoals]=useState(data.goals||[]); const [title,setTitle]=useState(''); const [category,setCategory]=useState('Learning'); const [busy,setBusy]=useState(false)
  useEffect(()=>{setGoals(data.goals||[])},[data.goals])
  async function add(){if(!title.trim())return;setBusy(true);try{const g=await api('/goals',{method:'POST',body:JSON.stringify({title,category})});const next=[g,...goals];setGoals(next);setDashboard(d=>({...d,goals:next}));setTitle('');notify('Goal added to your plan.')}catch{notify('Connect the backend to save goals.')}finally{setBusy(false)}}
  async function toggle(goal){try{const updated=await api(`/goals/${goal.id}`,{method:'PATCH'});const next=goals.map(g=>g.id===goal.id?updated:g);setGoals(next);setDashboard(d=>({...d,goals:next}));}catch{notify('Connect the backend to update saved goals.')}}
  const completed=goals.filter(g=>g.completed).length
  return <div className="page-content tool-page"><PageHeading eyebrow="PERSONAL ACTION PLAN" title={<>Turn intention into <span className="text-gradient">action.</span></>} subtitle="Keep your learning, project and career targets visible - then build a repeatable routine." /><div className="goals-layout"><section className="panel goals-board"><div className="goals-board-head"><div><h3>Your goals</h3><p>{completed} of {goals.length} completed</p></div><div className="goal-big-count">{Math.round(completed/Math.max(1,goals.length)*100)}<small>%</small></div></div><div className="progress-track"><div style={{width:`${completed/Math.max(1,goals.length)*100}%`}}/></div><div className="full-goals-list">{goals.map(g=><button key={g.id} className="full-goal-row" onClick={()=>toggle(g)}><span className={`goal-check ${g.completed?'checked':''}`}>{g.completed&&<Check size={12}/>}</span><span className="goal-row-main"><b className={g.completed?'completed-text':''}>{g.title}</b><small>{g.category}</small></span><span className={`goal-status ${g.completed?'done':''}`}>{g.completed?'Completed':'In progress'}</span></button>)}</div></section><section className="panel add-goal-panel"><div className="add-goal-icon"><Plus size={18}/></div><h3>Add a new goal</h3><p>Choose one clear next action. You can always refine it later.</p><label>Goal title<input value={title} onChange={e=>setTitle(e.target.value)} placeholder="e.g. Build a portfolio project" maxLength="160"/></label><label>Category<select value={category} onChange={e=>setCategory(e.target.value)}><option>Learning</option><option>Projects</option><option>Career</option><option>Wellbeing</option></select></label><button className="primary-btn full-btn" onClick={add} disabled={busy||!title.trim()}>{busy?'Saving...':'Add to my goals'} <Plus size={16}/></button></section></div></div>
}

export default App
