---
title: "umad_status(3)"
name: "umad_status"
section: "3"
letter: "u"
url: "/docs/linux/man/3-umad_status/"
description: "umad_status – get the status of a umad buffer"
---

<p>umad_status – get the status of a umad buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/umad.h&gt;
int umad_status(void *umad);</code></pre><h2>DESCRIPTION</h2>
<p><b>umad_status()</b> get the internal <i>umad</i> status field.</p> <h2>RETURN VALUE</h2>
<p>After a packet is received, <b>umad_status()</b> returns 0 on a successful receive, or a non zero status. ETIMEDOUT means that the packet had a send-timeout indication. In this case, the transaction ID will be set to the TID of the original request.</p> <h2>AUTHOR</h2>
<dl> 
<dt>Hal Rosenstock &lt;halr@voltaire.com&gt;</dt> 

</dl>
