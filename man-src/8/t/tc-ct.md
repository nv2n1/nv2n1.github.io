---
title: "tc-ct(8)"
name: "tc-ct"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-ct/"
description: "ct – tc connection tracking action"
---

<p>ct – tc connection tracking action</p> <h2>SYNOPSIS</h2>
<p>tc ... action ct commit [ force ] [ zone ZONE ] [ mark MASKED_MARK ] [ label MASKED_LABEL ] [ nat NAT_SPEC ]</p><p>tc ... action ct [ nat ] [ zone ZONE ]</p><p>tc ... action ct clear</p><h2>DESCRIPTION</h2>
<p>The ct action is a tc action for sending packets and interacting with the netfilter conntrack module.</p>
<p>It can (as shown in the synopsis, in order):</p>
<p>Send the packet to conntrack, and commit the connection, while configuring a 32bit mark, 128bit label, and src/dst nat.</p>
<p>Send the packet to conntrack, which will mark the packet with the connection's state and configured metadata (mark/label), and execute previous configured nat.</p>
<p>Clear the packet's of previous connection tracking state.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>zone</b><i> ZONE</i></dt> 
<dd>Specify a conntrack zone number on which to send the packet to conntrack.</dd> 
<dt><b>mark</b><i> MASKED_MARK</i></dt> 
<dd>Specify a masked 32bit mark to set for the connection (only valid with commit).</dd> 
<dt><b>label</b><i> MASKED_LABEL</i></dt> 
<dd>Specify a masked 128bit label to set for the connection (only valid with commit).</dd> 
<dt><b>nat</b><i> NAT_SPEC</i></dt> 
<dd><b>Where</b><i> NAT_SPEC </i><b>:= {src|dst} addr</b><i> addr1</i><b>[-</b><i>addr2</i><b>] [port </b><i>port1</i><b>[-</b><i>port2</i><b>]]</b> <p>Specify src/dst and range of nat to configure for the connection (only valid with commit).</p> </dd>
</dl> <dl> 
<dt>src/dst - configure src or dst nat</dt> 
 
<dt><b></b><i>addr1</i><b>/</b><i>addr2</i><b> - IPv4/IPv6 addresses</b></dt> 
 
<dt><b></b><i>port1</i><b>/</b><i>port2</i><b> - Port numbers</b></dt> 

</dl> <dl> 
<dt><b>nat</b></dt> 
<dd>Restore any previous configured nat.</dd> 
<dt><b>clear</b></dt> 
<dd>Remove any conntrack state and metadata (mark/label) from the packet (must only option specified).</dd> 
<dt><b>force</b></dt> 
<dd>Forces conntrack direction for a previously committed connections, so that current direction will become the original direction (only valid with commit).  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Example showing natted firewall in conntrack zone 2, and conntrack mark usage:</p>
<pre>#Add ingress qdisc on eth0 and eth1 interfaces
$ tc qdisc add dev eth0 ingress
$ tc qdisc add dev eth1 ingress
#Setup filters on eth0, allowing opening new connections in zone 2, and doing src nat + mark for each new connection
$ tc filter add dev eth0 ingress prio 1 chain 0 proto ip flower ip_proto tcp ct_state -trk \
action ct zone 2 pipe action goto chain 2
$ tc filter add dev eth0 ingress prio 1 chain 2 proto ip flower ct_state +trk+new \
action ct zone 2 commit mark 0xbb nat src addr 5.5.5.7 pipe action mirred egress redirect dev eth1
$ tc filter add dev eth0 ingress prio 1 chain 2 proto ip flower ct_zone 2 ct_mark 0xbb ct_state +trk+est \
action ct nat pipe action mirred egress redirect dev eth1
#Setup filters on eth1, allowing only established connections of zone 2 through, and reverse nat (dst nat in this case)
$ tc filter add dev eth1 ingress prio 1 chain 0 proto ip flower ip_proto tcp ct_state -trk \
action ct zone 2 pipe action goto chain 1
$ tc filter add dev eth1 ingress prio 1 chain 1 proto ip flower ct_zone 2 ct_mark 0xbb ct_state +trk+est \
action ct nat pipe action mirred egress redirect dev eth0</pre>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8), <b><a href="/docs/linux/man/8-tc-flower/">tc-flower</a></b>(8) <b><a href="/docs/linux/man/8-tc-mirred/">tc-mirred</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Paul Blakey &lt;paulb@mellanox.com&gt;</p>
<p>Marcelo Ricardo Leitner &lt;marcelo.leitner@gmail.com&gt;</p>
<p>Yossi Kuperman &lt;yossiku@mellanox.com&gt;</p>
