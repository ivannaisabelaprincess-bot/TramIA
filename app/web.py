"""Pagina web local para usar TramIA."""

LANDING_PAGE = r'''<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>TramIA | Orientacion de tramites</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <style>
    :root { 
      --ink: #1e293b; 
      --blue: #2563eb; 
      --blue-hover: #1d4ed8;
      --pale: #eff6ff; 
      --line: #e2e8f0; 
      --good: #059669; 
      --warn: #d97706;
      --bg-gradient: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%);
      --header-gradient: linear-gradient(135deg, #1e293b 0%, #3b82f6 100%);
      --card-bg: rgba(255, 255, 255, 0.95);
      --shadow-sm: 0 1px 3px rgba(0,0,0,0.1), 0 1px 2px rgba(0,0,0,0.06);
      --shadow-md: 0 10px 25px -5px rgba(0, 0, 0, 0.1), 0 8px 10px -6px rgba(0, 0, 0, 0.1);
      --radius: 16px;
    }
    * { box-sizing: border-box; }
    body { 
      margin: 0; 
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif; 
      background: var(--bg-gradient); 
      color: var(--ink); 
      min-height: 100vh;
    }
    header { 
      background: var(--header-gradient); 
      color: white; 
      padding: 40px max(24px, calc((100% - 1080px) / 2)); 
      box-shadow: var(--shadow-md);
      position: relative;
      overflow: hidden;
    }
    header::before {
      content: '';
      position: absolute;
      top: -50%; left: -50%; width: 200%; height: 200%;
      background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 60%);
      pointer-events: none;
    }
    header h1 { margin: 0; font-size: 36px; font-weight: 800; letter-spacing: -0.5px; } 
    header p { margin: 10px 0 0; opacity: 0.9; font-size: 1.1rem; max-width: 600px; line-height: 1.5; }
    main { 
      max-width: 1080px; 
      margin: -20px auto 40px; 
      padding: 0 24px; 
      display: grid; 
      grid-template-columns: 1.15fr 0.85fr; 
      gap: 30px; 
      position: relative;
      z-index: 10;
    }
    section { 
      background: var(--card-bg); 
      border: 1px solid rgba(255, 255, 255, 0.5); 
      border-radius: var(--radius); 
      padding: 32px; 
      box-shadow: var(--shadow-md);
      backdrop-filter: blur(10px);
    }
    h2 { margin: 0 0 12px; font-size: 22px; font-weight: 700; color: #0f172a; } 
    .hint { color: #64748b; margin: 0 0 24px; line-height: 1.5; font-size: 15px; }
    label { display: block; margin: 16px 0 8px; font-weight: 600; font-size: 14px; color: #334155; }
    input, textarea { 
      width: 100%; 
      border: 2px solid #cbd5e1; 
      border-radius: 10px; 
      padding: 12px 14px; 
      font: inherit; 
      color: inherit;
      transition: all 0.2s ease;
      background: #f8fafc;
    }
    textarea { min-height: 110px; resize: vertical; } 
    input:focus, textarea:focus { 
      outline: none; 
      border-color: var(--blue);
      background: white;
      box-shadow: 0 0 0 4px var(--pale);
    }
    .docs { display: grid; gap: 10px; margin-top: 10px; } 
    .doc { 
      display: flex; gap: 12px; align-items: center; padding: 12px 16px; 
      border: 1px solid var(--line); border-radius: 10px; 
      font-size: 14px; font-weight: 500;
      transition: all 0.2s ease; cursor: pointer;
      background: white;
    }
    .doc:hover { border-color: #94a3b8; background: #f8fafc; transform: translateY(-1px); }
    .doc input { width: 18px; height: 18px; cursor: pointer; accent-color: var(--blue); } 
    button { 
      background: var(--blue); color: white; border: 0; padding: 14px 24px; 
      border-radius: 10px; font-weight: 700; font-size: 15px; 
      cursor: pointer; margin-top: 24px; width: 100%;
      transition: all 0.2s ease;
      box-shadow: var(--shadow-sm);
    }
    button:hover { background: var(--blue-hover); transform: translateY(-2px); box-shadow: 0 4px 12px rgba(37, 99, 235, 0.2); } 
    button.secondary { background: #f1f5f9; color: #475569; margin-top: 15px; }
    button.secondary:hover { background: #e2e8f0; color: #1e293b; box-shadow: none; }
    #result { min-height: 400px; display: flex; flex-direction: column; } 
    .empty { color: #94a3b8; padding: 40px 0; text-align: center; font-style: italic; margin: auto; } 
    .status { 
      display: inline-block; margin: 12px 0; padding: 6px 14px; 
      border-radius: 99px; font-size: 13px; font-weight: 700; 
      background: #dcfce7; color: var(--good); 
      border: 1px solid #bbf7d0;
    }
    .status.warn { background: #fef3c7; color: var(--warn); border-color: #fde68a; } 
    .box { margin-top: 20px; border-top: 1px solid var(--line); padding-top: 18px; } 
    ul { padding-left: 24px; line-height: 1.7; margin: 10px 0; color: #475569; } 
    li { margin-bottom: 6px; }
    a { color: var(--blue); text-decoration: none; font-weight: 500; }
    a:hover { text-decoration: underline; }
    .trace { font-size: 13px; color: #cbd5e1; background: #0f172a; padding: 20px; border-radius: 12px; margin-top: 25px; border-top: none; box-shadow: inset 0 2px 4px rgba(0,0,0,0.3); }
    .trace b { color: white; }
    .trace ul { padding-left: 0; list-style: none; color: #94a3b8; margin-top: 12px; font-family: monospace; }
    .trace li { margin-bottom: 8px; border-bottom: 1px solid #1e293b; padding-bottom: 8px; }
    .trace li:last-child { border-bottom: none; margin-bottom: 0; padding-bottom: 0; }
    .case { padding: 16px; border: 1px solid var(--line); border-radius: 10px; font-size: 14px; margin-bottom: 12px; background: white; transition: transform 0.2s; } 
    .case:hover { transform: translateY(-2px); box-shadow: var(--shadow-sm); }
    .error { color: #b91c1c; background: #fef2f2; padding: 16px; border-radius: 10px; border: 1px solid #fca5a5; font-weight: 500; }
    @media (max-width: 768px) { 
      main { grid-template-columns: 1fr; margin-top: 0; padding: 20px 16px; } 
      header { padding: 30px 20px 50px; } 
      section { padding: 24px; }
    }
  </style>
</head>
<body>
  <header><h1>TramIA</h1><p>Orientacion inicial de tramites con trazabilidad y supervision humana.</p></header>
  <main>
    <section>
      <h2>Inicia tu solicitud</h2>
      <p class="hint">Describe el tramite que necesitas. TramIA te indicara los requisitos conocidos y, si hace falta, lo derivara a un secretario.</p>
      <form id="request-form">
        <label for="name">Nombre completo</label><input id="name" required placeholder="Ej. Ana Perez">
        <label for="cedula">Cédula de identidad</label><input id="cedula" required placeholder="Ej. 1712345678">
        <label for="email">Correo electronico</label><input id="email" required type="email" placeholder="ana@correo.com">
        <label for="description">Que tramite necesitas?</label><textarea id="description" required placeholder="Ej. Necesito renovar mi cedula vencida"></textarea>
        <label>Documentos que ya tienes</label>
        <div class="docs">
          <label class="doc"><input type="checkbox" value="Cedula de identidad"> Cedula de identidad</label>
          <label class="doc"><input type="checkbox" value="Comprobante de pago"> Comprobante de pago</label>
          <label class="doc"><input type="checkbox" value="Pasaporte anterior"> Pasaporte anterior</label>
          <label class="doc"><input type="checkbox" value="Correo electronico"> Correo electronico</label>
          <label class="doc"><input type="checkbox" value="Certificado de nacido vivo"> Certificado de nacido vivo</label>
        </div>
        <button type="submit">Analizar solicitud</button>
      </form>
    </section>
    <section id="result">
      <h2>Resultado de la orientacion</h2>
      <div id="result-content" class="empty">Completa el formulario para recibir una guia paso a paso.</div>
      <button id="pending" class="secondary" type="button">Ver casos para funcionario</button>
      <div id="pending-content"></div>
    </section>
  </main>
  <script>
    const escapeHtml = text => String(text).replace(/[&<>'"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;',"'":'&#39;','"':'&quot;'}[c]));
    const list = items => items.length ? `<ul>${items.map(item => `<li>${escapeHtml(item)}</li>`).join('')}</ul>` : '<p>No hay elementos pendientes.</p>';
    const traceList = items => items.length ? `<ul>${items.map(item => `<li>[${escapeHtml(item.created_at.split(' ')[1] || item.created_at)}] <b>${escapeHtml(item.agent)}</b> (${escapeHtml(item.action)}): ${escapeHtml(item.detail)}</li>`).join('')}</ul>` : '';
    document.querySelector('#request-form').addEventListener('submit', async event => {
      event.preventDefault();
      const content = document.querySelector('#result-content');
      content.className = 'empty'; content.textContent = 'Analizando la solicitud...';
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
        const data = await response.json(); if (!response.ok) throw new Error(data.error || 'No se pudo procesar la solicitud.');
        const guide = data.guide, warning = data.human_review ? ' warn' : '';
        content.className = '';
        content.innerHTML = `<strong>${escapeHtml(guide.procedure_name || 'Solicitud por revisar')}</strong><br><span class="status${warning}">${escapeHtml(data.status.replaceAll('_',' '))}</span><p>${escapeHtml(guide.message)}</p>` +
          `<div class="box"><b>Documentos pendientes</b>${list(guide.missing_documents)}</div>` +
          `<div class="box"><b>Pasos sugeridos</b>${list(guide.steps)}</div>` +
          (guide.source_url ? `<div class="box"><a href="${guide.source_url}" target="_blank" rel="noreferrer">Consultar fuente oficial</a></div>` : '') +
          `<div class="box trace"><b>Codigo:</b> ${escapeHtml(data.code)}<br><b>Historial de acciones:</b> ${traceList(data.traceability)}</div>`;
      } catch (error) { content.className = 'error'; content.textContent = error.message; }
    });
    document.querySelector('#pending').addEventListener('click', async () => {
      const output = document.querySelector('#pending-content'); output.textContent = 'Cargando...';
      const response = await fetch('/api/funcionarios/pendientes'); const cases = await response.json();
      output.innerHTML = cases.length ? cases.map(item => `<div class="case"><b>${escapeHtml(item.code)}</b><br>${escapeHtml(item.citizen_name)} - ${escapeHtml(item.description)}</div>`).join('') : '<p class="hint">No hay casos pendientes de revision.</p>';
    });
  </script>
</body>
</html>'''
