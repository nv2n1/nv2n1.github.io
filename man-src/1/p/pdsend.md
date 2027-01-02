---
title: "pdsend(1)"
name: "pdsend"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdsend/"
description: "pdsend – send messages to pd on this or a remote machine"
---

<p>pdsend – send messages to pd on this or a remote machine</p> <h2>SYNOPSIS</h2>
<pre><code>pdsend port-number [hostname] [udp|tcp]</code></pre><h2>DESCRIPTION</h2>
<p>Pdsend sends messages to pd(1), via a socket connection, from pdsend's standard input. This input can be any stream of Pd messages separated by semicolons. This is probably the easiest way to control pd from another application. The protocol used is easy to implement and is called FUDI.</p>
<p>The <i>port number</i> should agree with the port number of a &quot;netreceive&quot; object within pd. The <i>hostname</i> is &quot;localhost&quot; by default and can be a domain name or an IP address. The protocol is &quot;tcp&quot; by default; this does a handshake to guarantee that all messages arrive complete and in their correct order; if you are sending messages locally or point-to-point you can often get away with the faster udp protocol instead.</p>
<p>You can also use this to talk to a Max &quot;pdnetreceive&quot; object or even just a &quot;pdreceive&quot; in another shell. If you're writing another program you're welcome to just grab the sources for pdsend/pdreceive and adapt them to your own ends; they're part of the Pd distribution.</p> <h2>SEE ALSO</h2>
<p>pd(1), pdreceive(1)</p>
