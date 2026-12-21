---
title: "tc-ife(8)"
name: "tc-ife"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-ife/"
description: "IFE – encapsulate/decapsulate metadata"
---

<p>IFE – encapsulate/decapsulate metadata</p> <h2>SYNOPSIS</h2>
<p>tc ... action ife DIRECTION [ ACTION ] [ dst DMAC ] [ src SMAC ] [ type TYPE ] [ CONTROL ] [ index INDEX ]</p><p>DIRECTION := { decode | encode }</p><p>ACTION := { allow ATTR | use ATTR value }</p><p>ATTR := { mark | prio | tcindex }</p><p>CONTROL := { reclassify | use | pipe | drop | continue | ok | goto chain CHAIN_INDEX }</p><h2>DESCRIPTION</h2>
<p>The <b>ife</b> action allows for a sending side to encapsulate arbitrary metadata, which is then decapsulated by the receiving end. The sender runs in encoding mode and the receiver in decode mode. Both sender and receiver must specify the same ethertype. In the future, a registered ethertype may be available as a default.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>decode</b></dt> 
<dd>For the receiving side; decode the metadata if the packet matches.</dd> 
<dt><b>encode</b></dt> 
<dd>For the sending side. Encode the specified metadata if the packet matches.</dd> 
<dt><b>allow</b></dt> 
<dd>Encode direction only. Allows encoding specified metadata.</dd> 
<dt><b>use</b></dt> 
<dd>Encode direction only. Enforce static encoding of specified metadata.</dd> 
<dt><b>mark</b> [ </dt> 
<dd><i>u32_value</i> ] The value to set for the skb mark. The u32 value is required only when <b>use</b> is specified. If <b>mark</b> value is zero, it will not be encoded, instead &quot;overlimits&quot; statistics increment and <b>CONTROL</b> action is taken.</dd> 
<dt><b>prio</b> [ </dt> 
<dd><i>u32_value</i> ] The value to set for priority in the skb structure. The u32 value is required only when <b>use</b> is specified.</dd> 
<dt><b>tcindex</b> [</dt> 
<dd><i>u16_value</i> ] Value to set for the traffic control index in the skb structure. The u16 value is required only when <b>use</b> is specified.</dd> 
<dt><b>dmac</b><i> DMAC</i></dt> 
 
<dt><b>smac</b><i> SMAC</i></dt> 
<dd>Optional six byte destination or source MAC address to encode.</dd> 
<dt><b>type</b><i> TYPE</i></dt> 
<dd>Optional 16-bit ethertype to encode. If not specified value of 0xED3E will be used.</dd> 
<dt><b>CONTROL</b></dt> 
<dd>Action to take following an encode/decode.</dd> 
<dt><b>index</b><i> INDEX</i></dt> 
<dd>Assign a unique ID to this action instead of letting the kernel choose one automatically. <i>INDEX</i> is a 32bit unsigned integer greater than zero.</dd>
</dl> <h2>EXAMPLES</h2>
<p>On the receiving side, match packets with ethertype 0xdead and restart classification so that it will match ICMP on the next rule, at prio 3:</p> <pre># tc qdisc add dev eth0 handle ffff: ingress
# tc filter add dev eth0 parent ffff: prio 2 protocol 0xdead \
	u32 match u32 0 0 flowid 1:1 \
	action ife decode reclassify
# tc filter add dev eth0 parent ffff: prio 3 protocol ip \
	u32 match ip protocol 0xff flowid 1:1 \
	action continue
</pre> <p>Match with skb mark of 17:</p>
 <pre># tc filter add dev eth0 parent ffff: prio 4 protocol ip \
	handle 0x11 fw flowid 1:1 \
	action ok
</pre> <p>Configure the sending side to encode for the filters above. Use a destination IP address of 192.168.122.237/24, then tag with skb mark of decimal 17. Encode the packet with ethertype 0xdead, add skb-&gt;mark to allowed list of meta datum to send, and rewrite the destination MAC address to 02:15:15:15:15:15.</p>
 <pre># tc qdisc add dev eth0 root handle 1: prio
# tc filter add dev eth0 parent 1: protocol ip prio 10 u32 \
	match ip dst 192.168.122.237/24 \
	match ip protocol 1 0xff \
	flowid 1:2 \
	action skbedit mark 17 \
	action ife encode \
	type 0xDEAD \
	allow mark \
	dst 02:15:15:15:15:15
</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8), <b><a href="/docs/linux/man/8-tc-u32/">tc-u32</a></b>(8)</p>
