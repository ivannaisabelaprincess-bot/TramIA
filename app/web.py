"""Pagina web local para usar TramIA."""

LANDING_PAGE = r"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>TramIA | Orientación Inteligente de Trámites</title>
  
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
  
  <style>
    :root {
      --bg: #090d16;
      --card-bg: rgba(22, 27, 34, 0.75);
      --card-border: rgba(255, 255, 255, 0.08);
      --card-border-glow: rgba(88, 166, 255, 0.3);
      --text-primary: #f0f6fc;
      --text-secondary: #8b949e;
      
      --accent: #38bdf8;
      --accent-hover: #7dd3fc;
      --accent-glow: rgba(56, 189, 248, 0.2);
      
      --btn-bg: linear-gradient(135deg, #0284c7 0%, #2563eb 100%);
      --btn-hover: linear-gradient(135deg, #0369a1 0%, #1d4ed8 100%);
      
      --status-good: #34d399;
      --status-warn: #fbbf24;
      
      --radius-lg: 20px;
      --radius-md: 10px;
      
      --shadow-elevation: 0 20px 40px -15px rgba(0, 0, 0, 0.7);
    }

    * { box-sizing: border-box; }

    body {
      margin: 0;
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
      background-color: var(--bg);
      color: var(--text-primary);
      min-height: 100vh;
      overflow-x: hidden;
      line-height: 1.6;
      -webkit-font-smoothing: antialiased;
    }

    /* Fondo mallado futurista sutil */
    body::before {
      content: '';
      position: fixed;
      top: 0; left: 0; width: 100%; height: 100%;
      background: 
        radial-gradient(circle at 10% 20%, rgba(2, 132, 199, 0.12) 0%, transparent 40%),
        radial-gradient(circle at 90% 80%, rgba(37, 99, 235, 0.1) 0%, transparent 40%);
      z-index: -1;
      pointer-events: none;
    }

    header {
      padding: 50px 20px 30px;
      text-align: center;
      position: relative;
    }

    header h1 {
      margin: 0;
      font-size: 48px;
      font-weight: 800;
      letter-spacing: -2px;
      background: linear-gradient(to right, #ffffff, #94a3b8);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }

    header p {
      margin: 10px auto 0;
      font-size: 17px;
      color: var(--text-secondary);
      max-width: 600px;
      font-weight: 300;
    }

    main {
      max-width: 1240px;
      margin: 20px auto 60px;
      padding: 0 20px;
      display: grid;
      grid-template-columns: 1fr 1.15fr;
      gap: 32px;
      align-items: start;
    }

    section {
      background: var(--card-bg);
      border: 1px solid var(--card-border);
      border-radius: var(--radius-lg);
      padding: 36px;
      box-shadow: var(--shadow-elevation);
      backdrop-filter: blur(20px);
      -webkit-backdrop-filter: blur(20px);
      transition: border-color 0.3s ease;
    }

    section:hover {
      border-color: var(--card-border-glow);
    }

    h2 {
      margin: 0 0 8px;
      font-size: 22px;
      font-weight: 700;
      letter-spacing: -0.5px;
    }

    .hint {
      color: var(--text-secondary);
      margin: 0 0 28px;
      font-size: 14px;
      font-weight: 300;
    }

    label {
      display: block;
      margin: 16px 0 6px;
      font-weight: 500;
      font-size: 13px;
      color: #cbd5e1;
      transition: color 0.2s;
    }

    input, textarea {
      width: 100%;
      background: rgba(15, 23, 42, 0.6);
      border: 1px solid rgba(255, 255, 255, 0.08);
      border-radius: var(--radius-md);
      padding: 12px 16px;
      font: inherit;
      color: var(--text-primary);
      transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1);
    }

    input::placeholder, textarea::placeholder { color: #475569; }

    textarea {
      min-height: 120px;
      resize: vertical;
    }

    input:focus, textarea:focus {
      outline: none;
      border-color: var(--accent);
      background: rgba(15, 23, 42, 0.9);
      box-shadow: 0 0 0 4px var(--accent-glow);
    }

    .docs {
      display: grid;
      gap: 8px;
      margin-top: 12px;
    }

    .doc {
      display: flex;
      gap: 12px;
      align-items: center;
      padding: 10px 14px;
      background: rgba(255, 255, 255, 0.02);
      border: 1px solid rgba(255, 255, 255, 0.04);
      border-radius: var(--radius-md);
      font-size: 13px;
      color: var(--text-secondary);
      cursor: pointer;
      transition: all 0.2s ease;
    }

    .doc:hover {
      background: rgba(255, 255, 255, 0.05);
      color: var(--text-primary);
      border-color: rgba(255, 255, 255, 0.1);
    }

    .doc input {
      width: 16px;
      height: 16px;
      cursor: pointer;
      accent-color: var(--accent);
      margin: 0;
    }

    button {
      background: var(--btn-bg);
      color: white;
      border: none;
      padding: 14px 24px;
      border-radius: var(--radius-md);
      font-weight: 600;
      font-size: 15px;
      cursor: pointer;
      margin-top: 32px;
      width: 100%;
      box-shadow: 0 4px 14px rgba(2, 132, 199, 0.4);
      transition: all 0.25s ease;
    }

    button:hover {
      background: var(--btn-hover);
      transform: translateY(-2px);
      box-shadow: 0 6px 20px rgba(2, 132, 199, 0.6);
    }

    button:active { transform: translateY(0); }

    button.secondary {
      background: rgba(255, 255, 255, 0.03);
      border: 1px solid rgba(255, 255, 255, 0.08);
      color: var(--text-secondary);
      margin-top: 20px;
      box-shadow: none;
    }

    button.secondary:hover {
      background: rgba(255, 255, 255, 0.07);
      color: var(--text-primary);
    }

    #result {
      min-height: 480px;
      display: flex;
      flex-direction: column;
      position: sticky;
      top: 30px;
    }

    .empty {
      color: var(--text-secondary);
      padding: 60px 0;
      text-align: center;
      font-weight: 300;
      margin: auto;
    }

    .status {
      display: inline-block;
      margin: 8px 0 16px;
      padding: 6px 14px;
      border-radius: 999px;
      font-size: 11px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.8px;
      background: rgba(52, 211, 153, 0.1);
      color: var(--status-good);
      border: 1px solid rgba(52, 211, 153, 0.2);
    }

    .status.warn {
      background: rgba(251, 191, 36, 0.1);
      color: var(--status-warn);
      border-color: rgba(251, 191, 36, 0.2);
    }
<<<<<<< HEAD

    .box {
      margin-top: 20px;
      border-top: 1px solid rgba(255, 255, 255, 0.06);
      padding-top: 16px;
=======
    .trace b { color: #e4e4e7; font-weight: 600; }
    .trace ul { padding-left: 0; list-style: none; color: #71717a; margin-top: 16px; font-family: 'Courier New', Courier, monospace; font-size: 12px; }
    .trace li { margin-bottom: 12px; border-bottom: 1px solid rgba(255,255,255,0.05); padding-bottom: 12px; }
    .trace li:last-child { border-bottom: none; margin-bottom: 0; padding-bottom: 0; }
    .case { 
      padding: 18px; border: 1px solid var(--card-border); border-radius: 12px; 
      font-size: 14px; margin-bottom: 14px; background: rgba(255,255,255,0.02); 
      transition: all 0.2s; color: #d4d4d8; font-weight: 300;
    } 
    .case:hover { transform: translateY(-2px); background: rgba(255,255,255,0.04); border-color: rgba(255,255,255,0.1); }
    .error { color: #f87171; background: rgba(248, 113, 113, 0.1); padding: 18px; border-radius: 12px; border: 1px solid rgba(248, 113, 113, 0.2); font-weight: 400; }
    .loader { margin: 40px auto; width: 80%; text-align: center; }
    .loader-text { font-weight: 500; margin-bottom: 15px; color: var(--accent); letter-spacing: 0.5px; }
    .loader-bar { width: 100%; height: 6px; background: rgba(255,255,255,0.1); border-radius: 10px; overflow: hidden; position: relative; }
    .loader-bar::after { content: ''; position: absolute; left: 0; top: 0; height: 100%; width: 40%; background: var(--accent); border-radius: 10px; animation: load 1s infinite ease-in-out; }
    @keyframes load { 0% { left: -40%; } 100% { left: 100%; } }
    @media (max-width: 900px) { 
      main { grid-template-columns: 1fr; } 
>>>>>>> ffa3e397bf8ede6a18d9df66a5163099b224aff7
    }
    
    .box strong { font-size: 1.05em; color: #f8fafc; }

    ul {
      padding-left: 18px;
      line-height: 1.6;
      margin: 6px 0 0;
      color: var(--text-secondary);
      font-weight: 300;
      font-size: 14px;
    }

    li { margin-bottom: 6px; }

    a.source-link {
      color: var(--accent);
      text-decoration: none;
      font-size: 13px;
      font-weight: 500;
      display: inline-flex;
      align-items: center;
      gap: 4px;
    }
    
    a.source-link:hover { text-decoration: underline; }

    .trace {
      font-size: 11.5px;
      color: #94a3b8;
      background: rgba(2, 6, 23, 0.6);
      padding: 16px;
      border-radius: var(--radius-md);
      margin-top: 24px;
      border: 1px solid rgba(255, 255, 255, 0.04);
      font-family: 'JetBrains Mono', Consolas, monospace;
    }

    .trace b { color: #cbd5e1; }
    .trace ul { padding-left: 0; list-style: none; margin-top: 8px; color: #64748b; }
    .trace li { margin-bottom: 6px; border-bottom: 1px solid rgba(255,255,255,0.03); padding-bottom: 6px; }

    .case {
      padding: 14px;
      border: 1px solid rgba(255, 255, 255, 0.06);
      border-radius: var(--radius-md);
      font-size: 13px;
      margin-bottom: 10px;
      background: rgba(255, 255, 255, 0.01);
      transition: all 0.2s;
    }
    
    .case:hover {
      border-color: var(--accent);
      background: rgba(255, 255, 255, 0.03);
      transform: translateX(3px);
    }

    .error {
      color: #f87171;
      background: rgba(248, 113, 113, 0.1);
      padding: 16px;
      border-radius: var(--radius-md);
      border: 1px solid rgba(248, 113, 113, 0.2);
      font-size: 13px;
      font-weight: 500;
    }

    /* Animación de carga tipo Pulso */
    @keyframes pulse-glow {
      0%, 100% { opacity: 0.4; }
      50% { opacity: 1; }
    }
    .loading-pulse {
      animation: pulse-glow 1.5s infinite ease-in-out;
      font-style: italic;
      color: var(--accent);
    }

    @media (max-width: 900px) {
      main { grid-template-columns: 1fr; }
      #result { position: relative; top: 0; }
    }
    .field-note {
    margin: 8px 0 0;
    color: var(--text-muted);
    font-size: 12px;
    text-align: right;
    }
  </style>
</head>
<body>

  <header>
    <h1>TramIA</h1>
    <p>Orientación inteligente de trámites con trazabilidad y supervisión humana en tiempo real.</p>
  </header>

  <main>
    <section>
      <h2>Inicia tu solicitud</h2>
      <p class="hint">Describe tu trámite con claridad. TramIA validará los requisitos y gestionará la derivación si se requiere supervisión.</p>
      
      <form id="request-form">
<<<<<<< HEAD
        <label for="name">Nombre completo</label>
        <input id="name" required placeholder="Ej. Ana Pérez" autocomplete="name">
        
        <label for="cedula">Cédula de identidad</label>
        <input id="cedula" required placeholder="Ej. 1712345678" inputmode="numeric">
        
        <label for="email">Correo electrónico</label>
        <input id="email" required type="email" placeholder="ana@correo.com" autocomplete="email">
        
        <label for="description">¿Qué trámite necesitas?</label>
        <textarea id="description" required placeholder="Ej. Necesito renovar mi licencia de conducir por primera vez..."></textarea>
        
        <label>Documentos que ya posees</label>
=======
        <label for="name">Nombre completo</label><input id="name" required placeholder="Ej. Ana Perez">
        <label for="cedula">Cédula de identidad</label><input id="cedula" required placeholder="Ej. 1712345678">
        <label for="email">Correo electronico</label><input id="email" required type="email" placeholder="ana@correo.com">
        <label for="description">Que tramite necesitas?</label>
        <textarea
          id="description"
          required
          maxlength="500"
          placeholder="Ej. Necesito renovar mi cedula vencida"
        ></textarea>
        <p id="description-count" class="field-note">0 / 500 caracteres</p>
        <label>Documentos que ya tienes</label>
>>>>>>> ffa3e397bf8ede6a18d9df66a5163099b224aff7
        <div class="docs">
          <label class="doc"><input type="checkbox" value="Cedula de identidad"> Cédula de identidad</label>
          <label class="doc"><input type="checkbox" value="Comprobante de pago"> Comprobante de pago</label>
          <label class="doc"><input type="checkbox" value="Pasaporte anterior"> Pasaporte anterior</label>
          <label class="doc"><input type="checkbox" value="Correo electronico"> Correo electrónico</label>
          <label class="doc"><input type="checkbox" value="Certificado de nacido vivo"> Certificado de nacido vivo</label>
        </div>
<<<<<<< HEAD
        
        <button type="submit">Analizar solicitud con IA</button>
=======
        <button type="submit">Analizar solicitud</button>
        <button id="reset-form" class="secondary" type="button">
          Limpiar formulario
        </button>
>>>>>>> ffa3e397bf8ede6a18d9df66a5163099b224aff7
      </form>
    </section>

    <section id="result">
<<<<<<< HEAD
      <h2>Resultado de la orientación</h2>
      <div id="result-content" class="empty">Completa el formulario y haz clic en analizar para ver la guía interactiva.</div>
      <button id="pending" class="secondary" type="button">Ver casos pendientes para funcionario</button>
=======
      <h2>Resultado de la orientacion</h2>
      <div id="result-content" class="empty">Completa el formulario para recibir una guia paso a paso.</div>
      <div style="display: flex; gap: 12px; margin-top: 20px;">
        <button id="pending" class="secondary" type="button" style="margin-top: 0;">Ver casos para funcionario</button>
        <button id="export-csv" class="secondary" type="button" style="display: none; margin-top: 0; background: rgba(96,165,250,0.15); border-color: rgba(96,165,250,0.3); color: #93c5fd;">Exportar a CSV</button>
      </div>
>>>>>>> ffa3e397bf8ede6a18d9df66a5163099b224aff7
      <div id="pending-content"></div>
    </section>
  </main>

  <script>
    const escapeHtml = text => String(text).replace(/[&<>'"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;',"'":'&#39;','"':'&quot;'}[c]));
    const list = items => items.length ? `<ul>${items.map(item => `<li>${escapeHtml(item)}</li>`).join('')}</ul>` : '<p style="color:var(--text-secondary); font-size:13px;">No hay pendientes.</p>';
    const traceList = items => items.length ? `<ul>${items.map(item => `<li>[${escapeHtml(item.created_at.split(' ')[1] || item.created_at)}] <b>${escapeHtml(item.agent)}</b> (${escapeHtml(item.action)}): ${escapeHtml(item.detail)}</li>`).join('')}</ul>` : '';
<<<<<<< HEAD
    
    document.querySelector('#request-form').addEventListener('submit', async event => {
      event.preventDefault();
      const content = document.querySelector('#result-content');
      content.className = 'empty loading-pulse'; 
      content.textContent = 'Analizando trámite y cotejando normativas...';
      
=======
    const descriptionInput = document.querySelector("#description");
    const descriptionCount = document.querySelector("#description-count");

    descriptionInput.addEventListener("input", () => {
      descriptionCount.textContent =
        `${descriptionInput.value.length} / 500 caracteres`;
    });
    document.querySelector('#request-form').addEventListener('submit', async event => {
      event.preventDefault();
      const content = document.querySelector('#result-content');
      content.className = 'loader'; 
      content.innerHTML = '<div class="loader-text">Analizando la solicitud...</div><div class="loader-bar"></div>';
      const steps = ['Clasificando trámite...', 'Buscando requisitos oficiales...', 'Validando documentos aportados...', 'Generando guía paso a paso...'];
      let stepIndex = 0;
      const loaderInterval = setInterval(() => {
        if(stepIndex < steps.length && document.querySelector('.loader-text')) { 
          document.querySelector('.loader-text').textContent = steps[stepIndex++]; 
        }
      }, 700);
>>>>>>> ffa3e397bf8ede6a18d9df66a5163099b224aff7
      const documents = [...document.querySelectorAll('.doc input:checked')].map(item => ({name:item.value, valid:true}));
      const payload = {
        citizen_name: document.querySelector('#name').value,
        cedula: document.querySelector('#cedula').value,
        email: document.querySelector('#email').value,
        description: document.querySelector('#description').value,
        documents,
      };
      try {
        const response = await fetch('/api/solicitudes', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(payload)});
        clearInterval(loaderInterval);
        const data = await response.json(); if (!response.ok) throw new Error(data.error || 'No se pudo procesar la solicitud.');
        const guide = data.guide, warning = data.human_review ? ' warn' : '';
        content.className = '';
        content.innerHTML = `<strong>${escapeHtml(guide.procedure_name || 'Solicitud por revisar')}</strong><br><span class="status${warning}">${escapeHtml(data.status.replaceAll('_',' '))}</span><p style="font-size:14px; color:#cbd5e1; margin-top:8px;">${escapeHtml(guide.message)}</p>` +
          `<div class="box"><b>Documentos pendientes</b>${list(guide.missing_documents)}</div>` +
          `<div class="box"><b>Pasos sugeridos</b>${list(guide.steps)}</div>` +
<<<<<<< HEAD
          (guide.source_url ? `<div class="box"><a class="source-link" href="${guide.source_url}" target="_blank" rel="noreferrer">Consultar fuente oficial ↗</a></div>` : '') +
          `<div class="box trace"><b>Código:</b> ${escapeHtml(data.code)}<br><b>Historial de acciones:</b> ${traceList(data.traceability)}</div>`;
      } catch (error) { content.className = 'error'; content.textContent = error.message; }
    });

    document.querySelector('#pending').addEventListener('click', async () => {
      const output = document.querySelector('#pending-content'); 
      output.innerHTML = '<p style="color:var(--text-secondary); font-size:13px; margin-top:10px;" class="loading-pulse">Cargando casos en cola...</p>';
      try {
        const response = await fetch('/api/funcionarios/pendientes'); 
        const cases = await response.json();
        output.innerHTML = cases.length ? `<div style="margin-top:15px;">` + cases.map(item => `<div class="case"><b>${escapeHtml(item.code)}</b><br><span style="color:#f8fafc; font-weight:500;">${escapeHtml(item.citizen_name)}</span> — <span style="color:var(--text-secondary);">${escapeHtml(item.description)}</span></div>`).join('') + `</div>` : '<p style="color:var(--text-secondary); font-size:13px; margin-top:10px;">No hay casos pendientes de revisión.</p>';
      } catch (e) {
        output.innerHTML = '<p style="color:#f87171; font-size:13px; margin-top:10px;">Error al cargar los casos.</p>';
      }
=======
          (guide.source_url ? `<div class="box"><a href="${guide.source_url}" target="_blank" rel="noreferrer">Consultar fuente oficial</a></div>` : '') +
          `<div class="box trace"><b>Codigo:</b> ${escapeHtml(data.code)}<br><b>Historial de acciones:</b> ${traceList(data.traceability)}</div>`;
      } catch (error) { 
        clearInterval(loaderInterval);
        content.className = 'error'; 
        content.textContent = error.message; 
      }
    });
    let currentCases = [];
    document.querySelector('#pending').addEventListener('click', async () => {
      const output = document.querySelector('#pending-content'); output.textContent = 'Cargando...';
      const response = await fetch('/api/funcionarios/pendientes'); currentCases = await response.json();
      output.innerHTML = currentCases.length ? currentCases.map(item => `<div class="case"><b>${escapeHtml(item.code)}</b><br>${escapeHtml(item.citizen_name)} - ${escapeHtml(item.description)}</div>`).join('') : '<p class="hint">No hay casos pendientes de revision.</p>';
      document.querySelector('#export-csv').style.display = currentCases.length ? 'block' : 'none';
>>>>>>> ffa3e397bf8ede6a18d9df66a5163099b224aff7
    });
    document.querySelector('#export-csv').addEventListener('click', () => {
      if (!currentCases.length) return;
      const headers = ['Codigo', 'Ciudadano', 'Cedula', 'Email', 'Descripcion', 'Estado'];
      const rows = [headers.join(',')];
      for (const c of currentCases) {
        rows.push([c.code, c.citizen_name, c.cedula, c.email, `"${c.description.replace(/"/g, '""')}"`, c.status].join(','));
      }
      const blob = new Blob([rows.join('\\n')], { type: 'text/csv;charset=utf-8;' });
      const url = URL.createObjectURL(blob);
      const link = document.createElement('a');
      link.href = url;
      link.download = 'casos_pendientes.csv';
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
    });
    document.querySelector("#reset-form").addEventListener("click", () => {
      document.querySelector("#request-form").reset();

      const content = document.querySelector("#result-content");
      content.className = "empty";
      content.textContent =
        "Completa el formulario para recibir una guia paso a paso.";

    document.querySelector("#pending-content").innerHTML = "";
    document.querySelector("#name").focus();
  });
  </script>
</body>
<<<<<<< HEAD
</html>
'''
=======
</html>"""
>>>>>>> ffa3e397bf8ede6a18d9df66a5163099b224aff7
