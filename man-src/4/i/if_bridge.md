---
title: "if_bridge(4)"
name: "if_bridge"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_bridge/"
description: "if_bridge – network bridge device"
---

<p><code>if_bridge</code> – network bridge device</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device if_bridge</p><p>Alternatively, to load the driver as a module at boot time, place the following lines in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_bridge_load="YES"
bridgestp_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>if_bridge</code> driver creates a logical link between two or more IEEE 802 networks that use the same (or “similar enough”) framing format. For example, it is possible to bridge Ethernet and 802.11 networks together, but it is not possible to bridge Ethernet and Token Ring together.</p>
<p>Each <code>if_bridge</code> interface is created at runtime using interface cloning. This is most easily done with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>create</code> command or using the <var>cloned_interfaces</var> variable in rc.conf(5).</p>
<p>The <code>if_bridge</code> interface randomly chooses a link (MAC) address in the range reserved for locally administered addresses when it is created. This address is guaranteed to be unique <i>only</i> across all <code>if_bridge</code> interfaces on the local machine. Thus you can theoretically have two bridges on the different machines with the same link addresses. The address can be changed by assigning the desired link address using <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p>
<p>If <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) node <var>net.link.bridge.inherit_mac</var> has non-zero value, newly created bridge will inherit MAC address from its first member instead of choosing random link-level address. This will provide more predictable bridge MAC without any additional configuration, but currently this feature is known to break some L2 protocols, for example PPPoE that is provided by ng_pppoe(4) and ppp(8). Now this feature is considered as experimental and is turned off by-default.</p>
<p>A bridge can be used to provide several services, such as a simple 802.11-to-Ethernet bridge for wireless hosts, and traffic isolation.</p>
<p>A bridge works like a switch, forwarding traffic from one interface to another. Multicast and broadcast packets are always forwarded to all interfaces that are part of the bridge. For unicast traffic, the bridge learns which MAC addresses are associated with which interfaces and will forward the traffic selectively.</p>
<p>All the bridged member interfaces need to be up in order to pass network traffic. These can be enabled using <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) or <var>ifconfig_</var>⟨<var>interface</var>⟩<code>=&quot;up&quot;</code> in rc.conf(5).</p>
<p>The MTU of the first member interface to be added is used as the bridge MTU. All additional members are required to have exactly the same value.</p>
<p>The TOE, TSO, TXCSUM and TXCSUM6 capabilities on all interfaces added to the bridge are disabled if any of the interfaces doesn't support/enable them. The LRO capability is always disabled. All the capabilities are restored when the interface is removed from bridge. Changing capabilities in run time may cause NIC reinit and the link flap.</p>
<p>The bridge supports “monitor mode”, where the packets are discarded after bpf(4) processing, and are not processed or forwarded further. This can be used to multiplex the input of two or more interfaces into a single bpf(4) stream. This is useful for reconstructing the traffic for network taps that transmit the RX/TX signals out through two separate interfaces.</p> <h2>IPV6 SUPPORT</h2>
<p><code>if_bridge</code> supports the <code>AF_INET6</code> address family on bridge interfaces. The following rc.conf(5) variable configures an IPv6 link-local address on <code>bridge0</code> interface:</p> <pre>ifconfig_bridge0_ipv6=&quot;up&quot;</pre> <p>or in a more explicit manner:</p> <pre>ifconfig_bridge0_ipv6=&quot;inet6 auto_linklocal&quot;</pre> <p>However, the <code>AF_INET6</code> address family has a concept of scope zone. Bridging multiple interfaces change the zone configuration because multiple links are merged to each other and form a new single link while the member interfaces still work individually. This means each member interface still has a separate link-local scope zone and the <code>if_bridge</code> interface has another single, aggregated link-local scope zone at the same time. This situation is clearly against the description &quot;zones of the same scope cannot overlap&quot; in Section 5, RFC 4007. Although it works in most cases, it can cause some conterintuitive or undesirable behavior in some edge cases when both of the <code>if_bridge</code> interface and one of the member interface have an IPv6 address and applications use both of them.</p>
<p>To prevent this situation, <code>if_bridge</code> checks whether a link-local scoped IPv6 address is configured on a member interface to be added and the <code>if_bridge</code> interface. When the <code>if_bridge</code> interface has IPv6 addresses, IPv6 addresses on the member interface will be automatically removed before the interface is added.</p>
<p>This behavior can be disabled by setting <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable <var>net.link.bridge.allow_llz_overlap</var> to <code>1</code>.</p>
<p>Note that <code>ACCEPT_RTADV</code> and <code>AUTO_LINKLOCAL</code> interface flag are not enabled by default on <code>if_bridge</code> interface even when <var>net.inet6.ip6.accept_rtadv</var> and/or <var>net.inet6.ip6.auto_linklocal</var> is set to <code>1</code>.</p> <h2>SPANNING TREE</h2>
<p>The <code>if_bridge</code> driver implements the Rapid Spanning Tree Protocol (RSTP or 802.1w) with backwards compatibility with the legacy Spanning Tree Protocol (STP). Spanning Tree is used to detect and remove loops in a network topology.</p>
<p>RSTP provides faster spanning tree convergence than legacy STP, the protocol will exchange information with neighbouring switches to quickly transition to forwarding without creating loops.</p>
<p>The code will default to RSTP mode but will downgrade any port connected to a legacy STP network so is fully backward compatible. A bridge can be forced to operate in STP mode without rapid state transitions via the <var>proto</var> command in <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p>
<p>The bridge can log STP port changes to <a href="/docs/linux/man/3-syslog/">syslog</a>(3) by enabling the <var>net.link.bridge.log_stp</var> variable using <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8).</p> <h2>PACKET FILTERING</h2>
<p>Packet filtering can be used with any firewall package that hooks in via the pfil(9) framework. When filtering is enabled, bridged packets will pass through the filter inbound on the originating interface, on the bridge interface and outbound on the appropriate interfaces. Either stage can be disabled. The filtering behaviour can be controlled using <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8):</p>
<dl> 
<dt><var>net.link.bridge.pfil_onlyip</var></dt> 
<dd>Controls the handling of non-IP packets which are not passed to pfil(9). Set to <code>1</code> to only allow IP packets to pass (subject to firewall rules), set to <code>0</code> to unconditionally pass all non-IP Ethernet frames.</dd> 
<dt><var>net.link.bridge.pfil_member</var></dt> 
<dd>Set to <code>1</code> to enable filtering on the incoming and outgoing member interfaces, set to <code>0</code> to disable it.</dd> 
<dt><var>net.link.bridge.pfil_bridge</var></dt> 
<dd>Set to <code>1</code> to enable filtering on the bridge interface, set to <code>0</code> to disable it.</dd> 
<dt><var>net.link.bridge.pfil_local_phys</var></dt> 
<dd>Set to <code>1</code> to additionally filter on the physical interface for locally destined packets. Set to <code>0</code> to disable this feature.</dd> 
<dt><var>net.link.bridge.ipfw</var></dt> 
<dd>Set to <code>1</code> to enable layer2 filtering with ipfirewall(4), set to <code>0</code> to disable it. This needs to be enabled for dummynet(4) support. When <var>ipfw</var> is enabled, <var>pfil_bridge</var> and <var>pfil_member</var> will be disabled so that IPFW is not run twice; these can be re-enabled if desired.</dd> 
<dt><var>net.link.bridge.ipfw_arp</var></dt> 
<dd>Set to <code>1</code> to enable layer2 ARP filtering with ipfirewall(4), set to <code>0</code> to disable it. Requires <var>ipfw</var> to be enabled.</dd>
</dl>
<p>ARP and REVARP packets are forwarded without being filtered and others that are not IP nor IPv6 packets are not forwarded when <var>pfil_onlyip</var> is enabled. IPFW can filter Ethernet types using <code>mac-type</code> so all packets are passed to the filter for processing.</p>
<p>The packets originating from the bridging host will be seen by the filter on the interface that is looked up in the routing table.</p>
<p>The packets destined to the bridging host will be seen by the filter on the interface with the MAC address equal to the packet's destination MAC. There are situations when some of the bridge members are sharing the same MAC address (for example the vlan(4) interfaces: they are currently sharing the MAC address of the parent physical interface). It is not possible to distinguish between these interfaces using their MAC address, excluding the case when the packet's destination MAC address is equal to the MAC address of the interface on which the packet was entered to the system. In this case the filter will see the incoming packet on this interface. In all other cases the interface seen by the packet filter is chosen from the list of bridge members with the same MAC address and the result strongly depends on the member addition sequence and the actual implementation of <code>if_bridge</code>. It is not recommended to rely on the order chosen by the current <code>if_bridge</code> implementation: it can be changed in the future.</p>
<p>The previous paragraph is best illustrated with the following pictures. Let</p>
<ul> <li>the MAC address of the incoming packet's destination is <code>nn:nn:nn:nn:nn:nn</code>,</li> <li>the interface on which packet entered the system is <code>ifX</code>,</li> <li><code>ifX</code> MAC address is <code>xx:xx:xx:xx:xx:xx</code>,</li> <li>there are possibly other bridge members with the same MAC address <code>xx:xx:xx:xx:xx:xx</code>,</li> <li>the bridge has more than one interface that are sharing the same MAC address <code>yy:yy:yy:yy:yy:yy</code>; we will call them <code>vlanY1</code>, <code>vlanY2</code>, etc.</li>
</ul>
<p>Then if the MAC address <code>nn:nn:nn:nn:nn:nn</code> is equal to the <code>xx:xx:xx:xx:xx:xx</code> then the filter will see the packet on the interface <code>ifX</code> no matter if there are any other bridge members carrying the same MAC address. But if the MAC address <code>nn:nn:nn:nn:nn:nn</code> is equal to the <code>yy:yy:yy:yy:yy:yy</code> then the interface that will be seen by the filter is one of the <code>vlanYn</code>. It is not possible to predict the name of the actual interface without the knowledge of the system state and the <code>if_bridge</code> implementation details.</p>
<p>This problem arises for any bridge members that are sharing the same MAC address, not only to the vlan(4) ones: they we taken just as the example of such situation. So if one wants the filter the locally destined packets based on their interface name, one should be aware of this implication. The described situation will appear at least on the filtering bridges that are doing IP-forwarding; in some of such cases it is better to assign the IP address only to the <code>if_bridge</code> interface and not to the bridge members. Enabling <var>net.link.bridge.pfil_local_phys</var> will let you do the additional filtering on the physical interface.</p> <h2>EXAMPLES</h2>
<p>The following when placed in the file /etc/rc.conf will cause a bridge called “<code>bridge0</code>” to be created, and will add the interfaces “<code>wlan0</code>” and “<code>fxp0</code>” to the bridge, and then enable packet forwarding. Such a configuration could be used to implement a simple 802.11-to-Ethernet bridge (assuming the 802.11 interface is in ad-hoc mode).</p> <pre>cloned_interfaces=&quot;bridge0&quot;
ifconfig_bridge0=&quot;addm wlan0 addm fxp0 up&quot;</pre> <p>For the bridge to forward packets, all member interfaces and the bridge need to be up. The above example would also require:</p> <pre>create_args_wlan0=&quot;wlanmode hostap&quot;
ifconfig_wlan0=&quot;up ssid my_ap mode 11g&quot;
ifconfig_fxp0=&quot;up&quot;</pre> <p>Consider a system with two 4-port Ethernet boards. The following will cause a bridge consisting of all 8 ports with Rapid Spanning Tree enabled to be created:</p> <pre>ifconfig bridge0 create
ifconfig bridge0 \
    addm fxp0 stp fxp0 \
    addm fxp1 stp fxp1 \
    addm fxp2 stp fxp2 \
    addm fxp3 stp fxp3 \
    addm fxp4 stp fxp4 \
    addm fxp5 stp fxp5 \
    addm fxp6 stp fxp6 \
    addm fxp7 stp fxp7 \
    up</pre> <p>The bridge can be used as a regular host interface at the same time as bridging between its member ports. In this example, the bridge connects em0 and em1, and will receive its IP address through DHCP:</p> <pre>cloned_interfaces=&quot;bridge0&quot;
