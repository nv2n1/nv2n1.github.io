---
title: "pdreceive(1)"
name: "pdreceive"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdreceive/"
description: "pdreceive – receive messages from pd on this or a remote machine"
---

<p>pdreceive – receive messages from pd on this or a remote machine</p> <h2>SYNOPSIS</h2>
<pre><code>pdreceive port-number [udp|tcp]</code></pre><h2>DESCRIPTION</h2>
<p>Pdreceive opens a socket (with the specified port number) and waits for messages to arrive from one or more instances of pd(1). Each message received is printed to the standard output with a trailing semicolon. The protocol used is easy to implement and is called FUDI.</p>
<p>The <i>port number</i> should agree with the port number of a &quot;netsend&quot; object within pd. The protocol is &quot;tcp&quot; by default; this does a handshake to guarantee that all messages arrive complete and in their correct order; if you are sending messages locally or point-to-point you can often get away with the faster udp protocol instead.</p>
<p>You can also use this to get messages from a Max &quot;pdnetsend&quot; object or even just a &quot;pdsend&quot; in another shell. If you're writing another program you're welcome to just grab the sources for pdsend/pdreceive and adapt them to your own ends; they're part of the Pd distribution.</p> <h2>SEE ALSO</h2>
<p>pd(1), pdsend(1)</p>
