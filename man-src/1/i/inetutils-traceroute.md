---

title: "inetutils-traceroute(1)"
name: "inetutils-traceroute"
section: "1"
letter: "i"
url: "/docs/linux/man/1-inetutils-traceroute/"
description: "traceroute – trace the route to a host"
---

<p><code>traceroute</code> – trace the route to a host</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>traceroute</code></td> <td>[<var>option ...</var>] <var>host</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Print the route packets trace to network <var>host</var>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-f</code>, <code>--first-hop</code>=<var>start</var></dt> 
<dd>Set the initial hop distance, that is the time-to-live.</dd> 
<dt><code>-g</code>, <code>--gateways</code>=<var>gates</var></dt> 
<dd>List of gateways for loose source routing.</dd> 
<dt><code>-I</code>, <code>--icmp</code></dt> 
<dd>Use ICMP ECHO as probe.</dd> 
<dt><code>-m</code>, <code>--max-hop</code>=<var>num</var></dt> 
<dd>Set the maximal hop count (default is 64).</dd> 
<dt><code>-M</code>, <code>--type</code>=<var>method</var></dt> 
<dd>Use the <var>method</var> (<code>icmp</code> or the default <code>udp</code>) for traceroute operations.</dd> 
<dt><code>-p</code>, <code>--port</code>=<var>port</var></dt> 
<dd>Use the destination <var>port</var> port (default is 33434).</dd> 
<dt><code>-q</code>, <code>--tries</code>=<var>num</var></dt> 
<dd>Send <var>num</var> probe packets per hop (default is 3).</dd> 
<dt><code>--resolve-hostnames</code></dt> 
<dd>Resolve hostnames.</dd> 
<dt><code>-t</code>, <code>--tos</code>=<var>class</var></dt> 
<dd>Set the type of service (TOS) to <var>class</var>.</dd> 
<dt><code>-w</code>, <code>--wait</code>=<var>timeout</var></dt> 
<dd>Wait <var>timeout</var> seconds for responses (default is 3).</dd> 
<dt><code>-</code>?, <code>--help</code></dt> 
<dd>Give this help list.</dd> 
<dt><code>--usage</code></dt> 
<dd>Give a short usage message.</dd> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Print program version.</dd>
</dl>
