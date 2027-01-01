---
title: "probe::tcpmib.ActiveOpens(3)"
name: "probe-tcpmib-activeopens"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-tcpmib-activeopens/"
description: "probe::tcpmib.ActiveOpens – Count an active opening of a socket"
---

<p>probe::tcpmib.ActiveOpens – Count an active opening of a socket</p> <h2>SYNOPSIS</h2>
<pre><code>tcpmib.ActiveOpens </code></pre><h2>VALUES</h2>
<p><i>sk</i></p>
<p>pointer to the struct sock being acted on</p>
<p><i>op</i></p>
<p>value to be added to the counter (default value of 1)</p> <h2>DESCRIPTION</h2>
<p>The packet pointed to by <i>skb</i> is filtered by the function <b>tcpmib_filter_key</b>. If the packet passes the filter is is counted in the global <i>ActiveOpens</i> (equivalent to SNMP's MIB TCP_MIB_ACTIVEOPENS)</p> <h2>SEE ALSO0</h2>
<p><i>tapset::tcpmib</i>(3stap)</p>
