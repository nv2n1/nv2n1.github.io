---
title: "Code::TidyAll::Plugin::JSBeautifier(3)"
name: "code-tidyall-plugin-jsbeautifier"
section: "3"
letter: "c"
url: "/docs/linux/man/3-code-tidyall-plugin-jsbeautifier/"
description: "Code::TidyAll::Plugin::JSBeautifier – Use JavaScript::Beautifier with tidyall"
---

<p>Code::TidyAll::Plugin::JSBeautifier – Use JavaScript::Beautifier with tidyall</p> <h2>SYNOPSIS</h2>
<p>This module requires Code::TidyAll.</p><pre><code>   In the .tidyallrc configuration file add:
   [JSBeautifier]
   select = static/**/*.js</code></pre><p>Then run</p><pre><code>   tidyall -a</code></pre><h2>DESCRIPTION</h2>
<p>Runs &quot;js_beautify&quot; of JavaScript::Beautifier, a JavaScript tidier implemented in Perl.</p> <h2>INSTALLATION</h2>
<pre>    cpanm Code::TidyAll
</pre> <h2>CONFIGURATION</h2>
<dl> 
<dt>argv</dt> 
<dd>Arguments to pass to js_beautify</dd> 
<dt>cmd</dt> 
<dd>Full path to js_beautify</dd>
</dl>
