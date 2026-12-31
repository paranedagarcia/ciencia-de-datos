import React from 'react';
import OriginalCodeBlock from '@theme-original/CodeBlock';
import PyEditor from '@site/src/components/PyEditor';

function extractCodeText(children) {
  if (typeof children === 'string') return children;
  if (Array.isArray(children) && children.every((c) => typeof c === 'string')) {
    return children.join('');
  }
  return null;
}

function parseMetaAttr(metastring, name) {
  const regex = new RegExp(`(?:^|\\s)${name}="([^"]*)"`);
  const match = metastring.match(regex);
  return match ? match[1] : undefined;
}

export default function CodeBlockWrapper(props) {
  const { children, className = '', metastring = '', title, language } = props;

  const isPython =
    /\blanguage-(?:python|py)\b/i.test(className) ||
    /^(?:python|py)$/i.test(language || '');
  const isRunnable = /(?:^|\s)run(?:\s|$)/.test(metastring);

  if (isPython && isRunnable) {
    const codeText = extractCodeText(children);
    if (codeText !== null) {
      const runtime = parseMetaAttr(metastring, 'runtime') || 'py';
      const env = parseMetaAttr(metastring, 'env');
      const packagesRaw = parseMetaAttr(metastring, 'packages');
      const packages = packagesRaw
        ? packagesRaw
            .split(',')
            .map((p) => p.trim())
            .filter(Boolean)
        : undefined;
      const parsedTitle = title || parseMetaAttr(metastring, 'title');

      return (
        <PyEditor
          code={codeText}
          runtime={runtime}
          env={env}
          packages={packages}
          title={parsedTitle}
        />
      );
    }
  }

  return <OriginalCodeBlock {...props} />;
}
