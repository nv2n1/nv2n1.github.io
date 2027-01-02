---
title: "toolbox-help(1)"
name: "toolbox-help"
section: "1"
letter: "t"
url: "/docs/linux/man/1-toolbox-help/"
description: "toolbox-help – Display help information about Toolbox"
---

<p>toolbox-help – Display help information about Toolbox</p>
 <h2>SYNOPSIS</h2>
<pre><code>toolbox help [COMMAND]</code></pre><h2>DESCRIPTION</h2>
<p>When no COMMAND is specified, the <b>toolbox(1)</b> manual is shown. If a COMMAND is specified, a manual page for that command is brought up.</p>

<p>Note that <b>toolbox --help ...</b> is identical to <b>toolbox help ...</b> because the former is internally converted to the latter.</p>

<p>This page can be displayed with <b>toolbox help help</b> or <b>toolbox help --help</b>.</p>
 <h2>EXAMPLES</h2> <h3>Show the toolbox manual</h3>
<pre>$ toolbox help
</pre>
 <h3>Show the manual for the create command</h3>
<pre>$ toolbox help create
</pre>
 <h2>SEE ALSO</h2>
<p><b>toolbox(1)</b></p>
