---
title: "Code::TidyAll::Plugin::JSBeautify(3)"
name: "code-tidyall-plugin-jsbeautify"
section: "3"
letter: "c"
url: "/docs/linux/man/3-code-tidyall-plugin-jsbeautify/"
description: "Code::TidyAll::Plugin::JSBeautify – Use js-beautify with tidyall"
---

<p>Code::TidyAll::Plugin::JSBeautify – Use js-beautify with tidyall</p> <h2>VERSION</h2>
<p>version 0.85</p> <h2>SYNOPSIS</h2>
<pre><code>   In configuration:
   [JSBeautify]
   select = static/**/*.js
   argv = --indent-size 2 --brace-style expand</code></pre><h2>DESCRIPTION</h2>
<p>Runs js-beautify &lt;https://npmjs.org/package/js-beautify&gt;, a JavaScript tidier.</p> <h2>INSTALLATION</h2>
<p>Install npm &lt;https://npmjs.org/&gt;, then run</p>

<pre>    npm install js-beautify -g
</pre>
<p>Do not confuse this with the &quot;jsbeautify&quot; command, which is provided by the JavaScript::Beautifier module.</p> <h2>CONFIGURATION</h2>
<p>This plugin accepts the following configuration options:</p> <h3>argv</h3>
<p>Arguments to pass to &quot;js-beautify&quot;.</p> <h3>cmd</h3>
<p>The path for the &quot;js-beautify&quot; command. By default this is just &quot;js-beautify&quot;, meaning that the user's &quot;PATH&quot; will be searched for the command.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/perl-code-tidyall/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Code-TidyAll can be found at &lt;https://github.com/houseabsolute/perl-code-tidyall&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 - 2025 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
