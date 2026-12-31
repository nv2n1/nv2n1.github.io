---
title: "umad_poll(3)"
name: "umad_poll"
section: "3"
letter: "u"
url: "/docs/linux/man/3-umad_poll/"
description: "umad_poll – poll umad"
---

<p>umad_poll – poll umad</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/umad.h&gt;
int umad_poll(int portid, int timeout_ms);</code></pre><h2>DESCRIPTION</h2>
<p><b>umad_poll()</b> waits up to <i>timeout_ms</i> milliseconds for a packet to be received from the port specified by <i>portid.</i> Once a packet is ready to be read, the function returns 0. After that the packet can be read using <b>umad_recv().</b> Otherwise, -ETIMEDOUT is returned. Note that successfully polling a port does not guarantee that the subsequent <b>umad_recv()</b> will be non blocking when several threads are using the same port. Instead, use a <i>timeout_ms</i> parameter of zero to <b>umad_recv()</b> to ensure a non-blocking read.</p> <h2>RETURN VALUE</h2>
<p><b>umad_poll()</b> returns 0 on success, and a negative value on error as follows: <br/> -EINVAL invalid port handle or agentid <br/> -ETIMEDOUT poll operation timed out <br/> -EIO poll operation failed</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-umad_recv/">umad_recv</a></b>(3)</p> <h2>AUTHOR</h2>
<dl> 
<dt>Hal Rosenstock &lt;halr@voltaire.com&gt;</dt> 

</dl>
