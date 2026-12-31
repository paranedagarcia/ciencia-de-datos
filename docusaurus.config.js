// @ts-check
// `@type` JSDoc annotations allow editor autocompletion and type checking
// (when paired with `@ts-check`).
// There are various equivalent ways to declare your Docusaurus config.
// See: https://docusaurus.io/docs/api/docusaurus-config

import {themes as prismThemes} from 'prism-react-renderer';
import rehypeKatex from 'rehype-katex';
import remarkMath from 'remark-math';
import {links as footerLinks} from './footer_links.js';

// This runs in Node.js - Don't use client-side code here (browser APIs, JSX...)

/** @type {import('@docusaurus/types').Config} */
const config = {
  title: 'Ciencia de Datos',
  tagline: 'Fundamentos de Ciencia de Datos, de análisis a producción',
  favicon: 'img/favicon.ico',
  staticDirectories: ['public', 'static'],

  markdown: {
    mermaid: true,
    hooks: {
      // Downgrade to warnings so your staging preview or local build won't fail
      onBrokenMarkdownImages: 'warn', 
    },
    remarkRehypeOptions: {
      footnoteLabel: 'Notas al pie',
      footnoteBackLabel: 'Volver a referencia',
    },
  },
  themes: ['@docusaurus/theme-mermaid'],
  // Future flags, see https://docusaurus.io/docs/api/docusaurus-config#future
  future: {
    v4: true, // Improve compatibility with the upcoming Docusaurus v4
  },

  // Set the production url of your site here
  
  // Set the /<baseUrl>/ pathname under which your site is served
  // For GitHub pages deployment, it is often '/<projectName>/'

  // GitHub pages deployment config.
  // If you aren't using GitHub pages, you don't need these.
  url: 'https://paranedagarcia.github.io',
  organizationName: 'paranedagarcia', // Usually your GitHub org/user name.
  projectName: 'ciencia-de-datos', // Usually your repo name.
  deploymentBranch: 'gh-pages',
  baseUrl: '/ciencia-de-datos/',
  trailingSlash: false,
  onBrokenLinks: 'throw',
  // Even if you don't use internationalization, you can use this field to set
  // useful metadata like html lang. For example, if your site is Chinese, you
  // may want to replace "en" with "zh-Hans".
  i18n: {
    defaultLocale: 'es',
    locales: ['es'],
  },

  presets: [
    [
      'classic',
      /** @type {import('@docusaurus/preset-classic').Options} */
      ({
        docs: {
          sidebarPath: './sidebars.js',
          // Please change this to your repo.
          rehypePlugins: [rehypeKatex],
          remarkPlugins: [remarkMath],
        },
        blog: {
          showReadingTime: true,
          feedOptions: {
            type: ['rss', 'atom'],
            xslt: true,
          },
          // Please change this to your repo.
          // Remove this to remove the "edit this page" links.
          
          // Useful options to enforce blogging best practices
          onInlineTags: 'warn',
          onInlineAuthors: 'warn',
          onUntruncatedBlogPosts: 'warn',
        },
        theme: {
          customCss: './src/css/custom.css',
        },
        gtag: {
          trackingID: 'G-3V2QKLCVQR',
          anonymizeIP: true
        },
      }),
    ],
  ],

  themeConfig:
    /** @type {import('@docusaurus/preset-classic').ThemeConfig} */
    ({
      metadata: [
        {name: 'description', content: 'Curso de Ciencia de Datos. Aprende los fundamentos de la Ciencia de Datos, desde la estadística, probabilidades, análisis y salida a producción, con Python, SQL y Scikit-learn.'},
        {name: 'keywords', content: 'ia, curso, inteligencia artificial, gestión pública, análisis de datos, ciencia de datos, data science, machine learning, aprendizaje automático, deep learning, aprendizaje profundo, visualización de datos, data visualization, python, r, sql, bash'},
        {name: 'author', content: 'Patricio Araneda'},
        {property: 'og:type', content: 'website' },
        {property: 'og:image', content: '/img/ciencia-de-datos.jpg' },
      ],
      // Replace with your project's social card
      image: 'img/ciencia-de-datos.jpg',
      docs: {
        sidebar: {
          hideable: true,
          },
      },
      colorMode: {
        respectPrefersColorScheme: true,
      },
      navbar: {
        title: 'Ciencia de Datos',
        logo: {
          alt: 'Ciencia de Datos Logo',
          src: 'img/ODC-isotipo.svg',
        },
        items: [
          {
            type: 'docSidebar',
            sidebarId: 'tutorialSidebar',
            position: 'left',
            label: 'Manual de Curso',
          },
          
          {
            href: 'https://github.com/paranedagarcia/ciencia-de-datos',
            label: 'GitHub',
            position: 'right',
          },
        ],
      },
      footer: {
        style: 'dark',
        links: footerLinks,
        copyright: `Copyright © ${new Date().getFullYear()} Patricio Araneda G. | Inteligencia Artificial para la Gestión Pública, Built with Docusaurus. <br /><a href="https://doi.org/10.5281/zenodo.21569010"><img src="/ciencia-de-datos/img/zenodo-doi.svg" alt="DOI" /></a>
        <br /><img src="/ciencia-de-datos/img/cc-by-nc-sa.png" alt="CC-BY-SA 4.0" width="120" />`,
      },
      prism: {
        theme: prismThemes.github,
        darkTheme: prismThemes.dracula,
        additionalLanguages: ['r', 'python', 'javascript', 'bash', 'sql']
      },
    }),
  headTags: [
    {
      tagName: 'script',
      attributes: {
        src: '/ciencia-de-datos/mini-coi.js',
        scope: '/ciencia-de-datos/',
      },
    },
    {
      tagName: 'script',
      attributes: {
        type: 'module',
        src: 'https://pyscript.net/releases/2026.7.3/core.js',
      },
    },
  ],
  stylesheets: [
    {
      href: 'https://cdn.jsdelivr.net/npm/katex@0.13.24/dist/katex.min.css',
      type: 'text/css',
      integrity:
        'sha384-odtC+0UGzzFL/6PNoE8rX/SPcQDXBJ+uRepguP4QkPCm2LBxH3FA3y+fKSiJ+AmM',
      crossorigin: 'anonymous',
    },
    {
      href: 'https://patricioaraneda.cl/public/css/docusaurus/estilos.css',
      type: 'text/css',
      crossorigin: 'anonymous',
    },
    {
      href: 'https://pyscript.net/releases/2026.7.3/core.css',
      type: 'text/css',
      crossorigin: 'anonymous',
    },
  ],
};

export default config;
