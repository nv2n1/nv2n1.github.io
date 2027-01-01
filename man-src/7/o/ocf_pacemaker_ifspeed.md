---
title: "ocf_pacemaker_ifspeed(7)"
name: "ocf_pacemaker_ifspeed"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_pacemaker_ifspeed/"
description: "ocf_pacemaker_ifspeed – Network interface speed monitor"
---

<p>ocf_pacemaker_ifspeed – Network interface speed monitor</p> <h2>SYNOPSIS</h2>
<p>[OCF_RESKEY_name=string] [OCF_RESKEY_iface=string] [OCF_RESKEY_ip=string] [OCF_RESKEY_bridge_ports=string] [OCF_RESKEY_weight_base=integer] [OCF_RESKEY_dampen=integer] [OCF_RESKEY_debug=string]</p><p>ifspeed [start | stop | monitor | meta-data | validate-all | reload-agent]</p><h2>DESCRIPTION</h2>
<p>This agent's monitor action records the speed of a specified network interface as a node attribute. The attribute can be used in rules to prefer nodes based on network speeds. This agent can monitor physical interfaces, bonded interfaces, bridges, VLANs, or any combination thereof. For example: *) Bridge on top of one 10Gbps interface (eth2) and 802.3ad bonding (bond0) built on two 1Gbps interfaces (eth0 and eth1). *) Active-backup bonding built on top of one physical interface and one VLAN on another interface. For STP-enabled bridges, this agent tries to determine the network topology, and by default looks only on ports which are connected to an upstream switch. This can be overridden by 'bridge_ports' parameter. Active interfaces in this case are those in &quot;forwarding&quot; state. For balancing bonded interfaces, this agent uses 80% of the sum of the speeds of underlying &quot;up&quot; ports. For non-balancing bonded interfaces (&quot;active-backup&quot; and probably &quot;broadcast&quot;), only the speed of the currently active port is considered.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>OCF_RESKEY_name</b> = string [ifspeed]</p>
<p>Attribute name</p><p>Name of the node attribute to set</p> <p><b>OCF_RESKEY_iface</b> = string []</p>
<p>Network interface</p><p>If this is set, monitor this network interface. One of iface or ip must be set.</p> <p><b>OCF_RESKEY_ip</b> = string []</p>
<p>IPv4 or IPv6 address</p><p>If this is set instead of iface, monitor the interface that holds this IP address. The address may be specified in dotted-quad notation for IPv4 (for example, 192.168.1.1) or hexadecimal notation for IPv6 (for example, 2001:db8:DC28:0:0:FC57:D4C8:1FFF). One of iface or ip must be set.</p> <p><b>OCF_RESKEY_bridge_ports</b> = string [detect]</p>
<p>Bridge ports</p><p>If set and iface is a bridge, consider these bridge ports (by default, all ports which have designated_bridge=root_id)</p> <p><b>OCF_RESKEY_weight_base</b> = integer [1000]</p>
<p>Weight of 1Gbps</p><p>Relative weight of 1Gbps in interface speed. Can be used to tune how big attribute value will be.</p> <p><b>OCF_RESKEY_dampen</b> = integer [5]</p>
<p>Dampening interval</p><p>The time to wait (dampening) for further changes to occur.</p> <p><b>OCF_RESKEY_debug</b> = string [false]</p>
<p>Verbose logging</p><p>Log more verbosely.</p> <h2>AUTHOR</h2>
<p><b>Andrew Beekhof</b> &lt;andrew@beekhof.net&gt;</p>
<p>Author.</p>
