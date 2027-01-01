---
title: "probe::ipmib.FragFails(3)"
name: "probe-ipmib-fragfails"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-ipmib-fragfails/"
description: "probe::ipmib.FragFails – Count datagram fragmented unsuccessfully"
---

<p>probe::ipmib.FragFails – Count datagram fragmented unsuccessfully</p> <h2>SYNOPSIS</h2>
<pre><code>ipmib.FragFails </code></pre><h2>VALUES</h2>
<p><i>op</i></p>
<p>Value to be added to the counter (default value of 1)</p>
<p><i>skb</i></p>
<p>pointer to the struct sk_buff being acted on</p> <h2>DESCRIPTION</h2>
<p>The packet pointed to by <i>skb</i> is filtered by the function <b>ipmib_filter_key</b>. If the packet passes the filter is is counted in the global <i>FragFails</i> (equivalent to SNMP's MIB IPSTATS_MIB_FRAGFAILS)</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ipmib</i>(3stap)</p>
