---
title: "probe::tcpmib.InSegs(3)"
name: "probe-tcpmib-insegs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-tcpmib-insegs/"
description: "probe::tcpmib.InSegs – Count an incoming tcp segment"
---

<p>probe::tcpmib.InSegs – Count an incoming tcp segment</p> <h2>SYNOPSIS</h2>
<pre><code>tcpmib.InSegs </code></pre><h2>VALUES</h2>
<p><i>sk</i></p>
<p>pointer to the struct sock being acted on</p>
<p><i>op</i></p>
<p>value to be added to the counter (default value of 1)</p> <h2>DESCRIPTION</h2>
<p>The packet pointed to by <i>skb</i> is filtered by the function <b>tcpmib_filter_key</b> (or <b>ipmib_filter_key</b> for tcp v4). If the packet passes the filter is is counted in the global <i>InSegs</i> (equivalent to SNMP's MIB TCP_MIB_INSEGS)</p> <h2>SEE ALSO0</h2>
<p><i>tapset::tcpmib</i>(3stap)</p>
