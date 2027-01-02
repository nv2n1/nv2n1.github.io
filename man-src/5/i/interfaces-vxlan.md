---
title: "interfaces-vxlan(5)"
name: "interfaces-vxlan"
section: "5"
letter: "i"
url: "/docs/linux/man/5-interfaces-vxlan/"
description: "interfaces-vxlan – VXLAN extensions for the interfaces(5) file format"
---

<p><b>interfaces-vxlan</b> - VXLAN extensions for the <a href="/docs/linux/man/5-interfaces/">interfaces</a>(5) file format</p> <h2>DESCRIPTION</h2>
<p>Virtual eXtensible LAN (VXLAN) is an overlay network to carry Layer 2 over an IP network while accommodating a very large number of tenants. It is defined in RFC 7348.</p>
<p>Be aware that VXLAN encapsulation adds 50 bytes of overhead to the IP packet header (inner Ethernet header + VXLAN + UDP + IP). This should be taken into consideration when setting up overlay networks, particularly on underlay networks with a conventional 1500 byte MTU.</p>
<p>The following options set up VXLAN Tunnel EndPoints (VTEP) interfaces with ifupdown-ng.</p>
<p>See https://www.kernel.org/doc/Documentation/networking/vxlan.rst and https://vincent.bernat.ch/en/blog/2017-vxlan-linux for more information.</p> <h2>VXLAN-RELATED OPTIONS</h2>
<p>A VXLAN Virtual Tunnel Endpoint (VTEP) interface must an ID set. All other options are optional.</p>
<p><b>vxlan-id</b> <i>VNI ID</i></p>
<p>Denotes the VXLAN Network Identifier (VNI) ID for this interface. This parameter is required for VTEP interfaces.</p>
<p><b>vxlan-physdev</b> <i>interface</i></p>
<p>Specifies the physical (&quot;underlay&quot;) device to use for tunnel endpoint communication. This is required for setups using multicast.</p>
<p><b>vxlan-local-ip</b> <i>address</i></p>
<p>Specifies the source IP address to use in outgoing packets. For compatiblity with ifupdown2 <i>vxlan-local-tunnelip</i> is an alias for this parameter.</p>
<p><b>vxlan-peer-ips</b> <i>list of IP addresses</i></p>
<p>Specifies the unicast destination IP address(es) to use in outgoing packets when the destination link layer address is not known in the VXLAN device forwarding database. This option can be used to form Point-to-Point as well as Point-to-Multipoint VXLAN tunnels/ overlays depending on how many peer IPs are given. If more than one IP address is given a Point-to-Multipoint overlay is being set up and ingress / head-end replication will be used by the Linux Kernel. This option cannot be used together with <i>vxlan-peer-group</i> option. For compatiblity with ifupdown2 <i>vxlan-remoteip</i> is an alias for this option and for compatibility with previos versions of ifupdown-ng <i>vxlan-remote-ip</i> is an alias for this option, too.</p>
<p><b>vxlan-peer-group</b> <i>multicast group</i></p>
<p>Specifies the multicast group address to join, requires <i>vxlan-phsydev</i> to be set as well. This parameter cannot be specified in combination with the <i>vxlan-peer-ips</i> parameter. For compatibility with ifupdown2 <i>vxlan-svcnodeip</i> is an alias for this option and for compatibility with previos version of ifupdown-ng <i>vxlan-remote-group</i> is an alias, too.</p>
<p><b>vxlan-learning</b> <i>on/off</i></p>
<p>Specifies if unknown source link layer addresses and IP addresses are entered into the VXLAN device forwarding database.</p>
<p><b>vxlan-ageing</b> <i>seconds</i></p>
<p>Specifies the lifetime in seconds of FDB entries learnt by the kernel.</p>
<p><b>vxlan-dstport</b> <i>port</i></p>
<p>Specifies the UDP destination port of the remote VXLAN tunnel endpoint. The default is 4789.</p> <h2>EXAMPLES</h2>
<p>A VTEP with multiple peers addressed via a multicast group:</p>
 <pre>auto vx_v1001_padcty
iface vx_v1001_padcty
	vxlan-id           655617
	vxlan-physdev	   vlan1001
	vxlan-remote-group 225.10.1.1
	#
	hwaddress f2:00:c1:01:10:01
	mtu 1560</pre> <p>The same works just fine with IPv6 in the underlay:</p>
 <pre>auto vx_v1400_padcty
iface vx_v1400_padcty
        vxlan-id           917505
        vxlan-physdev      vlan1400
        vxlan-peer-group   ff42:1400::1
        #
        hwaddress f2:00:0d:01:14:00
        mtu 1560</pre> <p>Note that the underlay must have an MTU of at least 1610 to carry the encapsulated packets of the two VTEPs above.</p>
<p>A VTEP with one peer (unicast point-to-point configuration):</p>
 <pre>auto vx_ptp1
iface vx_ptp1
	vxlan-id        2342
	vxlan-local-ip  192.0.2.42
	vxlan-peer-ips  198.51.100.23
	#
	hwaddress f2:00:c1:01:10:01</pre> <p>A VTEP with multiple peers (unicast point-to-multipoint with ingress / head-end replication):</p>
 <pre>auto vx_her
iface vx_her
	vxlan-id	1337
	vxlan-local-ip	2001:db8:1::1
	vxlan-peer-ips  2001:db8:2::23 2001:db8:3::42 2001:db8:4::84</pre> <h2>AUTHORS</h2>
<p>Maximilian Wilhelm &lt;max@sdn.clinic&gt;</p>
