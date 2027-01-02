---
title: "glab-duo-ask(1)"
name: "glab-duo-ask"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-duo-ask/"
description: "glab-duo-ask – Generate Git commands from natural language."
---

<p>glab-duo-ask – Generate Git commands from natural language.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab duo ask [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Generate Git commands from natural language.</p>

 <h2>OPTIONS</h2>
<p><b>--git</b>[=true] 	Ask a question about Git.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre>$ glab duo ask list last 10 commit titles
# =&gt; A list of Git commands to show the titles of the latest 10 commits with an explanation and an option to execute the commands.
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-duo(1)</b></p>
