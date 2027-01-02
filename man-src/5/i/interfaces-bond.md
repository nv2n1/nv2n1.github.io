---
title: "interfaces-bond(5)"
name: "interfaces-bond"
section: "5"
letter: "i"
url: "/docs/linux/man/5-interfaces-bond/"
description: "interfaces-bond – Bonding/LAG extensions for the interfaces(5) file format"
---

<p><b>interfaces-bond</b> - Bonding/LAG extensions for the <a href="/docs/linux/man/5-interfaces/">interfaces</a>(5) file format</p> <h2>DESCRIPTION</h2>
<p>The Linux implementation for Ling Aggregation Groups (LAGs) is called <i>bonding</i>, whereas a LAG interface is called <i>bond</i>. The Linux bonding implementation supports active/passive setups, classical EtherChannels as well as LACP (802.3ad).</p>
<p>The following options set up bonding/LAG interfaces with ifupdown-ng.</p>
<p>See https://www.kernel.org/doc/Documentation/networking/bonding.rst and for more information.</p> <h2>BOND-RELATED OPTIONS</h2>
<p>A bond interface must have at least one member port set. All other options are optional.</p>
<p><b>bond-members</b> <i>list of interfaces</i></p>
<p>Denotes the physical member interfaces to form this LAG. For compatiblity to ifupdown1 and ifupdown2 <i>slaves</i> as well as <i>bond-slaves</i> are an alias for this option. This option is required.</p>
<p><b>bond-mode</b> <i>mode</i></p>
<p>Denotes the mode for this LAG. The <i>mode</i> can be given as string or as numerical value. Valid values are <i>balance-rr</i> (0), <i>active-backup</i> (1), <i>balance-xor</i> (2), <i>broadcast</i> (3), <i>802.3ad</i> (4), <i>balance-tlb</i> (5), <i>balance-alb</i> (6). The default is <i>balance-rr</i>.</p>
<p><b>bond-xmit-hash-policy</b> <i>policy</i></p>
<p>Denotes the hash policy/algorithm used to distribute packets across the physical links. This only applies for modes <i>balance-alb</i>, <i>balance-tlb</i>, <i>balance-xor</i>, and <i>802.3ad</i>. The <i>policy</i> can be given as string or as numerical value. Valid values are <i>layer2</i> (0), <i>layer3+4</i> (1), <i>layer2+3</i> (2), <i>encap2+3</i> (3), and <i>encap3+4</i> (4). The default is <i>layer2</i>.</p>
<p><b>bond-min-links</b> <i>number</i></p>
<p>Denotes the minimum number of available links before turning on carrier.</p>
<p><b>bond-miimon</b> <i>interval</i></p>
<p>Denotes the MII link monitoring frequency in milliseconds. This determines how often the link state of each slave is inspected for link failures. A value of zero disables MII link monitoring. The default is 0.</p>
<p><b>bond-use-carrier</b> <i>bool</i></p>
<p>Denotes wether miimon uses MII or ethtool ioctls vs. the netif_carrier_ok() call to determine member link status. A value of 1 enables the use of netif_carrier_ok(), a value of 0 will use the deprecated MII / ETHTOOL ioctls. The default is 1.</p>
<p><b>bond-updelay</b> <i>delay</i></p>
<p>Denotes the delay in milliseconds before considering link up, in milliseconds. The default is 0.</p>
<p><b>bond-downdelay</b> <i>delay</i></p>
<p>Denotes the delay in milliseconds before considering link down, in milliseconds. The default is 0.</p>
<p><b>bond-all-slaves-active</b> <i>bool</i></p>
<p>Denotes wether duplicate frames (received on inactive ports) should be dropped (0) or delivered (1). The default is 0.</p>
<p><b>bond-packets-per-slave</b> <i>num_packets</i></p>
<p>Denotes the number of packets to transmit through a member before moving to the next one. When set to 0 then a slave is chosen at random. The valid range is 0 - 65535; the default value is 1. This option has effect only in balance-rr mode.</p>
<p><b>bond-lp-interval</b> <i>interval</i></p>
<p>Denotes the interval in seconds between sending learning packets to each members peer switch. The valid range is 1 - 0x7fffffff; the default value is 1. This option has effect only in modes balance-tlb and balance-alb.</p>
<p><b>bond-resend-igmp</b> <i>number</i></p>
<p>Denotes the number of IGMP membership reports to send after a link failover happend. The valid range is 0 - 255; a value of 0 prevents the IGMP membership report from being issued in response to the failover event. The default is 1. This option is useful for bonding modes balance-rr, active-backup balance-tlb and balance-alb, in which a failover can switch the IGMP traffic from one slave to another.</p> <h2>LACP-RELATED OPTIONS</h2>
<p>The following options are only valid in LACP (802.3ad) mode.</p>
<p><b>bond-lacp-rate</b> <i>rate</i></p>
<p>Denotes the <i>rate</i> of LACPDU requested from the peer. The <i>rate</i> can be given as string or as numerical value. Valid values are slow (0) and fast (1). The default is slow.</p>
<p><b>bond-ad-select</b> <i>mode</i></p>
<p>Denotes the 802.3ad aggregation selection logic. The <i>mode</i> can be given as string or as numerical value. Valid values are <i>stable</i> (0), <i>bandwidth</i> (1) and <i>cound</i> (2). The default is <i>stable</i>.</p>
<p><b>bond-ad-actor-sys-prio</b> <i>priority</i></p>
<p>Denotes the LACP system priority. The allowed range is 1 - 65535. The default value is 65535.</p>
<p><b>bond-ad-user-port-key</b> <i>key</i></p>
<p>Denotes the upper 10 bits of the port-key. he values can be from 0 - 1023. The default is 0.</p> <h2>ACTIVE/BACKUP-RELATED OPTIONS</h2>
<p>The following options are only valid in active/passive setups.</p>
<p><b>bond-primary</b> <i>interface</i></p>
<p>Denotes the primary member interface The specified device will always be the active slave while it is available. The primary option is only valid for active-backup, balance-tlb and balance-alb mode.</p>
<p><b>bond-primary-reselect</b> <i>policy</i></p>
<p>Denotes the reselection policy for the primary member interface. Valid values are <i>always</i> (0), <i>better</i> (1), and <i>failure</i> (2). The default is <i>always</i>.</p>
<p><b>bond-fail-over-mac</b> <i>mode</i></p>
<p>Denotes whether active-backup mode should set all member interfaces to the same MAC address at enslavement (the traditional behavior), or, when enabled, perform special handling of the bond's MAC address in accordance with the selected policy. Valid values are <i>none</i> (0), <i>active</i> (1), <i>follow</i> (2). The default is <i>none</i>.</p>
<p><b>bond-num-grat-arp</b> <i>count</i></p>
<p>Denotes the number of peer notifications (gratuitous ARPs and unsolicited IPv6 Neighbor Advertisements) to be issued after a failover event. The valid range is 0 - 255; the default is 1.</p>
<p><b>bond-num-unsol-na</b> <i>count</i></p>
<p>This is an alias for <i>bond-num-grat-arp</i></p>
<p><b>bond-peer-notif-delay</b> <i>interval</i></p>
<p>Denotes the interval in milliseconds, between each peer notification (gratuitous ARP and unsolicited IPv6 Neighbor Advertisement) issued after a failover event. The default is 0 which means to match the value of the link monitor interval.</p> <h2>ARP-RELATED OPTIONS</h2>
<p>The following options configure ARP link monitoring. The ARP monitor works by periodically checking the slave devices to determine whether they have sent or received traffic recently. Regular traffic is generated via ARP probes issued for the addresses specified by the <i>bond-arp-ip-target</i> option.</p>
<p><b>bond-arp-interval</b> <i>interval</i></p>
<p>Denotes the frequency in milliseconds to send ARP probes.</p>
<p><b>bond-arp-ip-target</b> <i>IPv4 address</i></p>
<p>Denotes the IP addresses to use as ARP monitoring peers when <i>bond-arp-interval</i> is &gt; 0.</p>
<p><b>bond-arp-validate</b> <i>mode</i></p>
<p>Specifies whether or not ARP probes and replies should be validated in any mode that supports arp monitoring, or whether non-ARP traffic should be filtered (disregarded) for link monitoring purposes. Valid values are <i>none</i> (0), <i>active</i> (1), <i>backup</i> (2), <i>all</i> (3), <i>filter</i> (4), <i>filter_active</i> (5), and <i>filter_backup</i> (6). The default is <i>none</i>.</p>
<p><b>bond-arp-all-targets</b> <i>mode</i></p>
<p>Denotes the number of <i>bond-arp-ip-targets</i> that have to be reachable to consider the member interface to be up. Valid options are <i>any</i> (0) and <i>all</i> (1). The default is <i>any</i>.</p> <h2>EXAMPLES</h2>
<p>A bond using two links and LACP (802.3ad):</p>
 <pre>auto bond0
iface bond0
	bond-members eth0 eth1
	bond-mode 802.3ad
	bond-xmit-hash-policy layer3+4
	bond-min-links 1
	#
	address 192.0.2.42/24
	address 2001:db8::42/64</pre> <h2>AUTHORS</h2>
<p>Maximilian Wilhelm &lt;max@sdn.clinic&gt;</p>
