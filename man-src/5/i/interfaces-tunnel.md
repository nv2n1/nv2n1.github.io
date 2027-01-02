---
title: "interfaces-tunnel(5)"
name: "interfaces-tunnel"
section: "5"
letter: "i"
url: "/docs/linux/man/5-interfaces-tunnel/"
description: "interfaces-tunnel – Tunnel extensions for the interfaces(5) file format"
---

<p><b>interfaces-tunnel</b> - Tunnel extensions for the <a href="/docs/linux/man/5-interfaces/">interfaces</a>(5) file format</p> <h2>DESCRIPTION</h2>
<p>The following options set up tunneling interfaces with ifupdown-ng.</p> <h2>TUNNEL-RELATED OPTIONS</h2>
<p>A tunnel interface must have a mode, remote IP and a local IP or device set, all other options are optional.</p>
<p><b>tunnel-mode</b> <i>mode</i></p>
<p>Denotes the mode for this tunnel. Basically all tunnel modes supported by Linux / iproute2 are supported as well. This includes but is not limited to <i>gre</i>/<i>gretap</i>, <i>ip6gre</i>/<i>ip6gretap</i>, <i>ipip</i>/<i>ip6ip</i>/<i>sit</i>.</p>
<p><b>tunnel-local</b> <i>IP</i></p>
<p>Denotes the IP address used as the local tunnel endpoint. According to the <i>tunnel-mode</i> an IPv4 or IPv6 address has to be given. For compatiblity to ifupdown1 <i>local</i> is an alias for this option.</p>
<p><b>tunnel-local-dev</b> <i>interface</i></p>
<p>When the local IP address the tunnel should be established from isn't static and therefore might change (e.g. configured by DHCP or PPP) it might be desireable to just use the address configured on <i>interface</i>. When <i>tunnel-local-dev</i> is given instead of <i>tunnel-local</i> ifupdown-ng will try to determine the IP address set on the given <i>interface</i> with respect to the address family required to set up a tunnel of the given <i>mode</i> and use this to set up the tunnel.</p>
<p><b>tunnel-remote</b> <i>IP</i></p>
<p>Denotes the IP address used as the remote tunnel endpoint. According to the <i>tunnel-mode</i> an IPv4 or IPv6 address has to be given. For compatiblity to ifupdown1 <i>endpoint</i> is an alias for this option.</p>
<p><b>tunnel-physdev</b> <i>interface</i></p>
<p>Denotes the <i>interface</i> the encapsulated packets should be sent out by. This comes in handy when using VRFs to denote that the local tunnel endpoint should be terminated in VRF <i>interface</i> or the VRF associated with <i>interface</i>.</p><p>Note: Depending on the <i>mode</i> of the tunnel either the VRF interface or the real underlay interface may have to given as <i>interface</i>.</p> <p><b>tunnel-ttl</b> <i>ttl</i></p>
<p>Denotes the TTL value to use in outgoing packets. <i>ttl</i> is a number in the range 1 - 255 whereas 0 is a special value meaning that packets inherit the TTL value. The default for IPv4 tunnels is to inherit the TTL, for IPv6 tunnels it's 64. For compatiblity to ifupdown1 <i>ttl</i> is an alias for this option.</p> <h2>IPIP/SIT-RELATED OPTIONS</h2>
<p><b>tunnel-encap</b> <i>encap</i></p>
<p>Denotes the type of secondary UDP encapsulation to use for this tunnel if any. Supported <i>encap</i> values are <i>fou</i>, <i>gue</i>, and <i>none</i>. <i>fou</i> indicates Foo-Over-UDP, <i>gue</i> indicates Generic UDP Encapsulation.</p> <h2>GRE-RELATED OPTIONS</h2>
<p><b>tunnel-encap</b> <i>encap</i></p>
<p>Denotes the type of secondary UDP encapsulation to use for this tunnel if any. Supported <i>encap</i> values are <i>fou</i>, <i>gue</i>, and <i>none</i>. <i>fou</i> indicates Foo-Over-UDP, <i>gue</i> indicates Generic UDP Encapsulation.</p>
<p><b>tunnel-key</b> <i>key</i></p>
<p>Denotes the_key to used for keyed GRE to allow multiple tunnels between the same two endpoints. <i>key</i> is either a number or an IPv4 address- like dotted quad. The key parameter specifies the same key to use in both directions. The <i>tunnel-ikey</i> and <i>tunnel-okey</i> parameters specify different keys for input and output. For compatiblity to ifupdown1 <i>key</i> is an alias for this option.</p>
<p><b>tunnel-hoplimit</b> <i>ttl</i></p>
<p>Denotes the Hop Limit value to use in outgoing packets for <i>ip6gre</i>/<i>ip6gretap</i> tunnels.</p>
<p><b>tunnel-ignore-df</b> <i>bool</i></p>
<p>Denotes wether to enable/disable IPv4 DF suppression on this tunnel. Normally datagrams that exceed the MTU will be fragmented; the presence of the DF flag inhibits this, resulting instead in an ICMP Unreachable (Fragmentation Required) message. Enabling this attribute causes the DF flag to be ignored.</p>
<p><b>tunnel-ikey</b> <i>key</i></p>
<p>Denotes the key to used for keyed GRE for packets received. See <i>tunnel-key</i> for details.</p>
<p><b>tunnel-okey</b> <i>key</i></p>
<p>Denotes the key to used for keyed GRE for packets sent out. See <i>tunnel-key</i> for details.</p>
<p><b>tunnel-pmtudisc</b> <i>bool</i></p>
<p>Denotes wether to enable/disable Path MTU Discovery on this tunnel. It is enabled by default. Note that a fixed ttl is incompatible with this option: tunneling with a fixed ttl always makes pmtu discovery.</p>
<p><b>tunnel-tos</b> <i>tos</i></p>
<p>Denotes the TOS value to use in outgoing packets.</p> <h2>EXAMPLES</h2>
<p>A simple GRE tunnel</p>
 <pre>auto gre0
iface gre0
	tunnel-mode gre
	tunnel-remote 198.51.100.1
	tunnel-local 203.0.113.2
	#
	address 192.0.2.42/24
	address 2001:db8::42/64</pre> <p>A GRE tunnel where the local IP is learned from <i>eth0</i></p>
 <pre>auto gre1
iface gre1
	tunnel-mode gre
	tunnel-remote 198.51.100.1
	tunnel-local-dev eth0
	#
	address 192.0.2.42/24
	address 2001:db8::42/64</pre> <p>A GRE tunnel which transfers encapasulated packets via <i>eth0</i> which is part of a VRF.</p>
 <pre>auto eth0
iface eth0
	address 203.0.113.2/24
	gateway 203.0.113.1
	vrf vrf_external
auto tun-vrf
iface tun-vrf
	tunnel-mode gre
	tunnel-remote 198.51.100.1
	tunnel-local 203.0.113.2
	tunnel-physdev eth0
	#
	address 192.0.2.42/24
	address 2001:db8::42/64
auto vrf_external
iface vrf_external
	vrf-table 1023</pre> <h2>AUTHORS</h2>
<p>Maximilian Wilhelm &lt;max@sdn.clinic&gt;</p>
