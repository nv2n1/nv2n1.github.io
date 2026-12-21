---
title: "tipc-node(8)"
name: "tipc-node"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tipc-node/"
description: "tipc-node – modify and show local node parameters or list peer nodes"
---

<p>tipc-node – modify and show local node parameters or list peer nodes</p>
 <h2>SYNOPSIS</h2>
<p>tipc node set { address ADDRESS | netid NETID }</p><p>tipc node get { address | netid }</p><p>tipc node list</p><h2>OPTIONS</h2>
<p>Options (flags) that can be passed anywhere in the command chain.</p>
<dl> 
<dt><b>-h</b>,<b> --help</b></dt> 
<dd>Show help about last valid command. For example <b>tipc node --help</b> will show node help and <b>tipc --help</b> will show general help. The position of the option in the string is irrelevant.</dd>
</dl> <h2>DESCRIPTION</h2> <h3>Node parameters</h3>
<dl> 
<dt><b>address</b></dt> 
<dd>The TIPC logical address. In the form x.y.z where x, y and z are unsigned integers.  </dd> 
<dt><b>netid</b></dt> 
<dd>Network identity. Can be used to create individual TIPC clusters on the same media.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>Exit status is 0 if command was successful or a positive integer upon failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tipc/">tipc</a></b>(8), <b><a href="/docs/linux/man/8-tipc-bearer/">tipc-bearer</a></b>(8), <b><a href="/docs/linux/man/8-tipc-link/">tipc-link</a></b>(8), <b><a href="/docs/linux/man/8-tipc-media/">tipc-media</a></b>(8), <b><a href="/docs/linux/man/8-tipc-nametable/">tipc-nametable</a></b>(8), <b><a href="/docs/linux/man/8-tipc-peer/">tipc-peer</a></b>(8), <b><a href="/docs/linux/man/8-tipc-socket/">tipc-socket</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>Report any bugs to the Network Developers mailing list <b>&lt;netdev@vger.kernel.org&gt;</b> where the development and maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p>
 <h2>AUTHOR</h2>
<p>Richard Alpe &lt;richard.alpe@ericsson.com&gt;</p>