ifconfig_bridge0=&quot;addm em0 addm em1 DHCP&quot;
ifconfig_em0=&quot;up&quot;
ifconfig_em1=&quot;up&quot;</pre> <p>The bridge can tunnel Ethernet across an IP internet using the EtherIP protocol. This can be combined with ipsec(4) to provide an encrypted connection. Create a gif(4) interface and set the local and remote IP addresses for the tunnel, these are reversed on the remote bridge.</p> <pre>ifconfig gif0 create
ifconfig gif0 tunnel 1.2.3.4 5.6.7.8 up
ifconfig bridge0 create
ifconfig bridge0 addm fxp0 addm gif0 up</pre> <p>Note that FreeBSD 6.1, 6.2, 6.3, 7.0, 7.1, and 7.2 have a bug in the EtherIP protocol. For more details and workaround, see gif(4) manual page.</p> <h2>SEE ALSO</h2>
<p>gif(4), ipf(4), ipfw(4), pf(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>if_bridge</code> driver first appeared in FreeBSD 6.0.</p> <h2>AUTHORS</h2>
<p>The <code>bridge</code> driver was originally written by Jason L. Wright &lt;<a href="mailto:jason@thought.net">jason@thought.net</a>&gt; as part of an undergraduate independent study at the University of North Carolina at Greensboro.</p>
<p>This version of the <code>if_bridge</code> driver has been heavily modified from the original version by Jason R. Thorpe &lt;<a href="mailto:thorpej@wasabisystems.com">thorpej@wasabisystems.com</a>&gt;.</p>
<p>Rapid Spanning Tree Protocol (RSTP) support was added by Andrew Thompson &lt;<a href="mailto:thompsa@FreeBSD.org">thompsa@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>The <code>if_bridge</code> driver currently supports only Ethernet and Ethernet-like (e.g., 802.11) network devices, with exactly the same interface MTU size as the bridge device.</p>
