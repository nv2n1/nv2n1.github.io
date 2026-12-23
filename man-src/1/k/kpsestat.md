---

title: "kpsestat(1)"
name: "kpsestat"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kpsestat/"
description: "kpsestat – compute octal mode from mode of existing file"
---

<p>kpsestat – compute octal mode from mode of existing file</p> <h2>SYNOPSIS</h2>
<pre><code>kpsestat mode file</code></pre><h2>DESCRIPTION</h2>
<p><b>kpsestat</b> prints the octal permission of <i>file</i> modified according to <i>mode</i> on standard output. The <i>mode</i> parameter accepts a subset of the symbolic permissions accepted by <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1). Use <b>=</b> as the mode to obtain the unchanged permissions.</p> <h2>OPTIONS</h2>
<p><b>kpsestat</b> accepts the following options:</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print help message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1).</p>
