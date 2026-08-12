"""Pagina web local para usar TramIA."""

LANDING_PAGE = r"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>TramIA | Orientacion de tramites</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
  <style>
    :root { 
      --bg-dark: #09090b;
      --card-bg: rgba(24, 24, 27, 0.65);
      --card-border: rgba(255, 255, 255, 0.08);
      --text-main: #f4f4f5;
      --text-muted: #a1a1aa;
      --accent: #60a5fa;
      --accent-glow: rgba(96, 165, 250, 0.5);
      --gradient-btn: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
      --good: #34d399; 
      --warn: #fbbf24;
      --radius: 20px;
    }
    * { box-sizing: border-box; }
    body { 
      margin: 0; 
      font-family: 'Outfit', -apple-system, BlinkMacSystemFont, sans-serif; 
      background-color: var(--bg-dark); 
      color: var(--text-main); 
      min-height: 100vh;
      overflow-x: hidden;
    }
    /* Animated Mesh Gradient Background */
    body::before {
      content: '';
      position: fixed;
      top: 0; left: 0; width: 100vw; height: 100vh;
      background: 
        radial-gradient(circle at 15% 50%, rgba(59, 130, 246, 0.15) 0%, transparent 50%),
        radial-gradient(circle at 85% 30%, rgba(139, 92, 246, 0.15) 0%, transparent 50%);
      z-index: -1;
      pointer-events: none;
    }
    header { 
      padding: 50px max(24px, calc((100% - 1080px) / 2)) 40px; 
      text-align: center;
    }
    header h1 { 
      margin: 0; font-size: 48px; font-weight: 800; 
      background: linear-gradient(to right, #fff, #94a3b8);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      letter-spacing: -1px;
    } 
    header p { 
      margin: 12px auto 0; font-size: 1.15rem; color: var(--text-muted); 
      max-width: 600px; line-height: 1.5; font-weight: 300;
    }
    main { 
      max-width: 1080px; 
      margin: 0 auto 60px; 
      padding: 0 24px; 
      display: grid; 
      grid-template-columns: 1fr 1fr; 
      gap: 32px; 
    }
    section { 
      background: var(--card-bg); 
      border: 1px solid var(--card-border); 
      border-radius: var(--radius); 
      padding: 36px; 
      box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
      backdrop-filter: blur(24px);
      -webkit-backdrop-filter: blur(24px);
    }
    h2 { margin: 0 0 12px; font-size: 24px; font-weight: 700; color: #fff; letter-spacing: -0.5px; } 
    .hint { color: var(--text-muted); margin: 0 0 28px; line-height: 1.5; font-size: 15px; font-weight: 300; }
    label { display: block; margin: 18px 0 8px; font-weight: 500; font-size: 14px; color: #e4e4e7; }
    input, textarea { 
      width: 100%; 
      background: rgba(0, 0, 0, 0.3);
      border: 1px solid rgba(255, 255, 255, 0.1); 
      border-radius: 12px; 
      padding: 14px 16px; 
      font: inherit; 
      color: white;
      transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }
    input::placeholder, textarea::placeholder { color: #52525b; }
    textarea { min-height: 120px; resize: vertical; } 
    input:focus, textarea:focus { 
      outline: none; 
      border-color: var(--accent);
      background: rgba(0, 0, 0, 0.5);
      box-shadow: 0 0 0 4px rgba(96, 165, 250, 0.15);
    }
    .docs { display: grid; gap: 12px; margin-top: 12px; } 
    .doc { 
      display: flex; gap: 12px; align-items: center; padding: 14px 18px; 
      background: rgba(255, 255, 255, 0.03);
      border: 1px solid rgba(255, 255, 255, 0.05); 
      border-radius: 12px; 
      font-size: 14px; font-weight: 400; color: #d4d4d8;
      transition: all 0.3s ease; cursor: pointer;
    }
    .doc:hover { 
      background: rgba(255, 255, 255, 0.08); 
      border-color: rgba(255, 255, 255, 0.15); 
      transform: translateY(-2px); 
    }
    .doc input { width: 18px; height: 18px; cursor: pointer; accent-color: var(--accent); } 
    button { 
      background: var(--gradient-btn); color: white; border: 0; padding: 16px 24px; 
      border-radius: 12px; font-weight: 600; font-size: 16px; letter-spacing: 0.5px;
      cursor: pointer; margin-top: 32px; width: 100%;
      transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
      box-shadow: 0 8px 20px rgba(139, 92, 246, 0.25);
    }
    button:hover { 
      transform: translateY(-3px); 
      box-shadow: 0 12px 25px rgba(139, 92, 246, 0.4); 
      filter: brightness(1.1);
    } 
    button.secondary { 
      background: rgba(255, 255, 255, 0.05); color: #e4e4e7; margin-top: 20px; 
      border: 1px solid rgba(255,255,255,0.1); box-shadow: none;
    }
    button.secondary:hover { background: rgba(255, 255, 255, 0.1); color: white; }
    #result { min-height: 400px; display: flex; flex-direction: column; } 
    .empty { color: #52525b; padding: 60px 0; text-align: center; font-style: italic; font-weight: 300; margin: auto; } 
    .status { 
      display: inline-block; margin: 16px 0; padding: 6px 16px; 
      border-radius: 99px; font-size: 12px; font-weight: 700; letter-spacing: 1px;
      background: rgba(52, 211, 153, 0.1); color: var(--good); 
      border: 1px solid rgba(52, 211, 153, 0.2);
      box-shadow: 0 0 15px rgba(52, 211, 153, 0.1);
    }
    .status.warn { 
      background: rgba(251, 191, 36, 0.1); color: var(--warn); 
      border-color: rgba(251, 191, 36, 0.2);
      box-shadow: 0 0 15px rgba(251, 191, 36, 0.1);
    } 
    .box { margin-top: 24px; border-top: 1px solid var(--card-border); padding-top: 24px; } 
    ul { padding-left: 24px; line-height: 1.7; margin: 12px 0; color: #d4d4d8; font-weight: 300; } 
    li { margin-bottom: 8px; }
    a { color: var(--accent); text-decoration: none; font-weight: 500; transition: color 0.2s; }
    a:hover { color: #93c5fd; text-decoration: underline; }
    .trace { 
      font-size: 13px; color: #a1a1aa; 
      background: rgba(0, 0, 0, 0.4); padding: 24px; 
      border-radius: 16px; margin-top: 32px; border-top: none; 
      border: 1px solid rgba(255,255,255,0.05);
    }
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
    }
    @media (max-width: 600px) { 
      header { padding: 40px 20px 30px; }
      header h1 { font-size: 36px; }
      section { padding: 24px; }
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
  <header><h1>TramIA</h1><p>Orientacion inicial de tramites con trazabilidad y supervision humana.</p></header>
  <main>
    <section>
      <h2>Inicia tu solicitud</h2>
      <p class="hint">Describe el tramite que necesitas. TramIA te indicara los requisitos conocidos y, si hace falta, lo derivara a un secretario.</p>
      <form id="request-form">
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
        <div class="docs">
          <label class="doc"><input type="checkbox" value="Cedula de identidad"> Cedula de identidad</label>
          <label class="doc"><input type="checkbox" value="Comprobante de pago"> Comprobante de pago</label>
          <label class="doc"><input type="checkbox" value="Pasaporte anterior"> Pasaporte anterior</label>
          <label class="doc"><input type="checkbox" value="Correo electronico"> Correo electronico</label>
          <label class="doc"><input type="checkbox" value="Certificado de nacido vivo"> Certificado de nacido vivo</label>
        </div>
        <button type="submit">Analizar solicitud</button>
        <button id="reset-form" class="secondary" type="button">
          Limpiar formulario
        </button>
      </form>
    </section>
    <section id="result">
      <h2>Resultado de la orientacion</h2>
      <div id="result-content" class="empty">Completa el formulario para recibir una guia paso a paso.</div>
      <div style="display: flex; gap: 12px; margin-top: 20px;">
        <button id="pending" class="secondary" type="button" style="margin-top: 0;">Ver casos para funcionario</button>
        <button id="export-csv" class="secondary" type="button" style="display: none; margin-top: 0; background: rgba(96,165,250,0.15); border-color: rgba(96,165,250,0.3); color: #93c5fd;">Exportar a CSV</button>
      </div>
      <div id="pending-content"></div>
    </section>
  </main>
  <script>
    const escapeHtml = text => String(text).replace(/[&<>'"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;',"'":'&#39;','"':'&quot;'}[c]));
    const list = items => items.length ? `<ul>${items.map(item => `<li>${escapeHtml(item)}</li>`).join('')}</ul>` : '<p>No hay elementos pendientes.</p>';
    const traceList = items => items.length ? `<ul>${items.map(item => `<li>[${escapeHtml(item.created_at.split(' ')[1] || item.created_at)}] <b>${escapeHtml(item.agent)}</b> (${escapeHtml(item.action)}): ${escapeHtml(item.detail)}</li>`).join('')}</ul>` : '';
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
        content.innerHTML = `<strong>${escapeHtml(guide.procedure_name || 'Solicitud por revisar')}</strong><br><span class="status${warning}">${escapeHtml(data.status.replaceAll('_',' '))}</span><p>${escapeHtml(guide.message)}</p>` +
          `<div class="box"><b>Documentos pendientes</b>${list(guide.missing_documents)}</div>` +
          `<div class="box"><b>Pasos sugeridos</b>${list(guide.steps)}</div>` +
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
</html>"""
