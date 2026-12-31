---
title: "shorewall-arprules(5)"
name: "shorewall-arprules"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall-arprules/"
description: "arprules – Shorewall ARP rules file"
---

<p>arprules – Shorewall ARP rules file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall/arprules</code></pre><h2>DESCRIPTION</h2>
<p>IPv4 only.</p>
<p>This file was added in Shorewall 4.5.12 and is used to describe low-level rules managed by arptables (8). These rules only affect Address Resolution Protocol (ARP), Reverse Address Resolution Protocol (RARP) and Dynamic Reverse Address Resolution Protocol (DRARP) frames.</p>
<p>The columns in the file are as shown below. MAC addresses are specified normally (6 hexadecimal numbers separated by colons).</p>
<p><b>ACTION</b></p>
<p>Describes the action to take when a frame matches the criteria in the other columns. Possible values are:</p><p><b>ACCEPT</b></p>
<p>This is the default action if no rules matches a frame; it lets the frame go through.</p>
<p><b>DROP</b></p>
<p>Causes the frame to be dropped.</p>
<p><b>SNAT:</b><i>ip-address</i></p>
<p>Modifies the source IP address to the specified <i>ip-address</i>.</p>
<p><b>DNAT:</b><i>ip-address</i></p>
<p>Modifies the destination IP address to the specified <i>ip-address</i>.</p>
<p><b>SMAT:</b><i>mac-address</i></p>
<p>Modifies the source MAC address to the specified <i>mac-address</i>.</p>
<p><b>DMAT:</b><i>mac-address</i></p>
<p>Modifies the destination MAC address to the specified <i>mac-address</i>.</p>
<p><b>SNATC:</b><i>ip-address</i></p>
<p>Like SNAT except that the frame is then passed to the next rule.</p>
<p><b>DNATC:</b><i>ip-address</i></p>
<p>Like DNAT except that the frame is then passed to the next rule.</p>
<p><b>SMATC:</b><i>mac-address</i></p>
<p>Like SMAT except that the frame is then passed to the next rule.</p>
<p><b>DMATC:</b><i>mac-address</i></p>
<p>Like DMAT except that the frame is then passed to the next rule.</p> <p><b>SOURCE</b> - <b>[</b><b></b><i>interface</i><b>[:[!]</b><b></b><i>ipaddress</i><b>[/ip</b><b></b><i>mask</i><b>][:[!]</b><b></b><i>macaddress</i><b>[/</b><b></b><i>macmask</i><b>]]]]</b></p>
<p>Where</p><p><i>interface</i></p>
<p>Is an interface defined in <a href="/docs/linux/man/5-shorewall-interfaces/">shorewall-interfaces</a>(5).</p>
<p><i>ipaddress</i></p>
<p>is an IPv4 address. DNS names are not allowed.</p>
<p><i>ipmask</i></p>
<p>specifies a mask to be applied to <i>ipaddress</i>.</p>
<p><i>macaddress</i></p>
<p>The source MAC address.</p>
<p><i>macmask</i></p>
<p>Mask for MAC address; must be specified as 6 hexadecimal numbers separated by colons.</p>
<p>When '!' is specified, the test is inverted.</p>
<p>If not specified, matches only frames originating on the firewall itself.</p>

<p><br/>
<b>Caution</b>
<br/>
Either SOURCE or DEST must be specified.</p> <p><b>DEST</b> - <b>[</b><b></b><i>interface</i><b>[:[!]</b><b></b><i>ipaddress</i><b>[/ip</b><b></b><i>mask</i><b>][:[!]</b><b></b><i>macaddress</i><b>[/</b><b></b><i>macmask</i><b>]]]]</b></p>
<p>Where</p><p><i>interface</i></p>
<p>Is an interface defined in <a href="/docs/linux/man/5-shorewall-interfaces/">shorewall-interfaces</a>(5).</p>
<p><i>ipaddress</i></p>
<p>is an IPv4 address. DNS Names are not allowed.</p>
<p><i>ipmask</i></p>
<p>specifies a mask to be applied to frame addresses.</p>
<p><i>macaddress</i></p>
<p>The destination MAC address.</p>
<p><i>macmask</i></p>
<p>Mask for MAC address; must be specified as 6 hexadecimal numbers separated by colons.</p>
<p>When '!' is specified, the test is inverted and the rule matches frames which do not match the specified address/mask.</p>
<p>If not specified, matches only frames originating on the firewall itself.</p>
<p>If both SOURCE and DEST are specified, then both interfaces must be bridge ports on the same bridge.</p>

<p><br/>
<b>Caution</b>
<br/>
Either SOURCE or DEST must be specified.</p> <p>OPCODE - [[!]<i>opcode</i>]</p>
<p>Optional. Describes the type of frame. Possible <i>opcode</i> values are:</p><p>1</p>
<p>ARP Request</p>
<p>2</p>
<p>ARP Reply</p>
<p>3</p>
<p>RARP Request</p>
<p>4</p>
<p>RARP Reply</p>
<p>5</p>
<p>Dynamic RARP Request</p>
<p>6</p>
<p>Dynamic RARP Reply</p>
<p>7</p>
<p>Dynamic RARP Error</p>
<p>8</p>
<p>InARP Request</p>
<p>9</p>
<p>ARP NAK</p>
<p>When '!' is specified, the test is inverted and the rule matches frames which do not match the specified <i>opcode</i>.</p> <h2>EXAMPLE</h2>
<p>The eth1 interface has both a public IP address and a private address (10.1.10.11/24). When sending ARP requests to 10.1.10.0/24, use the private address as the IP source:</p>
 <pre>#ACTION                SOURCE                  DEST                ARP OPCODE
SNAT:10.1.10.11        -                       eth1:10.1.10.0/24   1</pre> <h2>FILES</h2>
<p>/etc/shorewall/arprules</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p>
