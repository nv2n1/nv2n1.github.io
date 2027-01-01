---
title: "dhcp6relay(8)"
name: "dhcp6relay"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dhcp6relay/"
description: "dhcp6relay – DHCPv6 relay agent"
---

<p><code>dhcp6relay</code> – DHCPv6 relay agent</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dhcp6relay</code></td> <td>[<code>-Ddf</code>] [<code>-b</code> <var>boundaddr</var>] [<code>-H</code> <var>hoplim</var>] [<code>-r</code> <var>relay-IF</var>] [<code>-s</code> <var>serveraddr</var>] [<code>-S</code> <var>script-file</var>] [<code>-p</code> <var>pid-file</var>] <var>interface ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>dhcp6relay</code> acts as an intermediary to deliver DHCPv6 messages between clients and servers, and is on the same link as a client. <code>dhcp6relay</code> needs command line arguments <var>interface ...</var>, which specifies the list of links accommodating clients.</p>
<p>Options supported by <code>dhcp6relay</code> are:</p>
<dl> 
<dt><code>-d</code></dt> 
<dd>Print debugging messages.</dd> 
<dt><code>-D</code></dt> 
<dd>Even more debugging information is printed.</dd> 
<dt><code>-f</code></dt> 
<dd>Foreground mode (useful when debugging). Although <code>dhcp6relay</code> usually prints warning, debugging, or error messages to syslog(8), it prints the messages to standard error if this option is specified.</dd> 
<dt><code>-b</code> <var>boundaddr</var></dt> 
<dd>Specifies the source address to relay packets to servers (or other agents).</dd> 
<dt><code>-H</code> <var>hoplim</var></dt> 
<dd>Specifies the hop limit of DHCPv6 Solicit messages forwarded to servers.</dd> 
<dt><code>-r</code> <var>relay-IF</var></dt> 
<dd>Specifies the interface on which messages to servers are sent. When omitted, the same interface as <var>interface</var> will be used. When multiple <var>interface</var> are specified, this option cannot be omitted.</dd> 
<dt><code>-s</code> <var>serveraddr</var></dt> 
<dd>Specifies the DHCPv6 server address to relay packets to. If not specified, packets are relayed to ff05::1:3 (All DHCPv6 servers).</dd> 
<dt><code>-S</code> <var>script-file</var></dt> 
<dd>Specifies the script file to be executed when <code>dhcp6relay</code> receives a RELAY-REPLY message from a DHCPv6 server. Further detail of the script file syntax is available in <a href="/docs/linux/man/8-dhcp6c/">dhcp6c</a>(8)</dd> 
<dt><code>-p</code> <var>pid-file</var></dt> 
<dd>Use <var>pid-file</var> to dump the process ID of <code>dhcp6relay</code>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/var/run/dhcp6relay.pid</dt> 
<dd>is the default file that contains pid of the currently running <code>dhcp6relay</code>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-dhcp6c/">dhcp6c</a>(8), <a href="/docs/linux/man/8-dhcp6s/">dhcp6s</a>(8)</p>
<p><cite>Ralph Droms, Editor, Dynamic Host Configuration Protocol for IPv6 (DHCPv6), RFC 3315, 2003.</cite></p> <h2>HISTORY</h2>
<p>The <code>dhcp6relay</code> command first appeared in WIDE/KAME IPv6 protocol stack kit.</p>
<ol>
</ol>
