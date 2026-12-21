---
title: "tipc(8)"
name: "tipc"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tipc/"
description: "tipc – a TIPC configuration and management tool"
---

<p>tipc – a TIPC configuration and management tool</p> <h2>SYNOPSIS</h2>
<p>tipc [ OPTIONS ] COMMAND ARGUMENTS</p><p>COMMAND := { bearer | link | media | nametable | node | socket }</p><p>OPTIONS := { -h[help] }</p><h2>DESCRIPTION</h2>
<p>The Transparent Inter-Process Communication (TIPC) protocol offers total address transparency between processes which allows applications in a clustered computer environment to communicate quickly and reliably with each other, regardless of their location within the cluster.</p>
<p>TIPC originated at the telecommunications manufacturer Ericsson. The first open source version of TIPC was created in 2000 when Ericsson released its first Linux version of TIPC. TIPC was introduced in the mainline Linux kernel in 2006 and is now widely used both within and outside of Ericsson.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>,<b> --help</b></dt> 
<dd>Show help about last given command. For example <b>tipc bearer --help</b> will show bearer help and <b>tipc --help</b> will show general help. The position of the option in the string is irrelevant.  </dd> 
<dt><b>-j</b>,<b> -json</b></dt> 
<dd>Output results in JavaScript Object Notation (JSON).  </dd> 
<dt><b>-p</b>,<b> -pretty</b></dt> 
<dd>The default JSON format is compact and more efficient to parse but hard for most users to read. This flag adds indentation for readability.  </dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>BEARER</b></dt> 
<dd>- Show or modify TIPC bearers  </dd> 
<dt><b>LINK</b></dt> 
<dd>- Show or modify TIPC links  </dd> 
<dt><b>MEDIA</b></dt> 
<dd>- Show or modify TIPC media  </dd> 
<dt><b>NAMETABLE</b></dt> 
<dd>- Show TIPC nametable  </dd> 
<dt><b>NODE</b></dt> 
<dd>- Show or modify TIPC node parameters  </dd> 
<dt><b>SOCKET</b></dt> 
<dd>- Show TIPC sockets  </dd>
</dl> <h2>ARGUMENTS</h2>
<p>Command arguments are described in a command specific man page and typically consist of nested commands along with key value pairs. If no arguments are given a command typically shows its help text. The explicit help option <b>-h</b> or <b>--help</b> can occur anywhere among the arguments and will show help for the last valid command given.</p>
 <h2>EXIT STATUS</h2>
<p>Exit status is 0 if command was successful or a positive integer upon failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tipc-bearer/">tipc-bearer</a></b>(8), <b><a href="/docs/linux/man/8-tipc-link/">tipc-link</a></b>(8), <b><a href="/docs/linux/man/8-tipc-media/">tipc-media</a></b>(8), <b><a href="/docs/linux/man/8-tipc-nametable/">tipc-nametable</a></b>(8), <b><a href="/docs/linux/man/8-tipc-node/">tipc-node</a></b>(8), <b><a href="/docs/linux/man/8-tipc-peer/">tipc-peer</a></b>(8), <b><a href="/docs/linux/man/8-tipc-socket/">tipc-socket</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>Report any bugs to the Network Developers mailing list <b>&lt;netdev@vger.kernel.org&gt;</b> where the development and maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p>
 <h2>AUTHOR</h2>
<p>Richard Alpe &lt;richard.alpe@ericsson.com&gt;</p>
