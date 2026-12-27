---
title: "zmq_vmci(7)"
name: "zmq_vmci"
section: "7"
letter: "z"
url: "/docs/linux/man/7-zmq_vmci/"
description: "zmq_vmci – 0MQ transport over virtual machine communicatios interface (VMCI) sockets"
---

<p>zmq_vmci – 0MQ transport over virtual machine communicatios interface (VMCI) sockets</p> <h2>SYNOPSIS</h2>
<p>The VMCI transport passes messages between VMware virtual machines running on the same host, between virtual machine and the host and within virtual machines (inter-process transport like ipc).</p><p>Note</p><p>Communication between a virtual machine and the host is not supported on Mac OS X 10.9 and above.</p><h2>ADDRESSING</h2>
<p>A 0MQ endpoint is a string consisting of a <i>transport</i>:// followed by an <i>address</i>. The <i>transport</i> specifies the underlying protocol to use. The <i>address</i> specifies the transport-specific address to connect to.</p>
<p>For the VMCI transport, the transport is vmci, and the meaning of the <i>address</i> part is defined below.</p> <h3>Binding a socket</h3>
<p>When binding a <i>socket</i> to a local address using <i>zmq_bind()</i> with the <i>vmci</i> transport, the <i>endpoint</i> shall be interpreted as an <i>interface</i> followed by a colon and the TCP port number to use.</p>
<p>An <i>interface</i> may be specified by either of the following:</p>

<p>•The wild-card *, meaning all available interfaces.</p>

<p>•An integer returned by VMCISock_GetLocalCID or @ (ZeroMQ will call VMCISock_GetLocalCID internally).</p>
<p>The port may be specified by:</p>

<p>•A numeric value, usually above 1024 on POSIX systems.</p>

<p>•The wild-card *, meaning a system-assigned ephemeral port.</p> <h3>Unbinding wild-card address from a socket</h3>
<p>When wild-card * <i>endpoint</i> was used in <i>zmq_bind()</i>, the caller should use real <i>endpoint</i> obtained from the ZMQ_LAST_ENDPOINT socket option to unbind this <i>endpoint</i> from a socket using <i>zmq_unbind()</i>.</p> <h3>Connecting a socket</h3>
<p>When connecting a socket to a peer address using <i>zmq_connect()</i> with the <i>vmci</i> transport, the <i>endpoint</i> shall be interpreted as a <i>peer address</i> followed by a colon and the port number to use.</p>
<p>A <i>peer address</i> must be a CID of the peer.</p> <h2>EXAMPLES</h2>
<p><b>Assigning a local address to a socket</b>.</p>
 <pre>//  VMCI port 5555 on all available interfaces
rc = zmq_bind(socket, &quot;vmci://*:5555&quot;);
assert (rc == 0);
//  VMCI port 5555 on the local loop-back interface on all platforms
cid = VMCISock_GetLocalCID();
sprintf(endpoint, &quot;vmci://%d:5555&quot;, cid);
rc = zmq_bind(socket, endpoint);
assert (rc == 0);</pre> <p><b>Connecting a socket</b>.</p>
 <pre>//  Connecting using a CID
sprintf(endpoint, &quot;vmci://%d:5555&quot;, cid);
rc = zmq_connect(socket, endpoint);
assert (rc == 0);</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_bind/">zmq_bind</a></b>(3) <b><a href="/docs/linux/man/3-zmq_connect/">zmq_connect</a></b>(3) <b><a href="/docs/linux/man/7-zmq_inproc/">zmq_inproc</a></b>(7) <b><a href="/docs/linux/man/7-zmq_tcp/">zmq_tcp</a></b>(7) <b><a href="/docs/linux/man/7-zmq_pgm/">zmq_pgm</a></b>(7) <b>zmq_vmci</b>(7) <b><a href="/docs/linux/man/3-zmq_getsockopt/">zmq_getsockopt</a></b>(3) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
