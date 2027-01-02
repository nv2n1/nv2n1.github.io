---
title: "dumbnet(8)"
name: "dumbnet"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dumbnet/"
description: "dumbnet – dumb networking library test program"
---

<p><code>dumbnet</code> – dumb networking library test program</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dumbnet <var>command</var> <var>args</var> [...]</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>dumbnet</code> is a simple test program for the dumbnet(3) library. It can be used to compose and transmit network datagrams as a Unix-style filter (e.g. reading from or writing to files and pipes) or modify the local system network configuration (including the ARP cache, firewall ruleset, network interfaces, and routing table).</p> <h3>Payload generation commands</h3>
<dl> 
<dt><code>addr</code> <var>address</var> [...]</dt> 
<dd>Convert the <var>address</var> (specified as a hostname, IP address, or MAC address) into its binary representation on standard output.</dd> 
<dt><code>hex</code> <var>string</var> [...]</dt> 
<dd>Convert the C-style escaped <var>string</var> (shellcode, for instance) into its binary representation on standard output.</dd> 
<dt><code>rand</code> <var>len</var></dt> 
<dd>Write <var>len</var> random bytes to standard output.</dd>
</dl> <h3>Packet encapsulation commands</h3>
<dl> 
<dt><code>eth</code> [<code>type</code> <var>type</var>] [<code>src</code> <var>mac</var>] [<code>dst</code> <var>mac</var>]</dt> 
<dd>Prepend the data read from standard input with an Ethernet header on standard output. The Ethernet <var>type</var> may be specified as ‘<code>arp</code>’, ‘<code>ip</code>’, or as a hex, octal, or decimal number.</dd> 
<dt><code>arp</code> [<code>op</code> <var>op</var>] [<code>sha</code> <var>mac</var>] [<code>spa</code> <var>host</var>] [<code>tha</code> <var>mac</var>] [<code>tpa</code> <var>host</var>]</dt> 
<dd>Prepend the data read from standard input with an ARP header on standard output. The ARP <var>op</var> may be specified as ‘<code>req</code>’, ‘<code>rep</code>’, ‘<code>revreq</code>’, ‘<code>revrep</code>’, or as a hex, octal, or decimal number.</dd> 
<dt><code>ip</code> [<code>tos</code> <var>num</var>] [<code>id</code> <var>num</var>] [<code>off</code> <var>offset</var>] [<code>ttl</code> <var>num</var>] [<code>proto</code> <var>protocol</var>] [<code>src</code> <var>host</var>] [<code>dst</code> <var>dst</var>]</dt> 
<dd>Prepend the data read from standard input with an IP header on standard output. The fragmentation <var>offset</var> may be specified as a decimal number (optionally concatenated with ‘<code>+</code>’ to indicate more fragments) or as a hex number. The <var>protocol</var> may be specified by name, or as a hex, octal, or decimal number.</dd> 
<dt><code>icmp</code> [<code>type</code> <var>num</var>] [<code>code</code> <var>num</var>]</dt> 
<dd>Prepend the data read from standard input with an ICMP header on standard output.</dd> 
<dt><code>tcp</code> [<code>sport</code> <var>port</var>] [<code>dport</code> <var>port</var>] [<code>flags</code> <var>flags</var>] [<code>seq</code> <var>num</var>] [<code>ack</code> <var>num</var>] [<code>win</code> <var>num</var>] [<code>urp</code> <var>num</var>]</dt> 
<dd>Prepend the data read from standard input with a TCP header on standard output. A <var>port</var> may be specified by name or hex, octal, or decimal number. The TCP <var>flags</var> may be specified as some combination of the characters in the set ‘<code>SAFRPU</code>’ or as a hex number.</dd> 
<dt><code>udp</code> [<code>sport</code> <var>port</var>] [<code>dport</code> <var>port</var>]</dt> 
<dd>Prepend the data read from standard input with a UDP header on standard output. A <var>port</var> may be specified by name or hex, octal, or decimal number.</dd>
</dl> <h3>Packet transmission commands</h3>
<dl> 
<dt><code>send</code> [<var>device</var>]</dt> 
<dd>Read a packet from standard input and send it over the network. If no <var>device</var> is specified, the packet is assumed to be an IP datagram and routed to its destination. Otherwise, the packet is assumed to be an Ethernet frame and is transmitted on the specified interface.</dd>
</dl> <h3>Kernel interface commands</h3>
<dl> 
<dt><code>arp show</code></dt> 
<dd>Display the kernel ARP cache.</dd> 
<dt><code>arp get</code> <var>host</var></dt> 
<dd>Display the kernel ARP entry for <var>host</var>.</dd> 
<dt><code>arp add</code> <var>host</var> <var>mac</var></dt> 
<dd>Add an ARP entry mapping the <var>mac</var> address for <var>host</var>.</dd> 
<dt><code>arp delete</code> <var>host</var></dt> 
<dd>Delete the ARP entry for <var>host</var>.</dd> 
<dt><code>fw show</code></dt> 
<dd>Display the kernel firewall ruleset.</dd> 
<dt><code>fw add</code>|<code>delete</code> <var>action</var> <var>direction</var> <var>device</var> <var>protocol</var> <var>src</var>[:<var>port[-max]</var>] <var>dst</var>[:<var>port[-max]</var>] [<var>type</var>[/code]]</dt> 
<dd>Add a rule to or delete a rule from the active firewall ruleset. The <var>action</var> must be either ‘<code>allow</code>’ or ‘<code>block</code>’. The direction must be either ‘<code>in</code>’ or ‘<code>out</code>’. The <var>device</var> may specify an interface name, or ‘<code>any</code>’. The <var>protocol</var> may be specified by name, or as a decimal number. For TCP and UDP protocols, a <var>port</var> (or range, if specified with a <var>max</var> value) may be specified in decimal and appended to the source and/or destination address. For ICMP, a <var>type</var> (and optional <var>code</var>) may be specified in decimal.</dd> 
<dt><code>intf show</code></dt> 
<dd>Display the configuration of all network interfaces.</dd> 
<dt><code>intf get</code> <var>device</var></dt> 
<dd>Display the configuration for the interface specified by <var>device</var>.</dd> 
<dt><code>intf set</code> <var>device</var> [<code>alias</code> <var>host</var>] [<code>dst</code> <var>host</var>] [<code>inet</code> <var>host</var>] [<code>link</code> <var>mac</var>] [<code>up</code>|<code>down</code>] [<code>arp</code>|<code>noarp</code>]</dt> 
<dd>Configure the interface specified by <var>device</var>.</dd> 
<dt><code>route show</code></dt> 
<dd>Display the kernel routing table.</dd> 
<dt><code>route get</code> <var>dst</var></dt> 
<dd>Display the route for the destination <var>dst</var>, specified as a hostname, IP address, or network prefix in CIDR notation.</dd> 
<dt><code>route add</code> <var>dst</var> <var>gw</var></dt> 
<dd>Add a route for the destination <var>dst</var> through the gateway <var>gw</var>.</dd> 
<dt><code>route delete</code> <var>dst</var></dt> 
<dd>Delete the route for the destination <var>dst</var>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Send a UDP datagram containing random shellcode:</p> <pre>dumbnet hex &quot;\xeb\x1f\x5e\x89\x76\x08\x31\xc0\x88\x46\x07\x89&quot; \
&quot;\x46\x0c\xb0\x0b\x89\xf3\x8d\x4e\x08\x8d\x56\x0c\xcd\x80&quot; \
&quot;\x31\xdb\x89\xd8\x40\xcd\x80\xe8\xdc\xff\xff\xff/bin/sh&quot; | \
dumbnet udp sport 555 dport 666 | \
dumbnet ip proto udp src 1.2.3.4 dst 5.6.7.8 | dumbnet send</pre> <p>Save an ARP request in a file and send it twice:</p> <pre>dumbnet arp op req sha 0:d:e:a:d:0 spa 10.0.0.3 tpa 10.0.0.4 | \
dumbnet eth type arp src 0:d:e:a:d:0 dst ff:ff:ff:ff:ff:ff &gt; arp.pkt
dumbnet send fxp0 &lt; arp.pkt
dumbnet send fxp0 &lt; arp.pkt</pre> <p>Send a fragmented ping packet:</p> <pre># Create ping packet with IP header, to set ICMP checksum
echo &quot;monkey monkey monkey monkey&quot; | dumbnet icmp type 8 code 0 | \
dumbnet ip proto icmp src 1.2.3.4 dst 5.6.7.8 &gt; ping.pkt

# Chop off IP header
dd if=ping.pkt of=ping.data bs=20 skip=1

# Fragment IP payload
split -b 24 ping.data p.

# Send fragments
dumbnet ip id 1 off 0+ proto icmp src 1.2.3.4 dst 5.6.7.8 &lt; p.aa | \
dumbnet send
dumbnet ip id 1 off 24 proto icmp src 1.2.3.4 dst 5.6.7.8 &lt; p.ab | \
dumbnet send</pre> <h2>COMPATIBILITY</h2>
<p>The library was originally named dnet but was renamed to dumbnet due to a conflict with the DECnet library. This decision affects not only the filename of the shared library, but also the header file names and the library's SONAME tag, which means that software built on a non-Debian-derived distribution will not run with this library and recompiling the software will only work if some adjustments to header include directives and compiler/linker flags are made.</p> <h2>SEE ALSO</h2>
<p>dumbnet(3)</p> <h2>AUTHORS</h2>
<p>Dug Song ⟨dugsong@monkey.org⟩ <br/> Oliver Falk ⟨oliver@linux-kernel.at⟩</p>
