---
title: "interfaces-forward(5)"
name: "interfaces-forward"
section: "5"
letter: "i"
url: "/docs/linux/man/5-interfaces-forward/"
description: "interfaces-forward – forwarding vocabulary for the interfaces(5) file format"
---

<p><b>interfaces-forward</b> - forwarding vocabulary for the <a href="/docs/linux/man/5-interfaces/">interfaces</a>(5) file format</p> <h2>DESCRIPTION</h2>
<p>Linux allows for configuration of IP packet forwarding behavior on a protocol and interface basis. The following options allow for this configuration.</p> <h2>FORWARDING-RELATED OPTIONS</h2>
<p>The forward executor will only modify the sysctl configuration if these options are provided, otherwise other mechanisms such as /etc/sysctl.conf may be used.</p>
<p><b>forward-ipv4</b> <i>yes|no</i></p>
<p>Whether the interface should forward unicast IPv4 packets.</p>
<p><b>forward-ipv6</b> <i>yes|no</i></p>
<p>Whether the interface should forward unicast IPv6 packets.</p>
<p><b>forward-ipv4-mc</b> <i>yes|no</i></p>
<p>Whether the interface should forward multicast IPv4 packets.</p>
<p><b>forward-ipv6-mc</b> <i>yes|no</i></p>
<p>Whether the interface should forward multicast IPv6 packets.</p> <h2>EXAMPLES</h2>
<p>The typical home router scenario will want to forward both IPv4 and IPv6 packets:</p>
 <pre>iface WAN
	use dhcp
	forward-ipv4 yes
	forward-ipv6 yes
iface LAN
	address 192.168.0.1/24
	forward-ipv4 yes
	forward-ipv6 yes</pre> <h2>AUTHORS</h2>
<p>Ariadne Conill &lt;ariadne@dereferenced.org&gt;</p>
