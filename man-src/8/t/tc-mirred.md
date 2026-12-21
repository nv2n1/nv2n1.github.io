---
title: "tc-mirred(8)"
name: "tc-mirred"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-mirred/"
description: "mirred – mirror/redirect action"
---

<p>mirred – mirror/redirect action</p> <h2>SYNOPSIS</h2>
<p>tc ... action mirred DIRECTION ACTION [ index INDEX ] TARGET</p><p>DIRECTION := { ingress | egress }</p><p>TARGET := { DEV | BLOCK }</p><p>DEV := dev DEVICENAME</p><p>BLOCK := blockid BLOCKID</p><p>ACTION := { mirror | redirect }</p><h2>DESCRIPTION</h2>
<p>The <b>mirred</b> action allows packet mirroring (copying) or redirecting (stealing) the packet it receives. Mirroring is what is sometimes referred to as Switch Port Analyzer (SPAN) and is commonly used to analyze and/or debug flows. When mirroring to a tc block, the packet will be mirrored to all the ports in the block with exception of the port where the packet ingressed, if that port is part of the tc block. Redirecting is similar to mirroring except that the behaviour is to mirror to the first N - 1 ports in the block and redirect to the last one (note that the port in which the packet arrived is not going to be mirrored or redirected to).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>ingress</b></dt> 
 
<dt><b>egress</b></dt> 
<dd>Specify the direction in which the packet shall appear on the destination interface.</dd> 
<dt><b>mirror</b></dt> 
 
<dt><b>redirect</b></dt> 
<dd>Define whether the packet should be copied (<b>mirror</b>) or moved (<b>redirect</b>) to the destination interface or block.</dd> 
<dt><b>index</b><i> INDEX</i></dt> 
<dd>Assign a unique ID to this action instead of letting the kernel choose one automatically. <i>INDEX</i> is a 32bit unsigned integer greater than zero.</dd> 
<dt><b>dev</b><i> DEVICENAME</i></dt> 
<dd>Specify the network interface to redirect or mirror to.</dd> 
<dt><b>blockid</b><i> BLOCKID</i></dt> 
<dd>Specify the tc block to redirect or mirror to.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Limit ingress bandwidth on eth0 to 1mbit/s, redirect exceeding traffic to lo for debugging purposes:</p>
 <pre># tc qdisc add dev eth0 handle ffff: clsact
# tc filter add dev eth0 ingress u32 \
	match u32 0 0 \
	action police rate 1mbit burst 100k conform-exceed pipe \
	action mirred egress redirect dev lo
</pre> <p>Mirror all incoming ICMP packets on eth0 to a dummy interface for examination with e.g. tcpdump:</p>
 <pre># ip link add dummy0 type dummy
# ip link set dummy0 up
# tc qdisc add dev eth0 handle ffff: clsact
# tc filter add dev eth0 ingress protocol ip \
	u32 match ip protocol 1 0xff \
	action mirred egress mirror dev dummy0
</pre> <p>Using an <b>ifb</b> interface, it is possible to send ingress traffic through an instance of <b>sfq</b>:</p>
 <pre># modprobe ifb
# ip link set ifb0 up
# tc qdisc add dev ifb0 root sfq
# tc qdisc add dev eth0 handle ffff: clsact
# tc filter add dev eth0 ingress u32 \
	match u32 0 0 \
	action mirred egress redirect dev ifb0
</pre>  <h2>LIMITATIONS</h2>
<p>The kernel restricts nesting to four levels to avoid the chance of nesting loops.</p>
<p>Do not redirect for one IFB device to another. IFB is a very specialized case of packet redirecting device. Redirecting from ifbX-&gt;ifbY will cause all packets to be dropped.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8), <b><a href="/docs/linux/man/8-tc-u32/">tc-u32</a></b>(8)</p>
