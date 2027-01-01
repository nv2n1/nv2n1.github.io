---
title: "if_lagg(4)"
name: "if_lagg"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_lagg/"
description: "lagg – link aggregation and link failover interface"
---

<p><code>lagg</code> – link aggregation and link failover interface</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device lagg</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_lagg_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>lagg</code> interface allows aggregation of multiple network interfaces as one virtual <code>lagg</code> interface for the purpose of providing fault-tolerance and high-speed links.</p>
<p>A <code>lagg</code> interface can be created using the <code>ifconfig lagg</code><var>N</var> <code>create</code> command. It can use different link aggregation protocols specified using the <code>laggproto</code> <var>proto</var> option. Child interfaces can be added using the <code>laggport</code> <var>child-iface</var> option and removed using the <code>-laggport</code> <var>child-iface</var> option.</p>
<p>The driver currently supports the aggregation protocols <code>failover</code> (the default), <code>lacp</code>, <code>loadbalance</code>, <code>roundrobin</code>, <code>broadcast</code>, and <code>none</code>. The protocols determine which ports are used for outgoing traffic and whether a specific port accepts incoming traffic. The interface link state is used to validate if the port is active or not.</p>
<dl> 
<dt><code>failover</code></dt> 
<dd>Sends traffic only through the active port. If the master port becomes unavailable, the next active port is used. The first interface added is the master port; any interfaces added after that are used as failover devices. <p>By default, received traffic is only accepted when they are received through the active port. This constraint can be relaxed by setting the <var>net.link.lagg.failover_rx_all</var> <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable to a nonzero value, which is useful for certain bridged network setups.</p> </dd> 
<dt><code>lacp</code></dt> 
<dd>Supports the IEEE 802.1AX (formerly 802.3ad) Link Aggregation Control Protocol (LACP) and the Marker Protocol. LACP will negotiate a set of aggregable links with the peer in to one or more Link Aggregated Groups. Each LAG is composed of ports of the same speed, set to full-duplex operation. The traffic will be balanced across the ports in the LAG with the greatest total speed, in most cases there will only be one LAG which contains all ports. In the event of changes in physical connectivity, Link Aggregation will quickly converge to a new configuration.</dd> 
<dt><code>loadbalance</code></dt> 
<dd>Balances outgoing traffic across the active ports based on hashed protocol header information and accepts incoming traffic from any active port. This is a static setup and does not negotiate aggregation with the peer or exchange frames to monitor the link. The hash includes the Ethernet source and destination address, and, if available, the VLAN tag, and the IP source and destination address.</dd> 
<dt><code>roundrobin</code></dt> 
<dd>Distributes outgoing traffic using a round-robin scheduler through all active ports and accepts incoming traffic from any active port. Using <code>roundrobin</code> mode can cause unordered packet arrival at the client. Throughput might be limited as the client performs CPU-intensive packet reordering.</dd> 
<dt><code>broadcast</code></dt> 
<dd>Sends frames to all ports of the LAG and receives frames on any port of the LAG.</dd> 
<dt><code>none</code></dt> 
<dd>This protocol is intended to do nothing: it disables any traffic without disabling the <code>lagg</code> interface itself.</dd>
</dl>
<p>Each <code>lagg</code> interface is created at runtime using interface cloning. This is most easily done with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>create</code> command or using the <var>cloned_interfaces</var> variable in rc.conf(5).</p>
<p>The MTU of the first interface to be added is used as the lagg MTU. All additional interfaces are required to have exactly the same value.</p>
<p>The <code>loadbalance</code> and <code>lacp</code> modes will use the RSS hash from the network card if available to avoid computing one, this may give poor traffic distribution if the hash is invalid or uses less of the protocol header information. Local hash computation can be forced per interface by setting the <code>-use_flowid</code> <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) flag. The default for new interfaces is set via the <var>net.link.lagg.default_use_flowid</var> <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8).</p> <h2>EXAMPLES</h2>
<p>Create a link aggregation using LACP with two bge(4) Gigabit Ethernet interfaces:</p> <pre># ifconfig bge0 up
# ifconfig bge1 up
# ifconfig lagg0 create
# ifconfig lagg0 laggproto lacp laggport bge0 laggport bge1 \
	192.168.1.1 netmask 255.255.255.0</pre> <p>Create a link aggregation using ROUNDROBIN with two bge(4) Gigabit Ethernet interfaces and set a stride of 500 packets per interface:</p> <pre># ifconfig bge0 up
# ifconfig bge1 up
# ifconfig lagg0 create
# ifconfig lagg0 laggproto roundrobin laggport bge0 laggport bge1 \
	192.168.1.1 netmask 255.255.255.0
# ifconfig lagg0 rr_limit 500</pre> <p>The following example uses an active failover interface to set up roaming between wired and wireless networks using two network devices. Whenever the wired master interface is unplugged, the wireless failover device will be used:</p> <pre># ifconfig em0 up
# ifconfig ath0 ether 00:11:22:33:44:55
# ifconfig create wlan0 wlandev ath0 ssid my_net up
# ifconfig lagg0 create
# ifconfig lagg0 laggproto failover laggport em0 laggport wlan0 \
	192.168.1.1 netmask 255.255.255.0</pre> <p>(Note the mac address of the wireless device is forced to match the wired device as a workaround.)</p> <h2>SEE ALSO</h2>
<p>ng_one2many(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>lagg</code> device first appeared in FreeBSD 6.3.</p> <h2>AUTHORS</h2>
<p>The <code>lagg</code> driver was written under the name <code>trunk</code> by Reyk Floeter &lt;<a href="mailto:reyk@openbsd.org">reyk@openbsd.org</a>&gt;. The LACP implementation was written by YAMAMOTO Takashi for NetBSD.</p> <h2>BUGS</h2>
<p>There is no way to configure LACP administrative variables, including system and port priorities. The current implementation always performs active-mode LACP and uses 0x8000 as system and port priorities.</p>
