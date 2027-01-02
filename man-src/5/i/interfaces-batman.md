---
title: "interfaces-batman(5)"
name: "interfaces-batman"
section: "5"
letter: "i"
url: "/docs/linux/man/5-interfaces-batman/"
description: "interfaces-batman – B.A.T.M.A.N. adv. extensions for the interfaces(5) file format"
---

<p><b>interfaces-batman</b> - B.A.T.M.A.N. adv. extensions for the <a href="/docs/linux/man/5-interfaces/">interfaces</a>(5) file format</p> <h2>DESCRIPTION</h2>
<p>Better Approach To Mobile Ad-Hoc Networking (B.A.T.M.A.N.) advanced is a mesh protocol which provides an Ethernet overlay network over an Ethernet underlay. The overlay interface is called <i>meshif</i> whereas underlay interfaces are called <i>hardif</i>.</p>
<p>It's supported in the Linux kernel and thus available in many Linux environments. The ifupdown-ng exectuor relies on the <b>batctl</b> tool being installed. Support for setting interface based hop-penalties required Linux Kernel 5.8 or later.</p>
<p>B.A.T.M.A.N. adv. adds 30-60 bytes of encapsulation overhead depending on wether netword coding is activated or not. This should be taken into consideration when setting up overlay networks, particularly on underlay networks with a conventional 1500 byte MTU.</p>
<p>See https://www.open-mesh.org/projects/open-mesh/wiki for more details and updates.</p>
<p>The following options allow to set up B.A.T.M.A.N. adv. interfaces.</p> <h2>BATMAN-RELATED OPTIONS</h2>
<p><b>batman-ifaces</b> <i>list of interfaces</i></p>
<p>Specifies the underlay interfaces (hardifs) which should be configured for the B.A.T.M.A.N. adv. meshif defined within the iface stanza.</p>
<p><b>batman-hop-penalty</b> <i>hop-penalty</i></p>
<p>The <i>hop-penalty</i> defines the cost of traversing a node or an interface. The <i>hop-penalty</i> is a numeric value between 0 and 255. Historically a <i>hop-penalty</i> could only be set on a meshif, since B.A.T.M.A.N adv. v2020.3 (included in Kernel 5.8) it can also be set on a per-interfaces (hardif) basis.</p>
<p><b>batman-gw-mode</b> <i>gw-mode</i></p>
<p>Denotes the gateway mode which controls the role this node will play within this B.A.T.M.A.N. adv. instance. The mode can be <i>off</i>, <i>client</i>, or <i>server</i>.</p>
<p><b>batman-distributed-arp-table</b> <i>mode</i></p>
<p>Activates or deactivates the Distributed ARP table (DAT) within this B.A.T.M.A.N. adv. instance. Valid values are <i>enable</i> and <i>disable</i>.</p>
<p><b>batman-multicast-mode</b> <i>mode</i></p>
<p>Activates or deactivates the multicast mode of this B.A.T.M.A.N. adv. instance. Valid values are <i>enable</i> and <i>disable</i>.</p> <h2>EXAMPLES</h2>
<p>A B.A.T.M.A.N. adv. <i>meshif</i>:</p>
 <pre>auto bat-pad-cty
iface bat-pad-cty
	batman-ifaces dummy-pad-cty vlan1234
	batman-hop-penalty 5
	#
	hwaddress f2:00:c1:01:00:00
	mtu 1500</pre> <p>A B.A.T.M.A.N. adv. member interfaces (<i>hardif</i>):</p>
 <pre>auto vlan1234
iface vlan1234
	mtu 1560
	batman-hop-penalty 10</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-batctl/">batctl</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Maximilian Wilhelm &lt;max@sdn.clinic&gt;</p>
