import React, { useEffect, useRef } from 'react';
import BrowserOnly from '@docusaurus/BrowserOnly';
import styles from './styles.module.css';

function normalizeCode(raw) {
  if (typeof raw === 'string') {
    return raw.replace(/^\n+|\n+$/g, '');
  }
  if (Array.isArray(raw)) {
    return raw.join('').replace(/^\n+|\n+$/g, '');
  }
  return '';
}

function normalizePackages(packages) {
  if (!packages) return [];
  if (Array.isArray(packages)) {
    return packages.map((p) => String(p).trim()).filter(Boolean);
  }
  if (typeof packages === 'string') {
    return packages
      .split(',')
      .map((p) => p.trim())
      .filter(Boolean);
  }
  return [];
}

function buildConfigJson(config, packages, files) {
  let merged = {};

  if (typeof config === 'string' && config.trim()) {
    try {
      const parsed = JSON.parse(config);
      if (parsed && typeof parsed === 'object') {
        merged = { ...parsed };
      }
    } catch {
      // Si es una ruta a archivo de configuración externo (.json / .toml), devolverla tal cual
      return config.trim();
    }
  } else if (config && typeof config === 'object') {
    merged = { ...config };
  }

  const pkgList = normalizePackages(packages);
  if (pkgList.length > 0) {
    const existing = Array.isArray(merged.packages) ? merged.packages : [];
    merged.packages = Array.from(new Set([...existing, ...pkgList]));
  }

  if (files && typeof files === 'object' && Object.keys(files).length > 0) {
    merged.files = { ...(merged.files || {}), ...files };
  }

  return Object.keys(merged).length > 0 ? JSON.stringify(merged) : '';
}

const envConfigOwner = new Map();
let outputSeq = 0;

const PLOTLY_CDN_URL =
  'https://cdn.jsdelivr.net/npm/plotly.js-dist-min@2.35.2/plotly.min.js';
let plotlyLoadPromise = null;

function ensurePlotlyJs() {
  if (typeof window === 'undefined') {
    return Promise.reject(new Error('Window unavailable'));
  }
  if (window.Plotly) {
    return Promise.resolve(window.Plotly);
  }
  if (!plotlyLoadPromise) {
    plotlyLoadPromise = new Promise((resolve, reject) => {
      const existing = document.querySelector(
        `script[src="${PLOTLY_CDN_URL}"]`
      );
      if (existing) {
        existing.addEventListener('load', () => resolve(window.Plotly));
        existing.addEventListener('error', reject);
        return;
      }
      const s = document.createElement('script');
      s.src = PLOTLY_CDN_URL;
      s.crossOrigin = 'anonymous';
      s.async = true;
      s.onload = () => resolve(window.Plotly);
      s.onerror = (err) => {
        plotlyLoadPromise = null;
        reject(err);
      };
      document.head.appendChild(s);
    });
  }
  return plotlyLoadPromise;
}

function ensurePlotlyRendererRegistered() {
  if (typeof window === 'undefined' || window.__pyEditorRenderPlotly) return;
  window.__pyEditorRenderPlotly = (outputId, figJson) => {
    const out = document.getElementById(outputId);
    if (!out) return;
    const plotDiv = document.createElement('div');
    plotDiv.className = 'py-editor-plotly';
    plotDiv.textContent = 'Cargando gráfico interactivo de Plotly...';
    out.appendChild(plotDiv);

    ensurePlotlyJs()
      .then((Plotly) => {
        const parsed = JSON.parse(figJson);
        const layout = { ...(parsed.layout || {}), autosize: true };
        // Evita desbordamiento horizontal si el usuario definió width fijo grande (p. ej. 1200)
        delete layout.width;
        plotDiv.textContent = '';
        return Plotly.newPlot(plotDiv, parsed.data || [], layout, {
          responsive: true,
        });
      })
      .catch((err) => {
        plotDiv.textContent = `Error al renderizar gráfico Plotly: ${String(err)}`;
      });
  };
}

