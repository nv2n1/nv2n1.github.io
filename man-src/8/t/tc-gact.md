---
title: "tc-gact(8)"
name: "tc-gact"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-gact/"
description: "gact – generic action"
---

<p>gact – generic action</p> <h2>SYNOPSIS</h2>
<p>tc ... action gact CONTROL [ RAND ] [ INDEX ] CONTROL := { reclassify | drop | continue | pass | pipe | goto chain CHAIN_INDEX | jump JUMP_COUNT }</p><p>RAND := random RANDTYPE CONTROL VAL RANDTYPE := { netrand | determ } VAL := number not exceeding 10000 JUMP_COUNT := absolute jump from start of action list INDEX := index value used</p><h2>DESCRIPTION</h2>
<p>The <b>gact</b> action allows reclassify, dropping, passing, or accepting packets. At the moment there are only two algorithms. One is deterministic and the other uses internal kernel netrand.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>random</b><i> RANDTYPE CONTROL VAL</i></dt> 
<dd>The probability of taking the action expressed in terms of 1 out of <i>VAL</i> packets.  </dd> 
<dt><i>CONTROL</i></dt> 
<dd>Indicate how <b>tc</b> should proceed if the packet matches. For a description of the possible <i>CONTROL</i> values, see <b><a href="/docs/linux/man/8-tc-actions/">tc-actions</a></b>(8).  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Apply a rule on ingress to drop packets from a given source address.</p> <pre># tc filter add dev eth0 parent ffff: protocol ip prio 6 u32 match ip src 10.0.0.9/32 flowid 1:16 action drop
</pre> <p>Allow 1 out 10 packets from source randomly using the netrand generator</p> <pre># tc filter add dev eth0 parent ffff: protocol ip prio 6 u32 match ip src 10.0.0.9/32 flowid 1:16 action drop random netrand ok 10
</pre> <p>Deterministically accept every second packet</p> <pre># tc filter add dev eth0 parent ffff: protocol ip prio 6 u32 match ip src 10.0.0.9/32 flowid 1:16 action drop random determ ok 2
</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8), <b><a href="/docs/linux/man/8-tc-actions/">tc-actions</a></b>(8), <b><a href="/docs/linux/man/8-tc-u32/">tc-u32</a></b>(8)</p>
