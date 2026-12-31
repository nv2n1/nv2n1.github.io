---
title: "umad_set_addr_net(3)"
name: "umad_set_addr_net"
section: "3"
letter: "u"
url: "/docs/linux/man/3-umad_set_addr_net/"
description: "umad_set_addr_net – set MAD address fields within umad buffer using network ordering"
---

<p>umad_set_addr_net – set MAD address fields within umad buffer using network ordering</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/umad.h&gt;
int umad_set_addr_net(void *umad, __be16 dlid, __be32 dqp, int sl, __be32 qkey);</code></pre><h2>DESCRIPTION</h2>
<p><b>umad_set_addr_net()</b> sets the MAD address fields within the specified <i>umad</i> buffer using the provided network ordered fields. <i>dlid</i> is the destination LID. <i>dqp</i> is the destination QP (queue pair). <i>sl</i> is the SL (service level). <i>qkey</i> is the Q_Key (queue key).</p> <h2>RETURN VALUE</h2>
<p><b>umad_set_addr_net()</b> returns 0 on success, and a negative value on errors. Currently, there are no errors indicated.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-umad_set_addr/">umad_set_addr</a></b>(3)</p> <h2>AUTHOR</h2>
<dl> 
<dt>Hal Rosenstock &lt;halr@voltaire.com&gt;</dt> 

</dl>