const URLLIB_SHIM = `
try:
    import urllib.request as _pye_ureq
    from pyodide.http import open_url as _pye_open_url
    if getattr(_pye_ureq.urlopen, "__name__", "") != "_pyeditor_urlopen":
        import io as _pye_uio, os as _pye_uos, tempfile as _pye_utmp
        from email.message import Message as _pye_Msg
        class _PyEditorHTTPResponse(_pye_uio.BytesIO):
            def __init__(self, data, url):
                super().__init__(data)
                self.url = url
                self.status = 200
                self.code = 200
                self.headers = _pye_Msg()
            def geturl(self):
                return self.url
            def getcode(self):
                return self.status
            def info(self):
                return self.headers
            def __enter__(self):
                return self
            def __exit__(self, *args):
                self.close()
        def _pyeditor_urlopen(url, *args, **kwargs):
            _u = url.full_url if hasattr(url, "full_url") else str(url)
            _data = _pye_open_url(_u).getvalue().encode("utf-8")
            return _PyEditorHTTPResponse(_data, _u)
        def _pyeditor_urlretrieve(url, filename=None, reporthook=None, data=None):
            _u = url.full_url if hasattr(url, "full_url") else str(url)
            _raw = _pye_open_url(_u).getvalue().encode("utf-8")
            if filename is None:
                _f = _pye_utmp.NamedTemporaryFile(delete=False)
                _f.write(_raw)
                _f.close()
                return _f.name, _pye_Msg()
            _parent = _pye_uos.path.dirname(str(filename))
            if _parent:
                _pye_uos.makedirs(_parent, exist_ok=True)
            with open(filename, "wb") as _fp:
                _fp.write(_raw)
            return filename, _pye_Msg()
        _pye_ureq.urlopen = _pyeditor_urlopen
        _pye_ureq.urlretrieve = _pyeditor_urlretrieve
    import sys as _pye_usys2
    if "seaborn.utils" in _pye_usys2.modules:
        _pye_sutils = _pye_usys2.modules["seaborn.utils"]
        _pye_sutils.urlopen = _pye_ureq.urlopen
        _pye_sutils.urlretrieve = _pye_ureq.urlretrieve
except ImportError:
    pass
`.trim();

function buildBeforeRunShim(outputId) {
  return `
import sys as _pye_sys
_pye_sys._pyeditor_output_id = "${outputId}"

import builtins
if getattr(builtins.input, "__name__", "") != "_pyeditor_input":
    from pyscript import window as _pyeditor_window
    try:
        from pyscript.ffi import is_none as _pyeditor_is_none
    except Exception:
        _pyeditor_is_none = lambda v: v is None
    def _pyeditor_input(prompt=""):
        _prompt = "" if prompt is None else str(prompt)
        _res = _pyeditor_window.prompt(_prompt)
        if _pyeditor_is_none(_res):
            raise EOFError("Entrada cancelada por el usuario")
        _val = str(_res)
        print(f"{_prompt}{_val}")
        return _val
    builtins.input = _pyeditor_input

${URLLIB_SHIM}

try:
    import matplotlib as _pye_mpl
    _pye_mpl.use("Agg")
    import matplotlib.pyplot as _pye_plt
    if getattr(_pye_plt.show, "__name__", "") != "_pyeditor_plt_show":
        import io as _pye_io, base64 as _pye_b64
        from pyscript import document as _pye_doc
        def _pyeditor_plt_show(*args, **kwargs):
            _tid = getattr(_pye_sys, "_pyeditor_output_id", None)
            _out = _pye_doc.getElementById(_tid) if _tid else None
            for _num in list(_pye_plt.get_fignums()):
                _fig = _pye_plt.figure(_num)
                _buf = _pye_io.BytesIO()
                _fig.savefig(_buf, format="png", bbox_inches="tight", dpi=110)
                _b64 = _pye_b64.b64encode(_buf.getvalue()).decode("ascii")
                if _out is not None:
                    _img = _pye_doc.createElement("img")
                    _img.src = "data:image/png;base64," + _b64
                    _img.className = "py-editor-plot"
                    _out.appendChild(_img)
                _pye_plt.close(_fig)
        _pye_plt.show = _pyeditor_plt_show
except ImportError:
    pass

try:
    import plotly.basedatatypes as _pye_pbd
    if getattr(_pye_pbd.BaseFigure.show, "__name__", "") != "_pyeditor_plotly_show":
        from pyscript import window as _pye_pwin
        def _pyeditor_plotly_show(self, *args, **kwargs):
            _tid = getattr(_pye_sys, "_pyeditor_output_id", None)
            if _tid and hasattr(_pye_pwin, "__pyEditorRenderPlotly"):
                _pye_pwin.__pyEditorRenderPlotly(_tid, self.to_json())
        _pye_pbd.BaseFigure.show = _pyeditor_plotly_show
except ImportError:
    pass
`.trim();
}

