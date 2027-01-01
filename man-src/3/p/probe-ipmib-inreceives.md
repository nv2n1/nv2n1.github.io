---
title: "probe::ipmib.InReceives(3)"
name: "probe-ipmib-inreceives"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-ipmib-inreceives/"
description: "probe::ipmib.InReceives – Count an arriving packet"
---

<p>probe::ipmib.InReceives – Count an arriving packet</p> <h2>SYNOPSIS</h2>
<pre><code>ipmib.InReceives </code></pre><h2>VALUES</h2>
<p><i>op</i></p>
<p>value to be added to the counter (default value of 1)</p>
<p><i>skb</i></p>
<p>pointer to the struct sk_buff being acted on</p> <h2>DESCRIPTION</h2>
<p>The packet pointed to by <i>skb</i> is filtered by the function <b>ipmib_filter_key</b>. If the packet passes the filter is is counted in the global <i>InReceives</i> (equivalent to SNMP's MIB IPSTATS_MIB_INRECEIVES)</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ipmib</i>(3stap)</p>
