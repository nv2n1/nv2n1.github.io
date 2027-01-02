---
title: "interfaces-ng(5)"
name: "interfaces-ng"
section: "5"
letter: "i"
url: "/docs/linux/man/5-interfaces-ng/"
description: "/etc/network/interfaces – interface configuration database"
---

<p><b>/etc/network/interfaces</b> - interface configuration database</p> <h2>DESCRIPTION</h2>
<p>The <b>/etc/network/interfaces</b> file is used to specify how network interfaces are configured. The file is processed by <b><a href="/docs/linux/man/8-ifquery/">ifquery</a></b>(8), <b><a href="/docs/linux/man/8-ifup/">ifup</a></b>(8) and <b><a href="/docs/linux/man/8-ifdown/">ifdown</a></b>(8) to introspect and change system state.</p>
<p>In most cases, syntax from legacy implementations is supported as well, but that syntax is not discussed in detail here.</p> <h2>FILE SYNTAX</h2>
<p>The interface configuration database is composed of a series of stanzas. Hash symbols designate comments, which are ignored by the system.</p>
<p>A stanza is a collection of triples, where a triple is a key and value combination that is related to an <b>object</b>. Triples which are not associated with an <b>object</b> are considered to be part of the root of the configuration tree.</p>
<p>All keywords are case-sensitive and are expected to be lower-case.</p>
<p>The following is a simple example of a stanza:</p>
 <pre>auto eth0
iface eth0
    address 203.0.113.2/24
    gateway 203.0.113.1</pre> <p>This stanza defines an interface named <b>eth0</b> which is configured with an address of <b>203.0.113.2</b> and gateway of <b>203.0.113.1</b>.</p> <h2>SUPPORTED KEYWORDS FOR UNASSOCIATED TRIPLES</h2>
