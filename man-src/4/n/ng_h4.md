---
title: "ng_h4(4)"
name: "ng_h4"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_h4/"
description: "ng_h4 – Netgraph node type that is also an H4 line discipline"
---

<p><code>ng_h4</code> – Netgraph node type that is also an H4 line discipline</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;netgraph/bluetooth/include/ng_h4.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>h4</code> node type is both a persistent Netgraph node type and a H4 line discipline. It implements a Bluetooth HCI UART transport layer as per chapter H4 of the Bluetooth Specification Book v1.1. A new node is created when the corresponding line discipline, <code>H4DISC</code>, is registered on a tty device (see <a href="/docs/linux/man/4-tty/">tty</a>(4)).</p>
<p>The node has a single hook called <code>hook</code>. Incoming bytes received on the tty device are re-assembled into HCI frames (according to the length). Full HCI frames are sent out on the hook. HCI frames received on <code>hook</code> are transmitted out on the tty device. No modification to the data is performed in either direction. While the line discipline is installed on a tty, the normal read and write operations are unavailable, returning <code>EIO</code>.</p>
<p>Information about the node is available via the netgraph <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) command <code>NGIOCGINFO</code>. This command returns a <var>struct nodeinfo</var> similar to the <code>NGM_NODEINFO</code> netgraph(4) control message.</p> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>
<dl> 
<dt><var>hook</var></dt> 
<dd>single HCI frame contained in single <var>mbuf</var> structure.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_H4_NODE_RESET</code></dt> 
<dd>Reset the node.</dd> 
<dt><code>NGM_H4_NODE_GET_STATE</code></dt> 
<dd>Returns current receiving state for the node.</dd> 
<dt><code>NGM_H4_NODE_GET_DEBUG</code></dt> 
<dd>Returns an integer containing the current debug level for the node.</dd> 
<dt><code>NGM_H4_NODE_SET_DEBUG</code></dt> 
<dd>This command takes an integer argument and sets current debug level for the node.</dd> 
<dt><code>NGM_H4_NODE_GET_QLEN</code></dt> 
<dd>Returns current length of outgoing queue for the node.</dd> 
<dt><code>NGM_H4_NODE_SET_QLEN</code></dt> 
<dd>This command takes an integer argument and sets maximum length of outgoing queue for the node.</dd> 
<dt><code>NGM_H4_NODE_GET_STAT</code></dt> 
<dd>Returns various statistic information for the node, such as: number of bytes (frames) sent, number of bytes (frames) received and number of input (output) errors.</dd> 
<dt><code>NGM_H4_NODE_RESET_STAT</code></dt> 
<dd>Reset all statistic counters to zero.</dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down when the corresponding device is closed (or the line discipline is uninstalled on the device).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), netgraph(4), <a href="/docs/linux/man/4-tty/">tty</a>(4), ngctl(8)</p> <h2>HISTORY</h2>
<p>The <code>h4</code> node type was implemented in FreeBSD 5.0.</p> <h2>AUTHORS</h2>
<p>Maksim Yevmenkin &lt;<a href="mailto:m_evmenkin@yahoo.com">m_evmenkin@yahoo.com</a>&gt;</p> <h2>BUGS</h2>
<p>This node still uses spltty(9) to lock tty layer. This is wrong.</p>
