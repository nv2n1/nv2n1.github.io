---
title: "shorewall6-netmap(5)"
name: "shorewall6-netmap"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-netmap/"
description: "netmap – Shorewall NETMAP definition file"
---

<p>netmap – Shorewall NETMAP definition file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall[6]/netmap</code></pre><h2>DESCRIPTION</h2>
<p>This file is used to map addresses in one network to corresponding addresses in a second network.</p>

<p><br/>
<b>Warning</b>
</p><p>To use this file, your kernel and iptables must have NETMAP support included.</p>
 <p>The columns in the file are as follows (where the column name is followed by a different name in parentheses, the different name is used in the alternate specification syntax).</p>
<p><b>TYPE</b> - <b>{DNAT</b>|<b>SNAT}</b></p>
<p>If DNAT, traffic entering INTERFACE and addressed to NET1 has its destination address rewritten to the corresponding address in NET2.</p><p>If SNAT, traffic leaving INTERFACE with a source address in NET1 has it's source address rewritten to the corresponding address in NET2.</p> <p><b>NET1</b> - <i>network-address</i></p>
<p>Network in CIDR format (e.g., 192.168.1.0/24). Beginning with Shorewall 4.4.24, <b>exclusion</b>[1] is supported.</p>
<p><b>INTERFACE</b> - <i>interface</i></p>
<p>The name of a network interface. The interface must be defined in <b>shorewall-interfaces</b>[2](5). Shorewall allows loose matches to wildcard entries in <b>shorewall-interfaces</b>[2](5). For example, ppp0 in this file will match a <b>shorewall-interfaces</b>[2](8) entry that defines ppp+.</p>
<p><b>NET2</b> - <i>network-address</i></p>
<p>Network in CIDR format</p>
<p><b>NET3 (Optional)</b> - <i>network-address</i></p>
<p>Added in Shorewall 4.4.11. If specified, qualifies INTERFACE. It specifies a SOURCE network for DNAT rules and a DESTINATION network for SNAT rules.</p>
<p><b>PROTO</b> - <i>protocol-number-or-name</i></p>
<p>Optional -- added in Shorewall 4.4.23.2. Only packets specifying this protocol will have their IP header modified.</p>
<p><b>DPORT</b> - <i>port-number-or-name-list</i></p>
<p>Optional - added in Shorewall 4.4.23.2. Destination Ports. A comma-separated list of Port names (from <a href="/docs/linux/man/5-services/">services</a>(5)), <i>port number</i>s or <i>port range</i>s; if the protocol is <b>icmp</b>, this column is interpreted as the destination icmp-type(s). ICMP types may be specified as a numeric type, a numeric type and code separated by a slash (e.g., 3/4), or a typename. See <b>https://shorewall.org/configuration_file_basics.htm#ICMP</b>[3].</p><p>If the protocol is <b>ipp2p</b>, this column is interpreted as an ipp2p option without the leading &quot;--&quot; (example <b>bit</b> for bit-torrent). If no PORT is given, <b>ipp2p</b> is assumed.</p>
<p>An entry in this field requires that the PROTO column specify icmp (1), tcp (6), udp (17), sctp (132) or udplite (136). Use '-' if any of the following field is supplied.</p>
<p>This column was formerly labelled DEST PORT(S).</p> <p><b>SPORT</b> - <i>port-number-or-name-list</i></p>
<p>Optional -- added in Shorewall 4.4.23.2. Source port(s). If omitted, any source port is acceptable. Specified as a comma-separated list of port names, port numbers or port ranges.</p><p>An entry in this field requires that the PROTO column specify tcp (6), udp (17), sctp (132) or udplite (136). Use '-' if any of the following fields is supplied.</p>
<p>This column was formerly labelled SOURCE PORT(S).</p> <h2>FILES</h2>
<p>/etc/shorewall/netmap</p>
<p>/etc/shorewall6/netmap</p> <h2>SEE ALSO</h2>
<p><b>https://shorewall.org/netmap.html</b>[4]</p>
<p><b>https://shorewall.org/configuration_file_basics.htm#Pairs</b>[5]</p>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>exclusion</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-exclusion.html</p>
<dl> 
<dt> 2.</dt> 
<dd>shorewall-interfaces</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-interfaces.html</p>
<dl> 
<dt> 3.</dt> 
<dd>https://shorewall.org/configuration_file_basics.htm#ICMP</dd>
</dl>
<p>https://shorewall.org/configuration_file_basics.htm#ICMP</p>
<dl> 
<dt> 4.</dt> 
<dd>https://shorewall.org/netmap.html</dd>
</dl>
<p>https://shorewall.org/netmap.html</p>
<dl> 
<dt> 5.</dt> 
<dd>https://shorewall.org/configuration_file_basics.htm#Pairs</dd>
</dl>
<p>https://shorewall.org/configuration_file_basics.htm#Pairs</p>
