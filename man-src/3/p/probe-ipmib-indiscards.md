---
title: "probe::ipmib.InDiscards(3)"
name: "probe-ipmib-indiscards"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-ipmib-indiscards/"
description: "probe::ipmib.InDiscards – Count discarded inbound packets"
---

<p>probe::ipmib.InDiscards – Count discarded inbound packets</p> <h2>SYNOPSIS</h2>
<pre><code>ipmib.InDiscards </code></pre><h2>VALUES</h2>
<p><i>op</i></p>
<p>value to be added to the counter (default value of 1)</p>
<p><i>skb</i></p>
<p>pointer to the struct sk_buff being acted on</p> <h2>DESCRIPTION</h2>
<p>The packet pointed to by <i>skb</i> is filtered by the function <b>ipmib_filter_key</b>. If the packet passes the filter is is counted in the global <i>InDiscards</i> (equivalent to SNMP's MIB STATS_MIB_INDISCARDS)</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ipmib</i>(3stap)</p>
