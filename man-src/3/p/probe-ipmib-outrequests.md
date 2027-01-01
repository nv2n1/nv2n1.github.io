---
title: "probe::ipmib.OutRequests(3)"
name: "probe-ipmib-outrequests"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-ipmib-outrequests/"
description: "probe::ipmib.OutRequests – Count a request to send a packet"
---

<p>probe::ipmib.OutRequests – Count a request to send a packet</p> <h2>SYNOPSIS</h2>
<pre><code>ipmib.OutRequests </code></pre><h2>VALUES</h2>
<p><i>skb</i></p>
<p>pointer to the struct sk_buff being acted on</p>
<p><i>op</i></p>
<p>value to be added to the counter (default value of 1)</p> <h2>DESCRIPTION</h2>
<p>The packet pointed to by <i>skb</i> is filtered by the function <b>ipmib_filter_key</b>. If the packet passes the filter is is counted in the global <i>OutRequests</i> (equivalent to SNMP's MIB IPSTATS_MIB_OUTREQUESTS)</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ipmib</i>(3stap)</p>