function PyEditorMount({ code, runtime, env, setup, configJson }) {
  const containerRef = useRef(null);

  useEffect(() => {
    ensurePlotlyRendererRegistered();
    const container = containerRef.current;
    if (!container) return undefined;

    container.innerHTML = '';

    const script = document.createElement('script');
    script.type = runtime === 'mpy' ? 'mpy-editor' : 'py-editor';

    if (env) {
      script.setAttribute('env', env);
    }
    if (setup) {
      script.setAttribute('setup', '');
    } else {
      const outputId = `py-editor-out-${++outputSeq}`;
      const outputDiv = document.createElement('div');
      outputDiv.id = outputId;
      container.appendChild(outputDiv);
      script.setAttribute('output', outputId);
      script.setAttribute('onbeforerun', buildBeforeRunShim(outputId));
    }

    const envKey = env ? `${runtime}-${env}` : null;
    if (envKey) {
      if (!envConfigOwner.has(envKey)) {
        envConfigOwner.set(envKey, script);
        if (configJson) {
          script.setAttribute('config', configJson);
        }
      }
    } else if (configJson) {
      script.setAttribute('config', configJson);
    }

    script.textContent = setup && runtime !== 'mpy' ? `${URLLIB_SHIM}\n${code}` : code;
    container.appendChild(script);

    return () => {
      if (
        envKey &&
        envConfigOwner.get(envKey) === script &&
        !script.type.endsWith('-active')
      ) {
        envConfigOwner.delete(envKey);
      }
      container.innerHTML = '';
    };
  }, [code, runtime, env, setup, configJson]);

  return <div ref={containerRef} suppressHydrationWarning />;
}

export default function PyEditor({
  code,
  children,
  runtime = 'py',
  env,
  setup = false,
  packages,
  files,
  config,
  title,
}) {
  const normalizedCode = normalizeCode(code !== undefined ? code : children);
  const pkgList = normalizePackages(packages);
  const configJson = buildConfigJson(config, pkgList, files);

  if (setup) {
    return (
      <div style={{ display: 'none' }} aria-hidden="true">
        <BrowserOnly fallback={null}>
          {() => (
            <PyEditorMount
              code={normalizedCode}
              runtime={runtime}
              env={env}
              setup
              configJson={configJson}
            />
          )}
        </BrowserOnly>
      </div>
    );
  }

  const runtimeLabel =
    runtime === 'mpy' ? 'MicroPython' : 'Python 3';

  return (
    <div className={styles.wrapper}>
      <div className={styles.header}>
        <div className={styles.headerLeft}>
          {title && <span className={styles.title}>{title}</span>}
          <span className={styles.badge}>{runtimeLabel}</span>
          {pkgList.length > 0 && (
            <span className={styles.pkgBadge}>{pkgList.join(', ')}</span>
          )}
        </div>
        <span className={styles.hint}>▶ o Ctrl+Enter para ejecutar</span>
      </div>
      <div className={styles.editorArea}>
        <BrowserOnly
          fallback={
            <pre className={styles.fallbackPre}>
              <code>{normalizedCode}</code>
            </pre>
          }
        >
          {() => (
            <PyEditorMount
              code={normalizedCode}
              runtime={runtime}
              env={env}
              setup={false}
              configJson={configJson}
            />
          )}
        </BrowserOnly>
      </div>
    </div>
  );
}
