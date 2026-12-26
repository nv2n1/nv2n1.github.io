---
title: "runc-delete(8)"
name: "runc-delete"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runc-delete/"
description: "runc-delete – delete any resources held by the container"
---

<p><b>runc-delete</b> - delete any resources held by the container</p>

 <h2>SYNOPSIS</h2>
<pre><code>runc delete [--force|-f] container-id</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--force</b>|<b>-f</b></dt> 
<dd>Forcibly delete the running container, using <b>SIGKILL</b> <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7) to stop it first.   </dd>
</dl> <h2>EXAMPLES</h2>
<p>If the container id is <b>ubuntu01</b> and <b>runc list</b> currently shows its status as <b>stopped</b>, the following will delete resources held for <b>ubuntu01</b>, removing it from the <b>runc list</b>:</p>

<pre># runc delete ubuntu01
</pre>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-runc-kill/">runc-kill</a></b>(8), <b><a href="/docs/linux/man/8-runc/">runc</a></b>(8).</p>
