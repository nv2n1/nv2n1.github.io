---
title: "ng_socket(4)"
name: "ng_socket"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_socket/"
description: "ng_socket – netgraph socket node type"
---

<p><code>ng_socket</code> – netgraph socket node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;netgraph/ng_socket.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>A <code>socket</code> node is both a BSD socket and a netgraph node. The <code>ng_socket</code> node type allows user-mode processes to participate in the kernel netgraph(4) networking subsystem using the BSD socket interface. The process must have root privileges to be able to create netgraph sockets however once created, any process that has one may use it.</p>
<p>A new <code>ng_socket</code> node is created by creating a new socket of type <code>NG_CONTROL</code> in the protocol family <code>PF_NETGRAPH</code>, using the <a href="/docs/linux/man/2-socket/">socket</a>(2) system call. Any control messages received by the node and not having a cookie value of <code>NGM_SOCKET_COOKIE</code> are received by the process, using <a href="/docs/linux/man/2-recvfrom/">recvfrom</a>(2); the socket address argument is a <code>struct sockaddr_ng</code> containing the sender's netgraph address. Conversely, control messages can be sent to any node by calling <a href="/docs/linux/man/2-sendto/">sendto</a>(2), supplying the recipient's address in a <code>struct sockaddr_ng</code>. The <a href="/docs/linux/man/2-bind/">bind</a>(2) system call may be used to assign a global netgraph name to the node.</p>
<p>To transmit and receive netgraph data packets, a <code>NG_DATA</code> socket must also be created using <a href="/docs/linux/man/2-socket/">socket</a>(2) and associated with a <code>ng_socket</code> node. <code>NG_DATA</code> sockets do not automatically have nodes associated with them; they are bound to a specific node via the <a href="/docs/linux/man/2-connect/">connect</a>(2) system call. The address argument is the netgraph address of the <code>ng_socket</code> node already created. Once a data socket is associated with a node, any data packets received by the node are read using <a href="/docs/linux/man/2-recvfrom/">recvfrom</a>(2) and any packets to be sent out from the node are written using <a href="/docs/linux/man/2-sendto/">sendto</a>(2). In the case of data sockets, the <code>struct sockaddr_ng</code> contains the name of the <i>hook</i> on which the data was received or should be sent.</p>
<p>As a special case, to allow netgraph data sockets to be used as stdin or stdout on naive programs, a <a href="/docs/linux/man/2-sendto/">sendto</a>(2) with a NULL sockaddr pointer, a <a href="/docs/linux/man/2-send/">send</a>(2) or a <a href="/docs/linux/man/2-write/">write</a>(2) will succeed in the case where there is exactly ONE hook attached to the socket node, (and thus the path is unambiguous).</p>
<p>There is a user library that simplifies using netgraph sockets; see netgraph(3).</p> <h2>HOOKS</h2>
<p>This node type supports hooks with arbitrary names (as long as they are unique) and always accepts hook connection requests.</p> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_SOCK_CMD_NOLINGER</code></dt> 
<dd>When the last hook is removed from this node, it will shut down as if it had received a <code>NGM_SHUTDOWN</code> message. Attempts to access the sockets associated will return <code>ENOTCONN</code>.</dd> 
<dt><code>NGM_SOCK_CMD_LINGER</code></dt> 
<dd>This is the default mode. When the last hook is removed, the node will continue to exist, ready to accept new hooks until it is explicitly shut down.</dd>
</dl>
<p>All other messages with neither the <code>NGM_SOCKET_COOKIE</code> or <code>NGM_GENERIC_COOKIE</code> will be passed unaltered up the <code>NG_CONTROL</code> socket.</p> <h2>SHUTDOWN</h2>
<p>This node type shuts down and disappears when both the associated <code>NG_CONTROL</code> and <code>NG_DATA</code> sockets have been closed, or a <code>NGM_SHUTDOWN</code> control message is received. In the latter case, attempts to write to the still-open sockets will return <code>ENOTCONN</code>. If the <code>NGM_SOCK_CMD_NOLINGER</code> message has been received, closure of the last hook will also initiate a shutdown of the node.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-socket/">socket</a>(2), netgraph(3), netgraph(4), ng_ksocket(4), ngctl(8)</p> <h2>HISTORY</h2>
<p>The <code>ng_socket</code> node type was implemented in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>Julian Elischer &lt;<a href="mailto:julian@FreeBSD.org">julian@FreeBSD.org</a>&gt;</p> <h2>BUGS</h2>
<p>It is not possible to reject the connection of a hook, though any data received on that hook can certainly be ignored.</p>
<p>The controlling process is not notified of all events that an in-kernel node would be notified of, e.g. a new hook, or hook removal. Some node-initiated messages should be defined for this purpose (to be sent up the control socket).</p>
