---
title: "tipc-socket(8)"
name: "tipc-socket"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tipc-socket/"
description: "tipc-socket – show TIPC socket (port) information"
---

<p>tipc-socket – show TIPC socket (port) information</p>
 <h2>SYNOPSIS</h2>
<pre><code>tipc socket list</code></pre><h2>OPTIONS</h2>
<p>Options (flags) that can be passed anywhere in the command chain.</p>
<dl> 
<dt><b>-h</b>,<b> --help</b></dt> 
<dd>Show help about last valid command. For example <b>tipc socket --help</b> will show socket help and <b>tipc --help</b> will show general help. The position of the option in the string is irrelevant.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>A TIPC socket is represented by an unsigned integer.</p>
 <h3>Bound state</h3>
<p>A bound socket has a logical TIPC port name associated with it.</p>
 <h3>Connected state</h3>
<p>A connected socket is directly connected to another socket creating a point to point connection between TIPC sockets. If the connection to X was made using a logical port name Y that name will show up as <b>connected to </b>X <b>via </b>Y</p>
 <h2>EXIT STATUS</h2>
<p>Exit status is 0 if command was successful or a positive integer upon failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tipc/">tipc</a></b>(8), <b><a href="/docs/linux/man/8-tipc-bearer/">tipc-bearer</a></b>(8), <b><a href="/docs/linux/man/8-tipc-link/">tipc-link</a></b>(8), <b><a href="/docs/linux/man/8-tipc-media/">tipc-media</a></b>(8), <b><a href="/docs/linux/man/8-tipc-nametable/">tipc-nametable</a></b>(8), <b><a href="/docs/linux/man/8-tipc-node/">tipc-node</a></b>(8),</p> <h2>REPORTING BUGS</h2>
<p>Report any bugs to the Network Developers mailing list <b>&lt;netdev@vger.kernel.org&gt;</b> where the development and maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p>
 <h2>AUTHOR</h2>
<p>Richard Alpe &lt;richard.alpe@ericsson.com&gt;</p>
