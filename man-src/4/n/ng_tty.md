---
title: "ng_tty(4)"
name: "ng_tty"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_tty/"
description: "ng_tty – netgraph node type that is also a TTY hook"
---

<p><code>ng_tty</code> – netgraph node type that is also a TTY hook</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/ttycom.h&gt;
#include &lt;netgraph/ng_tty.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>tty</code> node type is both a netgraph node type and a TTY hook.</p>
<p>The node has a single hook called <code>hook</code>. Incoming bytes received on the tty device are sent out on this hook, and frames received on <code>hook</code> are transmitted out on the tty device. No modification to the data is performed in either direction. While the hook is installed on a tty, the normal read and write operations are unavailable, returning <code>EIO</code>.</p>
<p>Incoming data is delivered directly to ng_tty via the tty bypass hook as a buffer pointer and length, this is converted to a mbuf and passed to the peer.</p>
<p>The node supports an optional “hot character”. If the driver can not deliver data directly to the tty bypass hook then each character is input one at a time. If set to non-zero and bypass mode is unavailable, incoming data from the tty device is queued until this character is seen. This avoids sending lots of mbufs containing a small number of bytes, but introduces potentially infinite latency. The default hot character is 0x7e, consistent with <code>hook</code> being connected to a ng_async(4) type node. The hot character has no effect on the transmission of data.</p> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>
<dl> 
<dt><var>hook</var></dt> 
<dd><a href="/docs/linux/man/4-tty/">tty</a>(4) serial data contained in <code>mbuf</code> structures, with arbitrary inter-frame boundaries.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_TTY_SET_HOTCHAR</code></dt> 
<dd>This command takes an integer argument and sets the hot character from the lower 8 bits. A hot character of zero disables queueing, so that all received data is forwarded immediately.</dd> 
<dt><code>NGM_TTY_GET_HOTCHAR</code></dt> 
<dd>Returns an integer containing the current hot character in the lower eight bits.</dd> 
<dt><code>NGM_TTY_SET_TTY</code></dt> 
<dd>This command takes integer process ID and file descriptor of open tty and registers the tty hooks.</dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down when the corresponding device is closed.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), netgraph(4), ng_async(4), <a href="/docs/linux/man/4-tty/">tty</a>(4), ngctl(8)</p> <h2>HISTORY</h2>
<p>The <code>ng_tty</code> node type was implemented in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>Archie Cobbs &lt;<a href="mailto:archie@FreeBSD.org">archie@FreeBSD.org</a>&gt; <br/> Andrew Thompson &lt;<a href="mailto:thompsa@FreeBSD.org">thompsa@FreeBSD.org</a>&gt;</p> <h2>BUGS</h2>
<p>The serial driver code also has a notion of a “hot character”. Unfortunately, this value is statically defined in terms of the line discipline and cannot be changed. Therefore, if a hot character other than 0x7e (the default) is set for the <code>ng_tty</code> node, the node has no way to convey this information to the serial driver, and sub-optimal performance may result.</p>