<p><b>auto</b> <i>object</i></p>
<p>Designates that <i>object</i> should be automatically configured by the system when appropriate.</p>
<p><b>iface</b> <i>object</i></p>
<p>Begins a new declaration for <i>object</i>. Any child keyword associated with the declaration will be stored inside <i>object</i>.</p>
<p><b>source</b> <i>filename</i></p>
<p>Includes the file <i>filename</i> as configuration data. Shell wildcards can be used. See <a href="/docs/linux/man/3-wordexp/">wordexp</a>(3).</p>
<p><b>source-directory</b> <i>directory</i></p>
<p>Includes the files in <i>directory</i> as configuration data.</p>
<p><b>template</b> <i>object</i></p>
<p>Begins a new declaration for <i>object</i>, like <b>iface</b>, except that <i>object</i> is defined as a <b>template</b>.</p> <h2>SUPPORTED KEYWORDS FOR OBJECT TRIPLES</h2>
<p>Any keyword may be used inside an interface declaration block, but the system will only respond to certain keywords by default:</p>
<p><b>address</b> <i>address</i></p>
<p>Associates an IPv4 or IPv6 address in CIDR notation with the parent interface. If an IP address without a prefix length is given a given <i>netmask</i> attribute is used if present. If neither a prefix length nor a <i>netmask</i> are given a /24 or /64 prefix length is presumed for IPv4 / IPv6 as of compatibility reasons to classic ifupdown.</p>
<p><b>netmask</b> <i>netmask</i></p>
<p>Associates a fallback netmask with the parent interface for addresses which do not have a CIDR length set. This option is for backwards compatibility and should not be used in new deployments.</p>
<p><b>point-to-point</b> <i>address</i></p>
<p>Sets the given IPv4 <i>address</i> as the peer address on the interface. This setting only takes effect for the IPv4 address familiy and only makes sense in combination with a /32 netmask. For compatiblity with ifupdown and ifupdown2, <i>pointopoint</i> is an alias for this parameter.</p>
<p><b>gateway</b> <i>address</i></p>
<p>Associates an IPv4 or IPv6 address with the parent interface for use as a default route (gateway). This usually is given once for IPv4 and once for IPv6 (in a Dual-Stack setup).</p>
<p><b>link-type</b> <i>link-type</i></p>
<p>Denotes the link-type of the interface. When set to <i>dummy</i>, the interface is created as a virtual dummy interfaces. When set to <i>veth</i> the interface is created as virtual veth interface (pair).</p>
<p><b>veth-peer-name</b> <i>peer-name</i></p>
<p>Denotes the name of the veth peer interfaces. If not set the kernel will name the veth peer interface as <i>vethN</i> with N being an integer number.</p>
<p><b>alias</b> <i>alias</i></p>
<p>Sets the given alias on the interface.</p>
<p><b>requires</b> <i>interfaces</i>...</p>
<p>Designates one or more required interfaces that must be brought up before configuration of the parent interface. Interfaces associated with the parent are taken down at the same time as the parent.</p>
<p><b>inherit</b> <i>object</i></p>
<p>Designates that the configured interface should inherit configuration data from <i>object</i>. Normally <i>object</i> must be a <b>template</b>.</p>
<p><b>use</b> <i>executor</i></p>
<p>Designates that an executor should be used. See <i>EXECUTORS</i> section for more information on executors.</p>
<p><b>pre-down</b> <i>command</i></p>
<p>Runs <i>command</i> before taking the interface down.</p>
<p><b>down</b> <i>command</i></p>
<p>Runs <i>command</i> when the interface is taken down.</p>
<p><b>post-down</b> <i>command</i></p>
<p>Runs <i>command</i> after taking the interface down.</p>
<p><b>pre-up</b> <i>command</i></p>
<p>Runs <i>command</i> before bringing the interface up.</p>
<p><b>up</b> <i>command</i></p>
<p>Runs <i>command</i> when the interface is brought up.</p>
<p><b>post-up</b> <i>command</i></p>
<p>Runs <i>command</i> after bringing the interface up.</p>
<p>Additional packages such as <b>bonding</b>, <b>bridge</b>, <b>tunnel</b>, <b>vrf</b> and <b>vxlan</b> add additional keywords to this vocabulary.</p> <h2>EXECUTORS</h2>
<p>The <b>use</b> keyword designates that an <i>executor</i> should be used. This system is extendable by additional packages, but the most common executors are:</p>
<p><b>batman</b></p>
<p>The interface is a B.A.T.M.A.N. adv. mesh interface. Configuration of B.A.T.M.A.N. adv. interfaces requires the <b>batctl</b> untiliy to be installed.</p>
<p><b>bond</b></p>
<p>The interface is a bonded interface. Configuration of bonded interfaces requires the <b>bonding</b> package to be installed.</p>
<p><b>bridge</b></p>
<p>The interface is an ethernet bridge. Configuration of ethernet bridges requires the <b>bridge</b> package to be installed.</p>
<p><b>dhcp</b></p>
<p>Use a DHCP client to learn the IPv4 address of an interface.</p>
<p><b>forward</b></p>
<p>Configures forwarding settings on the interface.</p>
<p><b>loopback</b></p>
<p>Designates the interface as a loopback device.</p>
<p><b>ppp</b></p>
<p>Designates the interface as a PPP device. Configuration of PPP interfaces require the <b>ppp</b> and probably the <b>pppoe</b> packages to be installed.</p>
<p><b>tunnel</b></p>
<p>The interface is a tunnel. Configuration of tunnels requires the <b>tunnel</b> package to be installed on Alpine Linux.</p>
<p><b>vrf</b></p>
<p>The interface is a VRF. Configuration of VRFs requires the <b>vrf</b> package to be installed.</p>
<p><b>vxlan</b></p>
<p>The interface is a Virtual Extensible LAN (VXLAN) tunnel endpoint.</p>
<p><b>wifi</b></p>
<p>The interface is a Wi-Fi (IEEE 802.11) client interface. Configuration of the WiFi client interface requires the <b>wireless-tools</b> package to be installed. The <b>wpa_supplicant</b> package must also be installed to connect to hotspots using WPA-based security.</p>
<p><b>wireguard</b></p>
<p>The interface is a Wireguard VPN tunnel endpoint.</p>
<p>Check <b>interfaces-&lt;executor&gt;(5)</b> for further informaton about a given executor and available configuration parameters.</p>
<p>If the <i>auto_executor_selection</i> ifupdown-ng.conf option is enabled, <b>use</b> statements will automatically be added for executors when their configuration statements are present in the interfaces file.</p> <h2>EXAMPLES</h2>
<p>Configure a bridge interface <b>br0</b> with <b>bond0</b> attached to it, which is a failover between <b>eth0</b> and <b>eth1</b>. This requires the <b>bonding</b> and <b>bridge</b> packages to be installed:</p>
 <pre>auto br0
iface br0
    use bridge
    requires bond0
    address 203.0.113.2/24
    gateway 203.0.113.1
iface bond0
    use bond
    requires eth0 eth1
    bond-mode 802.3ad
    bond-xmit-hash-policy layer2+3</pre> <p>Configure a network interface to use DHCP to learn its IPv4 address:</p>
 <pre>auto eth0
iface eth0
    use dhcp</pre> <h2>SEE ALSO</h2>
<p><b>ifstate</b>(5) <b>ifupdown-ng.conf</b>(5) <b><a href="/docs/linux/man/8-ifup/">ifup</a></b>(8) <b><a href="/docs/linux/man/8-ifdown/">ifdown</a></b>(8) <b><a href="/docs/linux/man/8-ifquery/">ifquery</a></b>(8) <b>ifctrstat</b>(8) <b>interfaces-batman</b>(5) <b>interfaces-bond</b>(5) <b>interfaces-bridge</b>(5) <b>interfaces-forward</b>(5) <b>interfaces-mpls</b>(5) <b>interfaces-ppp</b>(5) <b>interfaces-tunnel</b>(5) <b>interfaces-vrf</b>(5) <b>interfaces-vxlan</b>(5) <b>interfaces-wifi</b>(5) <b>interfaces-wireguard</b>(5)</p> <h2>AUTHORS</h2>
<p>Ariadne Conill &lt;ariadne@dereferenced.org&gt; <br/> Maximilian Wilhelm &lt;max@sdn.clinic&gt;</p>
