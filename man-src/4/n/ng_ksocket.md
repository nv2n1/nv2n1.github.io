---
title: "ng_ksocket(4)"
name: "ng_ksocket"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_ksocket/"
description: "ng_ksocket – kernel socket netgraph node type"
---

<p><code>ng_ksocket</code> – kernel socket netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;netgraph/ng_ksocket.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>A <code>ksocket</code> node is both a netgraph node and a BSD socket. The <code>ng_ksocket</code> node type allows one to open a socket inside the kernel and have it appear as a Netgraph node. The <code>ng_ksocket</code> node type is the reverse of the socket node type (see ng_socket(4)): whereas the socket node type enables the user-level manipulation (via a socket) of what is normally a kernel-level entity (the associated Netgraph node), the <code>ng_ksocket</code> node type enables the kernel-level manipulation (via a Netgraph node) of what is normally a user-level entity (the associated socket).</p>
<p>A <code>ng_ksocket</code> node allows at most one hook connection. Connecting to the node is equivalent to opening the associated socket. The name given to the hook determines what kind of socket the node will open (see below). When the hook is disconnected and/or the node is shutdown, the associated socket is closed.</p> <h2>HOOKS</h2>
<p>This node type supports a single hook connection at a time. The name of the hook must be of the form <i>&lt;family&gt;/&lt;type&gt;/&lt;proto&gt;</i>, where the <i>family</i>, <i>type</i>, and <i>proto</i> are the decimal equivalent of the same arguments to <a href="/docs/linux/man/2-socket/">socket</a>(2). Alternately, aliases for the commonly used values are accepted as well. For example <code>inet/dgram/udp</code> is a more readable but equivalent version of <code>2/2/17</code>.</p>
<p>Data received into socket is sent out via hook. Data received on hook is sent out from socket, if the latter is connected (an <code>NGM_KSOCKET_CONNECT</code> was sent to node before). If socket is not connected, destination <var>struct sockaddr</var> must be supplied in an mbuf tag with cookie <code>NGM_KSOCKET_COOKIE</code> and type <code>NG_KSOCKET_TAG_SOCKADDR</code> attached to data. Otherwise <code>ng_ksocket</code> will return <code>ENOTCONN</code> to sender.</p> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_KSOCKET_BIND</code> (<code>bind</code>)</dt> 
<dd>This functions exactly like the <a href="/docs/linux/man/2-bind/">bind</a>(2) system call. The <var>struct sockaddr</var> socket address parameter should be supplied as an argument.</dd> 
<dt><code>NGM_KSOCKET_LISTEN</code> (<code>listen</code>)</dt> 
<dd>This functions exactly like the <a href="/docs/linux/man/2-listen/">listen</a>(2) system call. The backlog parameter (a single 32 bit <code>int</code>) should be supplied as an argument.</dd> 
<dt><code>NGM_KSOCKET_CONNECT</code> (<code>connect</code>)</dt> 
<dd>This functions exactly like the <a href="/docs/linux/man/2-connect/">connect</a>(2) system call. The <var>struct sockaddr</var> destination address parameter should be supplied as an argument.</dd> 
<dt><code>NGM_KSOCKET_ACCEPT</code> (<code>accept</code>)</dt> 
<dd>Equivalent to the <a href="/docs/linux/man/2-accept/">accept</a>(2) system call on a non-blocking socket. If there is a pending connection on the queue, a new socket and a corresponding cloned node are created. Returned are the cloned node's ID and a peer name (as <var>struct sockaddr</var>). If there are no pending connections, this control message returns nothing, and a connected node will receive the above message asynchronously, when a connection is established. <p>A cloned node supports a single hook with an arbitrary name. If not connected, a node disappears when its parent node is destroyed. Once connected, it becomes an independent node.</p> </dd> 
<dt><code>NGM_KSOCKET_GETNAME</code> (<code>getname</code>)</dt> 
<dd>Equivalent to the <a href="/docs/linux/man/2-getsockname/">getsockname</a>(2) system call. The name is returned as a <var>struct sockaddr</var> in the arguments field of the reply.</dd> 
<dt><code>NGM_KSOCKET_GETPEERNAME</code> (<code>getpeername</code>)</dt> 
<dd>Equivalent to the <a href="/docs/linux/man/2-getpeername/">getpeername</a>(2) system call. The name is returned as a <var>struct sockaddr</var> in the arguments field of the reply.</dd> 
<dt><code>NGM_KSOCKET_SETOPT</code> (<code>setopt</code>)</dt> 
<dd>Equivalent to the <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2) system call, except that the option name, level, and value are passed in a <var>struct ng_ksocket_sockopt</var>.</dd> 
<dt><code>NGM_KSOCKET_GETOPT</code> (<code>getopt</code>)</dt> 
<dd>Equivalent to the <a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2) system call, except that the option is passed in a <var>struct ng_ksocket_sockopt</var>. When sending this command, the <code>value</code> field should be empty; upon return, it will contain the retrieved value.</dd>
</dl> <h2>ASCII FORM CONTROL MESSAGES</h2>
<p>For control messages that pass a <var>struct sockaddr</var> in the argument field, the normal ASCII equivalent of the C structure is an acceptable form. For the <code>PF_INET</code> and <code>PF_LOCAL</code> address families, a more convenient form is also used, which is the protocol family name, followed by a slash, followed by the actual address. For <code>PF_INET</code>, the address is an IP address followed by an optional colon and port number. For <code>PF_LOCAL</code>, the address is the pathname as a doubly quoted string.</p>
<p>Examples:</p>
<dl> 
<dt><code>PF_LOCAL</code></dt> 
<dd>local/&quot;/tmp/foo.socket&quot;</dd> 
<dt><code>PF_INET</code></dt> 
<dd>inet/192.168.1.1:1234</dd> 
<dt>Other</dt> 
<dd><code>{ family=16 len=16 data=[0x70 0x00 0x01 0x23] }</code></dd>
</dl>
<p>For control messages that pass a <var>struct ng_ksocket_sockopt</var>, the normal ASCII form for that structure is used. In the future, more convenient encoding of the more common socket options may be supported.</p>
<p>Setting socket options example:</p>
<dl> 
<dt>Set FIB 2 for a socket (SOL_SOCKET, SO_SETFIB):</dt> 
<dd><code>setopt { level=0xffff name=0x1014 data=[ 2 ] }</code></dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when the hook is disconnected. Shutdown of the node closes the associated socket.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-socket/">socket</a>(2), netgraph(4), ng_socket(4), ngctl(8), mbuf_tags(9), socket(9)</p> <h2>HISTORY</h2>
<p>The <code>ng_ksocket</code> node type was implemented in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>Archie Cobbs &lt;<a href="mailto:archie@FreeBSD.org">archie@FreeBSD.org</a>&gt;</p>
