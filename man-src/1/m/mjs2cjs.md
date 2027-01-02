---
title: "mjs2cjs(1)"
name: "mjs2cjs"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mjs2cjs/"
description: "mjs2cjs – mjs2cjs"
---

<p>mjs2cjs – mjs2cjs</p> <h2>SYNOPSIS</h2>
<pre><code>mjs2cjs &lt;start_file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>mjs2cjs uses a generic rollup.config.mjs to generate a commonjs file in dist subdirectory.</p>
<p>Output name is extracted from package.json (field &quot;main&quot;) or fallback to index.cjs</p> <h2>OPTIONS</h2>
<p><b>-b</b> (&quot;bundle&quot;): build a bundle file</p>
<p><b>-o</b> (&quot;out&quot;): outfile</p>
<p><b>-a</b> (&quot;auto&quot;): automatically transform &quot;type:module&quot; package into mix cjs/mjs</p>
<p>Note for &quot;-a&quot; option: This option not only build commonjs file but also modify package.json. And if a debian/index.cjs exists, it is installed and used in &quot;package.json-&gt;exports-&gt;require&quot; field. This permits one to write a wrapper when API change. Option &quot;-a&quot; is usable if and only if module is a pure ES module (declared as type:module in package.json).</p> <h2>COPYRIGHT</h2>
<p>Copyright © Yadd &lt;yadd@debian.org&gt;</p>
<p>Licensed under GPL-2+ (see <i>/usr/share/common-licenses/GPL-2</i>)</p>
