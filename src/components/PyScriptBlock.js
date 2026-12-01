import React, { useEffect, useRef, useState } from 'react';
import BrowserOnly from '@docusaurus/BrowserOnly';

export default function PyScriptBlock({ code, packages = [], terminal = true }) {
  return (
    <BrowserOnly fallback={<div>Cargando entorno Python...</div>}>
      {() => <PyScriptRunner code={code} packages={packages} terminal={terminal} />}
    </BrowserOnly>
  );
}

function PyScriptRunner({ code, packages, terminal }) {
  const containerRef = useRef(null);
  const [outputId] = useState(() => `py-output-${Math.random().toString(36).substring(2, 9)}`);
  const [status, setStatus] = useState('Descargando PyScript y paquetes (puede tardar unos segundos)...');

  useEffect(() => {
    if (!containerRef.current) return;
    containerRef.current.innerHTML = '';

    // 1. Crea la etiqueta <script type="py"> en el DOM primero
    const scriptEl = document.createElement('script');
    scriptEl.type = 'py';
    if (terminal) {
      scriptEl.setAttribute('terminal', '');
    }
    if (packages.length > 0) {
      scriptEl.setAttribute('config', JSON.stringify({ packages }));
    }
    scriptEl.textContent = code.replaceAll('__TARGET__', outputId);
    containerRef.current.appendChild(scriptEl);

    // 2. Carga el CSS de PyScript si no existe
    if (!document.getElementById('pyscript-css')) {
      const link = document.createElement('link');
      link.id = 'pyscript-css';
      link.rel = 'stylesheet';
      link.href = 'https://pyscript.net';
      document.head.appendChild(link);
    }

    // 3. Carga el JS de PyScript después de que el bloque ya está en pantalla
    if (!document.getElementById('pyscript-js')) {
      const coreScript = document.createElement('script');
      coreScript.id = 'pyscript-js';
      coreScript.type = 'module';
      coreScript.src = 'https://pyscript.net';
      coreScript.onload = () => setStatus('');
      document.body.appendChild(coreScript);
    } else {
      setStatus('');
    }
  }, [code, packages, terminal, outputId]);

  return (
    <div style={{ margin: '1rem 0', padding: '1rem', border: '1px solid var(--ifm-color-emphasis-300)', borderRadius: '8px' }}>
      {status && <div style={{ fontSize: '0.9rem', color: 'gray', marginBottom: '0.5rem' }}>{status}</div>}
      <div ref={containerRef} />
      <div id={outputId} style={{ marginTop: '1rem' }} />
    </div>
  );
}

