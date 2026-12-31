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
`.trim();
}

function PyEditorMount({ code, runtime, env, setup, configJson }) {
  const containerRef = useRef(null);

  useEffect(() => {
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

    script.textContent = code;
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
    runtime === 'mpy' ? 'MicroPython' : 'Python 3 · Pyodide';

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
