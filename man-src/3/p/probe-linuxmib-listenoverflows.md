---
title: "probe::linuxmib.ListenOverflows(3)"
name: "probe-linuxmib-listenoverflows"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-linuxmib-listenoverflows/"
description: "probe::linuxmib.ListenOverflows – Count of times a listen queue overflowed"
---

<p>probe::linuxmib.ListenOverflows – Count of times a listen queue overflowed</p> <h2>SYNOPSIS</h2>
<pre><code>linuxmib.ListenOverflows </code></pre><h2>VALUES</h2>
<p><i>op</i></p>
<p>Value to be added to the counter (default value of 1)</p>
<p><i>sk</i></p>
<p>Pointer to the struct sock being acted on</p> <h2>DESCRIPTION</h2>
<p>The packet pointed to by <i>skb</i> is filtered by the function <b>linuxmib_filter_key</b>. If the packet passes the filter is is counted in the global <i>ListenOverflows</i> (equivalent to SNMP's MIB LINUX_MIB_LISTENOVERFLOWS)</p> <h2>SEE ALSO0</h2>
<p><i>tapset::linuxmib</i>(3stap)</p>
