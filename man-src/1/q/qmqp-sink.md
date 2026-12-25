---

title: "qmqp-sink(1)"
name: "qmqp-sink"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qmqp-sink/"
description: "qmqp-sink – parallelized QMQP test server"
---

<p>qmqp-sink – parallelized QMQP test server</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>qmqp-sink [-46cv] [-x time] [inet:][host]:port backlog</p><p>qmqp-sink [-46cv] [-x time] unix:pathname backlog</p><h2>DESCRIPTION</h2><p><b>qmqp-sink</b> listens on the named host (or address) and port. It receives messages from the network and throws them away. The purpose is to measure QMQP client performance, not protocol compliance. Connections can be accepted on IPv4 or IPv6 endpoints, or on UNIX-domain sockets. IPv4 and IPv6 are the default. This program is the complement of the <b><a href="/docs/linux/man/1-qmqp-source/">qmqp-source</a></b>(1) program.</p>
<p>Note: this is an unsupported test program. No attempt is made to maintain compatibility between successive versions.</p>
<p>Arguments:</p>
<dl> 
<dt><b>-4</b></dt> 
<dd>Support IPv4 only. This option has no effect when Postfix is built without IPv6 support.</dd> 
<dt><b>-6</b></dt> 
<dd>Support IPv6 only. This option is not available when Postfix is built without IPv6 support.</dd> 
<dt><b>-c</b></dt> 
<dd>Display a running counter that is updated whenever a delivery is completed.</dd> 
<dt><b>-v</b></dt> 
<dd>Increase verbosity. Specify <b>-v -v</b> to see some of the QMQP conversation.</dd> 
<dt><b>-x </b><i>time</i></dt> 
<dd>Terminate after <i>time</i> seconds. This is to facilitate memory leak testing.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>qmqp-source(1), QMQP message generator</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
