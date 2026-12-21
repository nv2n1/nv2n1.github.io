---
title: "tc-vlan(8)"
name: "tc-vlan"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-vlan/"
description: "vlan – vlan manipulation module"
---

<p>vlan – vlan manipulation module</p> <h2>SYNOPSIS</h2>
<p>tc ... action vlan { pop | pop_eth | PUSH | MODIFY | PUSH_ETH } [ CONTROL ]</p><p>PUSH := push [ protocol VLANPROTO ] [ priority VLANPRIO ] id VLANID</p><p>MODIFY := modify [ protocol VLANPROTO ] [ priority VLANPRIO ] id VLANID</p><p>PUSH_ETH := push_eth dst_mac LLADDR src_mac LLADDR</p><p>CONTROL := { reclassify | pipe | drop | continue | pass | goto chain CHAIN_INDEX }</p><h2>DESCRIPTION</h2>
<p>The <b>vlan</b> action allows one to perform 802.1Q en- or decapsulation on a packet, reflected by the operation modes <i>POP</i>, <i>PUSH</i> and <i>MODIFY</i>. The <i>POP</i> mode is simple, as no further information is required to just drop the outer-most VLAN encapsulation. The <i>PUSH</i> and <i>MODIFY</i> modes require at least a <i>VLANID</i> and allow one to optionally choose the <i>VLANPROTO</i> to use.</p>
<p>The <b>vlan</b> action can also be used to add or remove the base Ethernet header. The <b>pop_eth</b> mode, which takes no argument, is used to remove the base Ethernet header. All existing VLANs must have been previously dropped. The opposite operation, adding a base Ethernet header, is done with the <b>push_eth</b> mode. In that case, the packet must have no MAC header (stacking MAC headers is not permitted). This mode is mostly useful when a previous action has encapsulated the whole original frame behind a network header and one needs to prepend an Ethernet header before forwarding the resulting packet.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>pop</b></dt> 
<dd>Decapsulation mode, no further arguments allowed.</dd> 
<dt><b>push</b></dt> 
<dd>Encapsulation mode. Requires at least <b>id</b> option.</dd> 
<dt><b>modify</b></dt> 
<dd>Replace mode. Existing 802.1Q tag is replaced. Requires at least <b>id</b> option.</dd> 
<dt><b>pop_eth</b></dt> 
<dd>Ethernet header decapsulation mode. Only works on a plain Ethernet header: VLANs, if any, must be removed first.</dd> 
<dt><b>push_eth</b></dt> 
<dd>Ethernet header encapsulation mode. The Ethertype is automatically set using the network header type. Chaining Ethernet headers is not allowed: the packet must have no MAC header when using this mode. Requires the <b>dst_mac </b>and<b> src_mac </b>options.</dd> 
<dt><b>id</b><i> VLANID</i></dt> 
<dd>Specify the VLAN ID to encapsulate into. <i>VLANID</i> is an unsigned 16bit integer, the format is detected automatically (e.g. prefix with '<b>0x</b>' for hexadecimal interpretation, etc.).</dd> 
<dt><b>protocol</b><i> VLANPROTO</i></dt> 
<dd>Choose the VLAN protocol to use. At the time of writing, the kernel accepts only <b>802.1Q</b> or <b>802.1ad</b>.</dd> 
<dt><b>priority</b><i> VLANPRIO</i></dt> 
<dd>Choose the VLAN priority to use. Decimal number in range of 0-7.</dd> 
<dt><b>dst_mac</b><i> LLADDR</i></dt> 
<dd>Choose the destination MAC address to use.</dd> 
<dt><b>src_mac</b><i> LLADDR</i></dt> 
<dd>Choose the source MAC address to use.</dd> 
<dt><i>CONTROL</i></dt> 
<dd>How to continue after executing this action.</dd>
</dl> <dl> 
<dt><b>reclassify</b></dt> 
<dd>Restarts classification by jumping back to the first filter attached to this action's parent.</dd> 
<dt><b>pipe</b></dt> 
<dd>Continue with the next action, this is the default.</dd> 
<dt><b>drop</b></dt> 
<dd>Packet will be dropped without running further actions.</dd> 
<dt><b>continue</b></dt> 
<dd>Continue classification with next filter in line.</dd> 
<dt><b>pass</b></dt> 
<dd>Return to calling qdisc for packet processing. This ends the classification process.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example encapsulates incoming ICMP packets on eth0 from 10.0.0.2 into VLAN ID 123:</p>
 <pre>#tc qdisc add dev eth0 handle ffff: ingress
#tc filter add dev eth0 parent ffff: pref 11 protocol ip \
	u32 match ip protocol 1 0xff flowid 1:1 \
	    match ip src 10.0.0.2 flowid 1:1 \
	action vlan push id 123
</pre> <p>Here is an example of the <b>pop</b> function: Incoming VLAN packets on eth0 are decapsulated and the classification process then restarted for the plain packet:</p>
 <pre>#tc qdisc add dev eth0 handle ffff: ingress
#tc filter add dev $ETH parent ffff: pref 1 protocol 802.1Q \
	u32 match u32 0 0 flowid 1:1 \
	action vlan pop reclassify
</pre> <p>For an example of the <b>pop_eth</b> and <b>push_eth</b> modes, see <b><a href="/docs/linux/man/8-tc-mpls/">tc-mpls</a></b>(8).</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8), <b><a href="/docs/linux/man/8-tc-mpls/">tc-mpls</a></b>(8)</p>
