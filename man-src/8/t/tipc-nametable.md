---
title: "tipc-nametable(8)"
name: "tipc-nametable"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tipc-nametable/"
description: "tipc-nametable – show TIPC nametable"
---

<p>tipc-nametable – show TIPC nametable</p>
 <h2>SYNOPSIS</h2>
<pre><code>tipc nametable show</code></pre><h2>OPTIONS</h2>
<p>Options (flags) that can be passed anywhere in the command chain.</p>
<dl> 
<dt><b>-h</b>,<b> --help</b></dt> 
<dd>Show help about last valid command. For example <b>tipc nametable --help</b> will show nametable help and <b>tipc --help</b> will show general help. The position of the option in the string is irrelevant.  </dd> 
<dt><b>-j</b>,<b> -json</b></dt> 
<dd>Output results in JavaScript Object Notation (JSON).  </dd> 
<dt><b>-p</b>,<b> -pretty</b></dt> 
<dd>The default JSON format is compact and more efficient to parse but hard for most users to read. This flag adds indentation for readability.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>The nametable shows TIPC publication information.</p>
 <h3>Nametable format</h3>
<dl> 
<dt><b>Type</b></dt> 
<dd>The 32-bit type field of the port name. The type field often indicates the class of service provided by a port.  </dd> 
<dt><b>Lower</b></dt> 
<dd>The lower bound of the 32-bit instance field of the port name. The instance field is often used as a sub-class indicator.  </dd> 
<dt><b>Upper</b></dt> 
<dd>The upper bound of the 32-bit instance field of the port name. The instance field is often used as a sub-class indicator. A difference in <b>lower </b>and <b>upper</b> means the socket is bound to the port name range [lower,upper]  </dd> 
<dt><b>Port Identity</b></dt> 
<dd>The unique socket (port) identifier within the TIPC cluster. The <b>port identity</b> consists of a node identity followed by a socket reference number.  </dd> 
<dt><b>Publication</b></dt> 
<dd>The <b>publication</b> ID is a random number used internally to represent a publication.  </dd> 
<dt><b>Scope</b></dt> 
<dd>The publication <b>scope</b> specifies the visibility of a bound port name. The <b>scope</b> can be specified to comprise three different domains: <b>node</b>, <b>cluster </b>and <b>zone.</b> Applications residing within the specified <b>scope</b> can see and access the port using the displayed port name.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>Exit status is 0 if command was successful or a positive integer upon failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tipc/">tipc</a></b>(8), <b><a href="/docs/linux/man/8-tipc-bearer/">tipc-bearer</a></b>(8), <b><a href="/docs/linux/man/8-tipc-link/">tipc-link</a></b>(8), <b><a href="/docs/linux/man/8-tipc-media/">tipc-media</a></b>(8), <b><a href="/docs/linux/man/8-tipc-node/">tipc-node</a></b>(8), <b><a href="/docs/linux/man/8-tipc-peer/">tipc-peer</a></b>(8), <b><a href="/docs/linux/man/8-tipc-socket/">tipc-socket</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>Report any bugs to the Network Developers mailing list <b>&lt;netdev@vger.kernel.org&gt;</b> where the development and maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p>
 <h2>AUTHOR</h2>
<p>Richard Alpe &lt;richard.alpe@ericsson.com&gt;</p>
