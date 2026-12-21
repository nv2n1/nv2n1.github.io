---
title: "veth(4)"
name: "veth"
section: "4"
letter: "v"
url: "/docs/linux/man/4-veth/"
description: "veth – Virtual Ethernet Device"
---

<p>veth – Virtual Ethernet Device</p> <h2>DESCRIPTION</h2>
<p>The <b>veth</b> devices are virtual Ethernet devices. They can act as tunnels between network namespaces to create a bridge to a physical network device in another namespace, but can also be used as standalone network devices.</p>
<p><b>veth</b> devices are always created in interconnected pairs. A pair can be created using the command:</p>

<pre># ip link add &lt;p1-name&gt; type veth peer name &lt;p2-name&gt;
</pre><p>In the above, <i>p1-name</i> and <i>p2-name</i> are the names assigned to the two connected end points.</p>
<p>Packets transmitted on one device in the pair are immediately received on the other device. When either device is down, the link state of the pair is down.</p>
<p><b>veth</b> device pairs are useful for combining the network facilities of the kernel together in interesting ways. A particularly interesting use case is to place one end of a <b>veth</b> pair in one network namespace and the other end in another network namespace, thus allowing communication between network namespaces. To do this, one can provide the <b>netns</b> parameter when creating the interfaces:</p>

<pre># ip link add &lt;p1-name&gt; netns &lt;p1-ns&gt; type veth peer &lt;p2-name&gt; netns &lt;p2-ns&gt;
</pre><p>or, for an existing <b>veth</b> pair, move one side to the other namespace:</p>

<pre># ip link set &lt;p2-name&gt; netns &lt;p2-ns&gt;
</pre><p><b><a href="/docs/linux/man/8-ethtool/">ethtool</a></b>(8) can be used to find the peer of a <b>veth</b> network interface, using commands something like:</p>

<pre>#<b> ip link add ve_A type veth peer name ve_B</b>;   # Create veth pair
#<b> ethtool -S ve_A</b>;         # Discover interface index of peer
NIC statistics:
     peer_ifindex: 16
#<b> ip link | grep '^16:'</b>;   # Look up interface
16: ve_B@ve_A: &lt;BROADCAST,MULTICAST,M-DOWN&gt; mtu 1500 qdisc ...
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), <b><a href="/docs/linux/man/7-network_namespaces/">network_namespaces</a></b>(7), <b><a href="/docs/linux/man/8-ip/">ip</a></b>(8), <b><a href="/docs/linux/man/8-ip-link/">ip-link</a></b>(8), <b><a href="/docs/linux/man/8-ip-netns/">ip-netns</a></b>(8)</p>
