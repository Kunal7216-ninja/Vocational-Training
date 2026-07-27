CSS = """
/* =========================================================
   VOC TRA V2
   Black + Royal Blue Glassmorphism Theme
========================================================= */

/* Google Font */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

/* ---------- Root ---------- */

:root{

    --bg:#090909;
    --surface:rgba(18,18,25,.55);
    --surface-hover:rgba(30,35,55,.65);

    --primary:#2563EB;
    --primary-light:#3B82F6;

    --text:#F8FAFC;
    --muted:#94A3B8;

    --border:#000000;

    --radius:20px;
}

/* ---------- Main ---------- */

.gradio-container{

    background:linear-gradient(
        180deg,
        #050505,
        #0a0a0a
    );

    color:var(--text);

    font-family:'Inter',sans-serif;

    min-height:100vh;
}

/* Remove white cards */

.block{

    background:transparent !important;

    border:none !important;
}

/* ---------- Header ---------- */

.hero{

    width:100%;

    padding:35px;

    text-align:center;

    border-radius:25px;

    background:rgba(20,25,40,.45);

    backdrop-filter:blur(20px);

    -webkit-backdrop-filter:blur(20px);

    border:2px solid black;

    box-shadow:0 10px 40px rgba(0,0,0,.55);

    margin-bottom:25px;

    transition:.35s;
}

.hero:hover{

    transform:translateY(-3px);

    box-shadow:
    0 0 30px rgba(37,99,235,.35);
}

.hero h1{

    color:white;

    font-size:44px;

    font-weight:700;

    margin-bottom:8px;
}

.hero p{

    color:var(--muted);

    font-size:18px;
}

/* ---------- KPI Cards ---------- */

.kpi-card{
    background:rgba(20,25,40,.6);
    backdrop-filter:blur(18px);
    border:2px solid rgba(37,99,235,.4);
    border-radius:20px;
    padding:22px;
    transition:all .35s ease;
    animation:fadeUp .8s ease;
}

.kpi-card:hover{
    transform:translateY(-8px) scale(1.02);
    box-shadow:0 0 35px rgba(37,99,235,.45);
}

.kpi-value{
    font-size:38px;
    font-weight:700;
    color:#4F8CFF;
}

@keyframes fadeUp{
    from{
        opacity:0;
        transform:translateY(25px);
    }
    to{
        opacity:1;
        transform:translateY(0);
    }
}
/* ---------- Section Titles ---------- */

.section-title{

    margin-top:20px;

    margin-bottom:18px;

    color:white;

    font-size:26px;

    font-weight:600;

    border-left:5px solid var(--primary);

    padding-left:15px;
}

/* ---------- Buttons ---------- */

button{

    background:linear-gradient(
        135deg,
        #2563EB,
        #1D4ED8
    ) !important;

    color:white !important;

    border:2px solid black !important;

    border-radius:15px !important;

    transition:.3s !important;

    font-weight:600 !important;
}

button:hover{

    transform:translateY(-2px);

    box-shadow:
        0 0 20px rgba(37,99,235,.55);
}
/* =========================================================
   Tables
========================================================= */

table{

    background:rgba(18,25,40,.55) !important;

    border:2px solid black !important;

    border-radius:15px !important;

    overflow:hidden;
}

th{

    background:#2563EB !important;

    color:white !important;

    font-weight:600 !important;
}

td{

    background:rgba(18,25,40,.35) !important;

    color:white !important;
}


/* =========================================================
   DataFrames / Plots
========================================================= */

.gr-dataframe,
.gr-plot{

    background:rgba(18,25,40,.50) !important;

    backdrop-filter:blur(16px);

    -webkit-backdrop-filter:blur(16px);

    border:2px solid black !important;

    border-radius:20px !important;

    padding:12px;
}


/* =========================================================
   Textboxes
========================================================= */

textarea,
input{

    background:rgba(15,20,35,.55) !important;

    color:white !important;

    border:2px solid black !important;

    border-radius:14px !important;
}


/* =========================================================
   Upload Box
========================================================= */

.upload-container{

    background:rgba(18,25,40,.55);

    backdrop-filter:blur(18px);

    border:2px solid black;

    border-radius:20px;

    transition:.3s;
}

.upload-container:hover{

    box-shadow:0 0 20px rgba(37,99,235,.35);

    transform:translateY(-3px);
}


/* =========================================================
   Tabs
========================================================= */

.tab-nav button{

    background:rgba(18,25,40,.55) !important;

    border:2px solid black !important;

    color:white !important;

    border-radius:14px !important;
}

.tab-nav button:hover{

    background:#2563EB !important;
}


/* =========================================================
   Footer
========================================================= */

.footer{

    margin-top:30px;

    text-align:center;

    color:#94A3B8;

    font-size:14px;

    padding:20px;
}


/* =========================================================
   Scrollbar
========================================================= */

::-webkit-scrollbar{

    width:10px;
}

::-webkit-scrollbar-track{

    background:#090909;
}

::-webkit-scrollbar-thumb{

    background:#2563EB;

    border-radius:10px;
}


/* =========================================================
   Responsive
========================================================= */

@media(max-width:900px){

    .hero h1{

        font-size:34px;
    }

    .kpi-value{

        font-size:28px;
    }

    .section-title{

        font-size:22px;
    }

}

"""