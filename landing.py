"""Premium landing page for the existing Streamlit interview application."""

import streamlit as st
import streamlit.components.v1 as components


LANDING_HTML = r"""
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>AI Interview Copilot</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <style>
    :root{--blue:#2563eb;--blue-dark:#1d4ed8;--navy:#0f172a;--slate:#64748b;--line:#e2e8f0;--soft:#f8fbff}
    *{box-sizing:border-box}
    html{scroll-behavior:smooth}
    body{margin:0;font-family:"Manrope",Arial,sans-serif;color:var(--navy);background:#fff;-webkit-font-smoothing:antialiased}
    a{text-decoration:none;color:inherit}
    button{font:inherit}
    .container{width:min(1160px,calc(100% - 48px));margin-inline:auto}
    .nav{position:sticky;top:0;z-index:50;height:76px;border-bottom:1px solid rgba(226,232,240,.9);background:rgba(255,255,255,.96);backdrop-filter:blur(14px)}
    .nav-inner{height:100%;display:flex;align-items:center;justify-content:space-between}
    .brand{display:inline-flex;align-items:center;gap:10px;font-size:18px;font-weight:800;letter-spacing:-.3px}
    .brand-mark{width:38px;height:38px;border-radius:11px;background:var(--blue);display:grid;place-items:center;box-shadow:0 8px 20px rgba(37,99,235,.18)}
    .brand-mark svg{width:21px;height:21px}
    .nav-links{display:flex;align-items:center;gap:30px;font-size:14px;font-weight:700;color:#475569}
    .nav-links a:hover{color:var(--blue)}
    .btn{min-height:48px;border:1px solid transparent;border-radius:10px;padding:0 20px;display:inline-flex;align-items:center;justify-content:center;gap:9px;font-weight:800;font-size:14px;cursor:pointer;transition:.18s ease}
    .btn:hover{transform:translateY(-2px)}
    .btn-primary{color:#fff;background:var(--blue);box-shadow:0 10px 24px rgba(37,99,235,.18)}
    .btn-primary:hover{background:var(--blue-dark);box-shadow:0 14px 28px rgba(37,99,235,.24)}
    .btn-secondary{color:var(--navy);background:#fff;border-color:var(--line)}
    .btn-secondary:hover{border-color:#bfdbfe;box-shadow:0 10px 24px rgba(15,23,42,.06)}
    .menu-button{display:none;width:44px;height:44px;border:1px solid var(--line);border-radius:9px;background:#fff;align-items:center;justify-content:center;cursor:pointer}
    section{scroll-margin-top:76px}
    .hero{overflow:hidden;background:linear-gradient(180deg,#fff 0%,#fff 72%,#f8fbff 100%)}
    .hero-inner{min-height:660px;display:grid;grid-template-columns:.92fr 1.08fr;gap:58px;align-items:center;padding-top:54px;padding-bottom:64px}
    .badge{display:inline-flex;align-items:center;gap:9px;height:34px;padding:0 12px;border:1px solid #dbeafe;border-radius:999px;background:#f8fbff;color:#3b628e;font-size:11px;font-weight:800;letter-spacing:.08em}
    .badge-dot{width:7px;height:7px;border-radius:50%;background:var(--blue);box-shadow:0 0 0 4px #dbeafe}
    h1{margin:22px 0 20px;font-size:62px;line-height:1.04;letter-spacing:-3.2px;font-weight:800}
    h1 span{color:var(--blue)}
    .hero-copy{max-width:590px;margin:0;color:var(--slate);font-size:18px;line-height:1.75}
    .hero-actions{display:flex;gap:12px;margin-top:30px}
    .preview{position:relative}
    .preview::before{content:"";position:absolute;width:420px;height:420px;border-radius:50%;right:-55px;bottom:-80px;background:#eff6ff;z-index:-1}
    .browser{overflow:hidden;border:1px solid #dbe3ef;border-radius:16px;background:#fff;box-shadow:0 28px 70px rgba(15,23,42,.14)}
    .browser-bar{height:54px;padding:0 16px;border-bottom:1px solid var(--line);display:flex;align-items:center;justify-content:space-between;background:#fbfdff}
    .window-title{display:flex;align-items:center;gap:9px;font-size:12px;font-weight:800}
    .dots{display:flex;gap:5px}.dots i{width:7px;height:7px;border-radius:50%;background:#cbd5e1}
    .status{font-size:10px;font-weight:800;color:#166534;background:#dcfce7;border-radius:999px;padding:7px 9px}
    .session-grid{display:grid;grid-template-columns:1.1fr .9fr;gap:10px;padding:12px;background:#f8fafc}
    .video-card{height:224px;border:1px solid var(--line);border-radius:10px;position:relative;overflow:hidden;background:linear-gradient(145deg,#17233a,#0f172a)}
    .video-card::before{content:"";position:absolute;width:154px;height:154px;border-radius:50%;left:50%;bottom:-88px;transform:translateX(-50%);background:#334155}
    .avatar-head{position:absolute;width:62px;height:62px;border-radius:50%;background:#dbeafe;left:50%;top:55px;transform:translateX(-50%);z-index:2}
    .avatar-head::before{content:"";position:absolute;width:36px;height:36px;border:4px solid #93c5fd;border-bottom:0;border-radius:50%;left:9px;top:-13px}
    .avatar-head::after{content:"";position:absolute;width:8px;height:8px;border-radius:50%;background:#1e293b;left:16px;top:27px;box-shadow:20px 0 #1e293b}
    .video-label{position:absolute;left:10px;bottom:9px;z-index:3;padding:5px 7px;border-radius:5px;background:rgba(15,23,42,.72);color:#fff;font-size:9px;font-weight:800}
    .details-card{padding:14px;border:1px solid var(--line);border-radius:10px;background:#fff}
    .details-card small{color:var(--blue);font-size:9px;font-weight:800;letter-spacing:.07em}
    .details-card h3{margin:8px 0 12px;font-size:13px}
    .detail-row{display:flex;align-items:center;gap:8px;margin:9px 0;color:#475569;font-size:10px;font-weight:700}
    .detail-row i{width:8px;height:8px;border-radius:50%;background:#60a5fa}
    .question-card{margin:0 12px 12px;padding:13px;border:1px solid var(--line);border-radius:10px;background:#fff}
    .question-card small{color:var(--blue);font-size:9px;font-weight:800}
    .question-card p{margin:7px 0 0;font-size:11px;line-height:1.55;font-weight:700}
    .score-preview{position:absolute;right:-24px;bottom:-34px;width:180px;padding:13px;border:1px solid #dbe3ef;border-radius:12px;background:#fff;box-shadow:0 18px 40px rgba(15,23,42,.14)}
    .score-preview small{color:var(--slate);font-size:9px;font-weight:800}
    .score-preview strong{display:block;margin-top:6px;font-size:13px}
    .section{padding:104px 0}.section-alt{background:var(--soft)}
    .section-head{max-width:720px;margin:0 auto 48px;text-align:center}
    .section-head h2{margin:0 0 14px;font-size:44px;line-height:1.12;letter-spacing:-2.2px}
    .section-head p{margin:0;color:var(--slate);font-size:17px;line-height:1.7}
    .feature-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
    .card{min-height:220px;padding:28px;border:1px solid var(--line);border-radius:14px;background:#fff;transition:.22s ease}
    .card:hover{transform:translateY(-5px);border-color:#cbd5e1;box-shadow:0 16px 36px rgba(15,23,42,.07)}
    .icon-box{width:44px;height:44px;margin-bottom:20px;border-radius:10px;background:#eff6ff;color:var(--blue);display:grid;place-items:center}
    .icon-box svg{width:21px;height:21px}
    .card h3{margin:0 0 10px;font-size:18px;letter-spacing:-.4px}
    .card p{margin:0;color:var(--slate);font-size:14px;line-height:1.7}
    .card ul{margin:12px 0 0;padding:0;list-style:none;color:var(--slate);font-size:13px;line-height:1.75}
    .card li::before{content:"•";color:var(--blue);margin-right:8px}
    .process{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
    .step{position:relative;padding:24px;border:1px solid var(--line);border-radius:14px;background:#fff}
    .step-num{width:42px;height:42px;margin-bottom:18px;border-radius:10px;background:var(--blue);color:#fff;display:grid;place-items:center;font-size:13px;font-weight:800;box-shadow:0 8px 18px rgba(37,99,235,.16)}
    .step small{color:var(--blue);font-size:10px;font-weight:800;letter-spacing:.08em}
    .step h3{margin:8px 0 9px;font-size:17px}
    .step p{margin:0;color:var(--slate);font-size:13px;line-height:1.65}
    .about-layout{display:grid;grid-template-columns:.9fr 1.1fr;gap:64px;align-items:center}
    .about-copy h2{margin:0 0 16px;font-size:44px;line-height:1.12;letter-spacing:-2px}
    .about-copy p{margin:0;color:var(--slate);font-size:16px;line-height:1.75}
    .check-list{list-style:none;margin:24px 0 0;padding:0}
    .check-list li{display:flex;align-items:center;gap:10px;margin:12px 0;font-size:14px;font-weight:700}
    .check{width:22px;height:22px;border-radius:50%;background:#dbeafe;color:var(--blue);display:grid;place-items:center;font-size:12px}
    .score-card{border:1px solid #dbe3ef;border-radius:16px;background:#fff;padding:18px;box-shadow:0 24px 60px rgba(15,23,42,.1)}
    .score-card-head{display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid var(--line);padding-bottom:14px}
    .score-card-head h3{margin:0;font-size:16px}
    .sample-tag{padding:5px 8px;border-radius:6px;background:#eff6ff;color:var(--blue);font-size:9px;font-weight:800}
    .metric-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:12px 0}
    .metric{padding:10px;border:1px solid var(--line);border-radius:8px}
    .metric span{display:block;color:var(--slate);font-size:9px}.metric strong{display:block;margin-top:5px;font-size:12px}
    .feedback-box{padding:12px;border:1px solid var(--line);border-radius:8px}
    .feedback-box h4{margin:0 0 8px;font-size:10px}.feedback-box p{margin:0;color:var(--slate);font-size:9px;line-height:1.55}
    .skills-box{margin-top:10px;padding:12px;border:1px solid #dbeafe;border-radius:8px;background:#f8fbff}
    .skills-box h4{margin:0 0 8px;font-size:10px}.tags{display:flex;flex-wrap:wrap;gap:6px}.tags span{padding:6px 8px;border-radius:6px;background:#eff6ff;color:#1d4ed8;font-size:8px;font-weight:800}
    .cta{padding:84px 0;background:#fff}
    .cta-box{min-height:320px;padding:48px 24px;border-radius:18px;background:linear-gradient(135deg,#1d4ed8,#2563eb 60%,#3b82f6);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:#fff;position:relative;overflow:hidden}
    .cta-box h2{position:relative;z-index:2;margin:0 0 14px;font-size:46px;line-height:1.1;letter-spacing:-2px}
    .cta-box p{position:relative;z-index:2;max-width:650px;margin:0 0 24px;color:#dbeafe;line-height:1.7}
    .cta-box .btn-primary{position:relative;z-index:2;background:#fff;color:#1d4ed8}
    footer{border-top:1px solid var(--line);background:#fbfdff}
    .footer-main{min-height:150px;display:flex;align-items:center;justify-content:space-between}
    .footer-brand p{margin:8px 0 0;color:var(--slate);font-size:12px}
    .footer-links{display:flex;gap:28px;color:#475569;font-size:13px;font-weight:700}
    .footer-bottom{height:62px;border-top:1px solid var(--line);display:flex;align-items:center;color:#94a3b8;font-size:11px}
    @media(max-width:980px){
      .container{width:min(100% - 36px,900px)}
      .nav-links{display:none;position:absolute;left:18px;right:18px;top:68px;padding:16px;border:1px solid var(--line);border-radius:12px;background:#fff;box-shadow:0 16px 40px rgba(15,23,42,.1);flex-direction:column;align-items:stretch}
      .nav-links.open{display:flex}.nav-links a{padding:12px 8px}.nav-action{display:none}.menu-button{display:flex}
      .hero-inner{grid-template-columns:1fr;padding-top:48px}.hero-copy{max-width:680px}.preview{max-width:680px;width:100%;margin:10px auto 0}
      .feature-grid{grid-template-columns:repeat(2,1fr)}.process{grid-template-columns:repeat(2,1fr)}.about-layout{grid-template-columns:1fr}
    }
    @media(max-width:700px){
      .container{width:calc(100% - 32px)}.nav{height:68px}.brand{font-size:16px}.brand-mark{width:34px;height:34px}
      .hero-inner{min-height:auto;gap:38px;padding-top:38px;padding-bottom:52px}h1{font-size:43px;line-height:1.06;letter-spacing:-2.2px}.hero-copy{font-size:16px}
      .hero-actions{flex-direction:column}.hero-actions .btn{width:100%}.session-grid{grid-template-columns:1fr}.details-card{display:none}.video-card{height:190px}
      .score-preview{right:-10px;bottom:-40px}.section{padding:78px 0}.section-head{margin-bottom:34px}.section-head h2,.about-copy h2{font-size:34px;letter-spacing:-1.5px}.section-head p{font-size:15px}
      .feature-grid,.process,.metric-grid{grid-template-columns:1fr}.card{min-height:auto}.cta-box{min-height:360px}.cta-box h2{font-size:36px}
      .footer-main{min-height:190px;flex-direction:column;align-items:flex-start;justify-content:center;gap:24px}.footer-links{flex-wrap:wrap;gap:18px}
    }
  </style>
</head>
<body>
  <header class="nav">
    <div class="container nav-inner">
      <a class="brand" href="#home" aria-label="AI Interview Copilot home">
        <span class="brand-mark"><svg viewBox="0 0 24 24" fill="none"><path d="M7.5 7.5h9v9h-9z" stroke="white" stroke-width="1.7"/><path d="M12 3v4.5M12 16.5V21M3 12h4.5M16.5 12H21" stroke="white" stroke-width="1.7" stroke-linecap="round"/><circle cx="12" cy="12" r="2" fill="white"/></svg></span>
        AI Interview Copilot
      </a>
      <nav class="nav-links" id="navLinks" aria-label="Main navigation">
        <a href="#home">Home</a><a href="#features">Features</a><a href="#how">How It Works</a><a href="#about">About</a>
      </nav>
      <div class="nav-action"></div>
      <button class="menu-button" id="menuButton" aria-label="Open navigation" aria-expanded="false"><svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M4 7h16M4 12h16M4 17h16" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/></svg></button>
    </div>
  </header>
  <main>
    <section class="hero" id="home">
      <div class="container hero-inner">
        <div>
          <div class="badge"><span class="badge-dot"></span> AI-POWERED INTERVIEW PREPARATION</div>
          <h1>Prepare Smarter. Interview Better. <span>Get Hired Faster.</span></h1>
          <p class="hero-copy">Your AI-powered interview preparation companion. Analyze your resume, practise realistic interviews and receive personalized feedback to improve your technical and communication skills.</p>
          <div class="hero-actions">
            <a class="btn btn-secondary" href="#features">Explore Features</a>
          </div>
        </div>
        <div class="preview" aria-label="AI interviewer and scorecard product preview">
          <div class="browser">
            <div class="browser-bar"><div class="window-title"><span class="dots"><i></i><i></i><i></i></span>AI Interview Session</div><div class="status">Session ready</div></div>
            <div class="session-grid">
              <div class="video-card"><div class="avatar-head"></div><span class="video-label">AI Interviewer</span></div>
              <div class="details-card"><small>INTERVIEW PROFILE</small><h3>Role-based practice</h3><div class="detail-row"><i></i>Resume-tailored questions</div><div class="detail-row"><i></i>Video or text mode</div><div class="detail-row"><i></i>Answer evaluation</div></div>
            </div>
            <div class="question-card"><small>INTERVIEW QUESTION</small><p>Explain a challenging project and your individual contribution.</p></div>
          </div>
          <div class="score-preview"><small>Interview scorecard</small><strong>Detailed feedback by answer</strong></div>
        </div>
      </div>
    </section>

    <section class="section" id="features">
      <div class="container">
        <div class="section-head"><h2>Everything needed for focused interview preparation.</h2><p>Use the same resume, AI, video, and scoring capabilities built into the application.</p></div>
        <div class="feature-grid">
          <article class="card"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><path d="M6 3h9l3 3v15H6V3Z" stroke="currentColor" stroke-width="1.8"/><path d="M15 3v4h4M9 12h6M9 16h6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>AI Resume Analysis</h3><ul><li>Upload your resume</li><li>Extract technical skills</li><li>Identify strengths and knowledge gaps</li><li>Recommend relevant interview topics</li></ul></article>
          <article class="card"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><rect x="4" y="5" width="16" height="14" rx="3" stroke="currentColor" stroke-width="1.8"/><path d="M9 10h6M9 14h4" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>AI Mock Interviews</h3><ul><li>Practise for a job-specific role</li><li>Answer technical and behavioural questions</li><li>Use a realistic interview flow</li></ul></article>
          <article class="card"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><rect x="3" y="6" width="13" height="12" rx="2" stroke="currentColor" stroke-width="1.8"/><path d="m16 10 5-3v10l-5-3" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg></div><h3>AI Video Interviewer</h3><p>Use the Beyond Presence video integration for a more realistic interview experience, with a text interview available as an alternative.</p></article>
          <article class="card"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><path d="M5 4h14v12H9l-4 4V4Z" stroke="currentColor" stroke-width="1.8"/><path d="M9 8h6M9 12h4" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>Intelligent Feedback</h3><ul><li>Evaluate interview answers</li><li>Identify missing concepts</li><li>Provide improvement suggestions</li></ul></article>
          <article class="card"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><circle cx="12" cy="12" r="9" stroke="currentColor" stroke-width="1.8"/><path d="M12 7v5l3 2" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>Interview Scorecard</h3><ul><li>Review performance scores</li><li>Read per-answer evaluation</li><li>Highlight areas requiring improvement</li></ul></article>
          <article class="card"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><path d="M9 18h6M10 21h4M8 14c-1.2-1-2-2.5-2-4a6 6 0 1 1 12 0c0 1.5-.8 3-2 4-.7.6-1 1.3-1 2H9c0-.7-.3-1.4-1-2Z" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>Personalized Learning</h3><ul><li>Identify skills to improve</li><li>Recommend a project to build next</li><li>Suggest relevant learning topics</li></ul></article>
        </div>
      </div>
    </section>

    <section class="section section-alt" id="how">
      <div class="container">
        <div class="section-head"><h2>From resume to actionable feedback.</h2><p>A simple four-step preparation flow inside one application.</p></div>
        <div class="process">
          <article class="step"><div class="step-num">01</div><small>ENTER DETAILS</small><h3>Name and target role</h3><p>Enter your name and the job role you are preparing to interview for.</p></article>
          <article class="step"><div class="step-num">02</div><small>UPLOAD RESUME</small><h3>Analyse your experience</h3><p>Upload a PDF resume so the application can analyse your skills and experience.</p></article>
          <article class="step"><div class="step-num">03</div><small>START INTERVIEW</small><h3>Choose an interview mode</h3><p>Practise with the available video or text interview experience.</p></article>
          <article class="step"><div class="step-num">04</div><small>REVIEW PERFORMANCE</small><h3>Understand your next step</h3><p>Receive a scorecard, per-answer feedback and improvement recommendations.</p></article>
        </div>
      </div>
    </section>

    <section class="section" id="about">
      <div class="container about-layout">
        <div class="about-copy"><h2>Turn interview practice into focused improvement.</h2><p>AI Interview Copilot combines resume context, role-specific questions and structured evaluation in one preparation workflow.</p><ul class="check-list"><li><span class="check">✓</span>Practice with resume-specific questions</li><li><span class="check">✓</span>Choose video or text interview mode</li><li><span class="check">✓</span>Review a clear performance scorecard</li></ul></div>
        <div class="score-card"><div class="score-card-head"><h3>Interview Performance</h3><span class="sample-tag">PRODUCT PREVIEW</span></div><div class="metric-grid"><div class="metric"><span>Answer evaluation</span><strong>Per question</strong></div><div class="metric"><span>Resume fit</span><strong>Role-specific</strong></div><div class="metric"><span>Next steps</span><strong>Personalized</strong></div></div><div class="feedback-box"><h4>Answer feedback</h4><p>Summarizes what was answered well and identifies concepts or details that need improvement.</p></div><div class="skills-box"><h4>Skills and learning recommendations</h4><div class="tags"><span>Missing skills</span><span>Relevant topics</span><span>Project idea</span></div></div></div>
      </div>
    </section>

    <section class="cta">
      <div class="container"><div class="cta-box"><h2>Your Next Interview Starts Here.</h2><p>Turn your preparation into confidence. Start practising with your AI Interview Copilot today.</p></div></div>
    </section>
  </main>

  <footer>
    <div class="container footer-main">
      <div class="footer-brand"><a class="brand" href="#home"><span class="brand-mark"><svg viewBox="0 0 24 24" fill="none"><path d="M7.5 7.5h9v9h-9z" stroke="white" stroke-width="1.7"/><path d="M12 3v4.5M12 16.5V21M3 12h4.5M16.5 12H21" stroke="white" stroke-width="1.7" stroke-linecap="round"/><circle cx="12" cy="12" r="2" fill="white"/></svg></span>AI Interview Copilot</a><p>AI-powered resume analysis and interview preparation.</p></div>
      <nav class="footer-links" aria-label="Footer navigation"><a href="#home">Home</a><a href="#features">Features</a><a href="#about">About</a></nav>
    </div>
    <div class="container footer-bottom">© 2026 AI Interview Copilot. All rights reserved.</div>
  </footer>

  <script>
    const menuButton=document.getElementById('menuButton');
    const navLinks=document.getElementById('navLinks');
    menuButton.addEventListener('click',()=>{
      const open=navLinks.classList.toggle('open');
      menuButton.setAttribute('aria-expanded',open?'true':'false');
    });
    navLinks.querySelectorAll('a').forEach(link=>link.addEventListener('click',()=>navLinks.classList.remove('open')));
  </script>
</body>
</html>
"""


def render_landing():
    """Render the marketing landing page in an isolated HTML component."""
    st.markdown(
        """
        <style>
        [data-testid="stAppViewContainer"] > .main { padding: 0; }
        [data-testid="stMainBlockContainer"] { max-width: none; padding: 0; }
        [data-testid="stHeader"], [data-testid="stToolbar"], footer { display: none; }
        .block-container { padding: 0 !important; max-width: none !important; }
        iframe { width: 100% !important; }
        </style>
        """,
        unsafe_allow_html=True,
    )
    _, login_column, demo_column = st.columns([8, 1, 1])
    with login_column:
        if st.button("Login", key="landing_login", use_container_width=True):
            st.query_params.clear()
            st.query_params["view"] = "login"
            st.rerun()
    with demo_column:
        if st.button("Try Demo", key="landing_demo", use_container_width=True):
            st.query_params.clear()
            st.query_params["view"] = "interview"
            st.query_params["demo"] = "1"
            st.rerun()
    components.html(LANDING_HTML, height=5200, scrolling=True)
