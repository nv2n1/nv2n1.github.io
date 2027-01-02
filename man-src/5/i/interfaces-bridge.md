---
title: "interfaces-bridge(5)"
name: "interfaces-bridge"
section: "5"
letter: "i"
url: "/docs/linux/man/5-interfaces-bridge/"
description: "interfaces-bridge – Bridge extensions for the interfaces(5) file format"
---

<p><b>interfaces-bridge</b> - Bridge extensions for the <a href="/docs/linux/man/5-interfaces/">interfaces</a>(5) file format</p> <h2>DESCRIPTION</h2>
<p>Linux has support for Ethernet bridging interfaces which act like an Ethernet switch within the Linux Kernel. The following options allow to set up Ethernet bridges and adding configured interfaces to bridges.</p>
<p>See <b><a href="/docs/linux/man/8-ip-link/">ip-link</a></b>(8) for more details about the options listed below.</p> <h2>BRIDGE-RELATED OPTIONS</h2>
<p><b>bridge-ports</b> <i>list of interfaces</i></p>
<p>A space separated list of interfaces which should be configured as member interfaces of this bridge. This option must be set for the bridge to be configured.</p>
<p><b>bridge-hw</b> <i>MAC address</i></p>
<p>Denotes the <i>MAC address</i> the bridge should use.</p>
<p><b>bridge-ageing</b> <i>seconds</i></p>
<p>Denotes the time in seconds after which a MAC address will be removed from the Forwarding DataBase (FDB) after not having seen a frame with this source address.</p>
<p><b>bridge-vlan-aware</b> <i>bool</i></p>
<p>Denotes wether or not the bridge should be aware of 802.1q VLANs. <i>bool</i> can be given as <i>yes</i>/<i>no</i> or <i>0</i>/<i>1</i>. The defaul is <i>no</i>. See related options for configuring vlan-aware bridges, below.</p> <h2>SPANNING TREE RELATED BRIDGE OPTIONS</h2>
<p><b>bridge-stp</b> <i>state</i></p>
<p>Activates or deactivates IEEE 802.1d Spanning Tree Protocol (STP) support of the bridge. Valid values are <i>on</i>/<i>off</i>.</p>
<p><b>bridge-bridgeprio</b> <i>priority</i></p>
<p>Sets the bridge's priority to <i>priority</i>. The priority value is a number between 0 and 65535. Lower priority values are better. The bridge with the lowest priority will be elected <i>root</i> <i>bridge</i>.</p>
<p><b>bridge-fd</b> <i>seconds</i></p>
<p>Denotes the bridge forward delay in seconds. Valid values are between 2 and 30.</p>
<p><b>bridge-hello</b> <i>seconds</i></p>
<p>Denotes the bridge hello time in seconds. Valid values are between 1 and 10.</p>
<p><b>bridge-maxage</b> <i>seconds</i></p>
<p>Denotes the seconds until another bridge is considerd dead after reception of its last STP hello message. Valid values are between 6 and 40.</p> <h2>OPTIONS FOR VLAN-AWARE-BRIDGES</h2>
<p>The following options only have an effect on vlan-aware bridges and their ports.</p>
<p>All settings can be applied on the bridge interface itself and all member port iface stanzas. If applied on the bridge interface they take effect for the bridge interface itself and might be inherited to <i>bridge-ports</i> depending on the compatibility settings configured in <b>ifupdown-ng.conf</b>(5).</p>
<p>Configuring VLAN options on the bridge interface might be required for setting up a VLAN interface to one of the VLANs carried within the bridge. See the EXAMPLES section for an example for this scenario.</p>
<p>See <b>ifupdown-ng.conf</b>(5) for more information about compatiblity settings mentioned below.</p>
<p><b>bridge-access</b> <i>vlan ID</i></p>
<p>Configure the given <i>vlan ID</i> for untagged ingress and egress on this interface. The common description for this kind of configuration is called &quot;access port&quot;.</p>
<p><b>bridge-pvid</b> <i>vlan ID</i></p>
<p>Denotes the <i>vlan ID</i> to considered a PVID at ingress. Any untagged frames received on this interface will be assigned to this <i>vlan ID</i>. The default PVID is <i>1</i>.</p><p>If compatibility to ifupdown2 bridge port inheritance is active a <i>bridge-pvid</i> set on the bridge will be inherited to any interface configured in <i>bridge-ports</i> without a <i>bridge-pvid</i> set.</p> <p><b>bridge-vids</b> <i>list of vlan IDs</i></p>
<p>Denotes the space separated list of VLANs to be allowed tagged ingress/egress on this interface.</p><p>If compatibility to ifupdown2 bridge port inheritance is active a <i>bridge-vids</i> set on the bridge will be inherited to any interface configured in <i>bridge-ports</i> without <i>bridge-vids</i> set.</p> <p><b>bridge-allow-untagged</b> <i>bool</i></p>
<p>Denotes wether or not the bridge should allow untagged frames on ingress as well as egress. If set to <i>no</i> untagged frames will be droppped on ingress and none will be sent. <i>bool</i> can be given as <i>yes</i>/<i>no</i> or <i>0</i>/<i>1</i>. The defaul is <i>yes</i>.</p> <h2>EXAMPLES</h2>
<p>A simple layer 2 only bridge:</p>
 <pre>auto br0
iface br0
	bridge-ports eth0 veth-vm1 tap0
	bridge-fd 0
	bridge-stp off</pre> <p>A bridge with layer 3 configuration:</p>
 <pre>auto br0
iface br0
	bridge-ports eth0 veth-vm1 tap0
	bridge-fd 0
	bridge-stp off
	#
	address 192.0.2.42/24
	address 2001:db8::42/64</pre> <p>A layer 2 only vlan-aware bridge:</p>
 <pre>auto bond0
iface bond0
	bond-members eth0 eth1
	bridge-vids 23 42 84 1337
auto br0
iface br0
	bridge-ports bond0</pre> <p>A vlan-aware bridge with a VLAN interface on top:</p>
 <pre>auto eth0
iface eth0
	bridge-vids 23 42 84 1337
auto br0
iface br0
	bridge-ports eth0
	bridge-vlan-aware yes
	bridge-vids 42
auto vlan42
iface vlan42
	vlan-raw-device br0
	#
	address 192.0.2.42/24
	address 2001:db8::42/64</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-interfaces/">interfaces</a></b>(5) <b>ifupdown-ng.conf</b>(5) <b><a href="/docs/linux/man/8-ip-link/">ip-link</a></b>(8) <b><a href="/docs/linux/man/8-bridge/">bridge</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Maximilian Wilhelm &lt;max@sdn.clinic&gt;</p>
