---
title: "pkgjs-run(1)"
name: "pkgjs-run"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkgjs-run/"
description: "pkgjs-run – pkgjs-run"
---

<p>pkgjs-run – pkgjs-run</p> <h2>SYNOPSIS</h2>
<pre><code>pkgjs-run &lt;target&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Launch script defined in &quot;package.json -&gt; scripts -&gt; &lt;target&gt;&quot; using sh like a &quot;npm run&quot;.</p> <h3>Features:</h3>
<dl> 
 
<dd>- add node_modules/.bin in PATH - ignore git, husky, sudo and su commands - replace all &quot;npm run&quot; by pkgjs-run - replace all &quot;npm install&quot; by pkgjs-install <b>--ignore</b> <b>--no-download</b></dd>
</dl>
