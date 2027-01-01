---
title: "probe::linuxmib.DelayedACKs(3)"
name: "probe-linuxmib-delayedacks"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-linuxmib-delayedacks/"
description: "probe::linuxmib.DelayedACKs – Count of delayed acks"
---

<p>probe::linuxmib.DelayedACKs – Count of delayed acks</p> <h2>SYNOPSIS</h2>
<pre><code>linuxmib.DelayedACKs </code></pre><h2>VALUES</h2>
<p><i>sk</i></p>
<p>Pointer to the struct sock being acted on</p>
<p><i>op</i></p>
<p>Value to be added to the counter (default value of 1)</p> <h2>DESCRIPTION</h2>
<p>The packet pointed to by <i>skb</i> is filtered by the function <b>linuxmib_filter_key</b>. If the packet passes the filter is is counted in the global <i>DelayedACKs</i> (equivalent to SNMP's MIB LINUX_MIB_DELAYEDACKS)</p> <h2>SEE ALSO0</h2>
<p><i>tapset::linuxmib</i>(3stap)</p>
