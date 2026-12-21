---
title: "tc-mpls(8)"
name: "tc-mpls"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-mpls/"
description: "mpls – mpls manipulation module"
---

<p>mpls – mpls manipulation module</p> <h2>SYNOPSIS</h2>
<p>tc ... action mpls { POP | PUSH | MODIFY | dec_ttl } [ CONTROL ]</p><p>POP := pop protocol MPLS_PROTO</p><p>PUSH := { push | mac_push } [ protocol MPLS_PROTO ] [ tc MPLS_TC ] [ ttl MPLS_TTL ] [ bos MPLS_BOS ] label MPLS_LABEL</p><p>MODIFY := modify [ label MPLS_LABEL ] [ tc MPLS_TC ] [ ttl MPLS_TTL ]</p><p>CONTROL := { reclassify | pipe | drop | continue | pass | goto chain CHAIN_INDEX }</p><h2>DESCRIPTION</h2>
<p>The <b>mpls</b> action performs mpls encapsulation or decapsulation on a packet, reflected by the operation modes <i>POP</i>, <i>PUSH</i>, <i>MODIFY</i> and <i>DEC_TTL</i>. The <i>POP</i> mode requires the ethertype of the header that follows the MPLS header (e.g. IPv4 or another MPLS). It will remove the outer MPLS header and replace the ethertype in the MAC header with that passed. The <i>PUSH</i> and <i>MODIFY</i> modes update the current MPLS header information or add a new header. <i>PUSH</i> requires at least an <i>MPLS_LABEL</i>. <i>DEC_TTL</i> requires no arguments and simply subtracts 1 from the MPLS header TTL field.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>pop</b></dt> 
<dd>Decapsulation mode. Requires the protocol of the next header.</dd> 
<dt><b>push</b></dt> 
<dd>Encapsulation mode. Adds the MPLS header between the MAC and the network headers. Requires at least the <b>label</b> option.</dd> 
<dt><b>mac_push</b></dt> 
<dd>Encapsulation mode. Adds the MPLS header before the MAC header. Requires at least the <b>label</b> option.</dd> 
<dt><b>modify</b></dt> 
<dd>Replace mode. Existing MPLS tag is replaced. <b>label</b>, <b>tc</b>, and <b>ttl</b> are all optional.</dd> 
<dt><b>dec_ttl</b></dt> 
<dd>Decrement the TTL field on the outer most MPLS header.</dd> 
<dt><b>label</b><i> MPLS_LABEL</i></dt> 
<dd>Specify the MPLS LABEL for the outer MPLS header. <i>MPLS_LABEL</i> is an unsigned 20bit integer, the format is detected automatically (e.g. prefix with '<b>0x</b>' for hexadecimal interpretation, etc.).</dd> 
<dt><b>protocol</b><i> MPLS_PROTO</i></dt> 
<dd>Choose the protocol to use. For push actions this must be <b>mpls_uc</b> or <b>mpls_mc</b> (<b>mpls_uc</b> is the default). For pop actions it should be the protocol of the next header. This option cannot be used with modify.</dd> 
<dt><b>tc</b><i> MPLS_TC</i></dt> 
<dd>Choose the TC value for the outer MPLS header. Decimal number in range of 0-7. Defaults to 0.</dd> 
<dt><b>ttl</b><i> MPLS_TTL</i></dt> 
<dd>Choose the TTL value for the outer MPLS header. Number in range of 0-255. A non-zero default value will be selected if this is not explicitly set.</dd> 
<dt><b>bos</b><i> MPLS_BOS</i></dt> 
<dd>Manually configure the bottom of stack bit for an MPLS header push. The default is for TC to automatically set (or unset) the bit based on the next header of the packet.</dd> 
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
<p>The following example encapsulates incoming IP packets on eth0 into MPLS with a label 123 and sends them out eth1:</p>
 <pre>#tc qdisc add dev eth0 handle ffff: ingress
#tc filter add dev eth0 protocol ip parent ffff: flower \
	action mpls push protocol mpls_uc label 123  \
	action mirred egress redirect dev eth1
</pre> <p>In this example, incoming MPLS unicast packets on eth0 are decapsulated and redirected to eth1:</p>
 <pre>#tc qdisc add dev eth0 handle ffff: ingress
#tc filter add dev eth0 protocol mpls_uc parent ffff: flower \
	action mpls pop protocol ipv4  \
	action mirred egress redirect dev eth1
</pre> <p>Here is another example, where incoming Ethernet frames are encapsulated into MPLS with label 123 and TTL 64. Then, an outer Ethernet header is added and the resulting frame is finally sent on eth1:</p>
 <pre>#tc qdisc add dev eth0 ingress
#tc filter add dev eth0 ingress matchall \
	action mpls mac_push label 123 ttl 64 \
	action vlan push_eth \
		dst_mac 02:00:00:00:00:02 \
		src_mac 02:00:00:00:00:01 \
	action mirred egress redirect dev eth1
</pre> <p>The following example assumes that incoming MPLS packets with label 123 transport Ethernet frames. The outer Ethernet and the MPLS headers are stripped, then the inner Ethernet frame is sent on eth1:</p>
 <pre>#tc qdisc add dev eth0 ingress
#tc filter add dev eth0 ingress protocol mpls_uc \
	flower mpls_label 123 mpls_bos 1 \
	action vlan pop_eth \
	action mpls pop protocol teb \
	action mirred egress redirect dev eth1
</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8), <b><a href="/docs/linux/man/8-tc-mirred/">tc-mirred</a></b>(8), <b><a href="/docs/linux/man/8-tc-vlan/">tc-vlan</a></b>(8)</p>
