---
title: "runc-kill(8)"
name: "runc-kill"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runc-kill/"
description: "runc-kill – send a specified signal to container"
---

<p><b>runc-kill</b> - send a specified signal to container</p>

 <h2>SYNOPSIS</h2>
<pre><code>runc kill container-id [signal]</code></pre><h2>DESCRIPTION</h2>
<p>By default, <b>runc kill</b> sends <b>SIGTERM</b> to the container's initial process only.</p>

<p>A different signal can be specified either by its name (with or without the <b>SIG</b> prefix), or its numeric value. Use <b><a href="/docs/linux/man/1-kill/">kill</a></b>(1) with <b>-l</b> option to list available signals.</p>

 <h2>EXAMPLES</h2>
<p>The following will send a <b>KILL</b> signal to the init process of the <b>ubuntu01</b> container:</p>

<pre># runc kill ubuntu01 KILL
</pre>

 <h2>SEE ALSO</h2>
<p><b>runc</b>(1).</p>
