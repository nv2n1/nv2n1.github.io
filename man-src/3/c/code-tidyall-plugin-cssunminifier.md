---
title: "Code::TidyAll::Plugin::CSSUnminifier(3)"
name: "code-tidyall-plugin-cssunminifier"
section: "3"
letter: "c"
url: "/docs/linux/man/3-code-tidyall-plugin-cssunminifier/"
description: "Code::TidyAll::Plugin::CSSUnminifier – Runs cssunminifier <https://npmjs.org/package/cssunminifier>, a simple CSS tidier."
---

<pre><code>   In configuration:
   [CSSUnminifier]
   select = static/**/*.css
   argv = -w=2</code></pre><h2>DESCRIPTION</h2>
<p>Runs cssunminifier &lt;https://npmjs.org/package/cssunminifier&gt;, a simple CSS tidier.</p> <h2>INSTALLATION</h2>
<p>Install npm &lt;https://npmjs.org/&gt;, then run</p>

<pre>    npm install cssunminifier -g
</pre> <h2>CONFIGURATION</h2>
<p>This plugin accepts the following configuration options:</p> <h3>argv</h3>
<p>Arguments to pass to &quot;cssunminifier&quot;.</p> <h3>cmd</h3>
<p>The path for the &quot;cssunminifier&quot; command. By default this is just &quot;cssunminifier&quot;, meaning that the user's &quot;PATH&quot; will be searched for the command.</p>
