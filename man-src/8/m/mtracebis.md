---
title: "mtracebis(8)"
name: "mtracebis"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mtracebis/"
description: "mtracebis – a multicast trace client"
---

<p>mtracebis – a multicast trace client</p> <h2>SYNOPSIS</h2>
<p>mtracebis [-h] [-v]</p><p>mtracebis &lt;multicast source&gt; [&lt;multicast group&gt;]</p><h2>DESCRIPTION</h2>
<p>mtracebis is a program for initiating multicast traceroute, or &quot;mtrace&quot;, queries.</p>
<p>It can initiate two types of mtrace queries: weak and group.</p>
<p>Weak tests whether the interfaces towards the source are multicast enabled and is initiated by supplying only the multicast source address.</p>
<p>Group tests whether there is multicast routing protocol state for particular multicast group and is initiated by supplying mutlicast source and group.</p>
<p>The first query sent is a full query, capable of crossing the network all the way to the source. If this fails, hop-by-hop queries are initiated.</p>
<p>Hop-by-hop queries start by requesting only a response from the nearest router. Following that, next query is extended to the next two routers, and so on... until a set of routers is tested for connectivity.</p> <h2>FILES</h2> <dl> 
<dt><b>/usr/lib/frr/mtracebis</b></dt> 
<dd>The default location of the mtracebis binary.</dd>
</dl><h2>WARNING</h2>
<p>This man page is intended to be a quick reference for command line options. The definitive document is the info file frr latest or the documentation available on the project website at &lt;https://frrouting.org/&gt;.</p> <h2>DIAGNOSTICS</h2>
<p>The daemon may log to standard output, to a VTY, to a log file, or through syslog to the system logs. FRR supports many debugging options, see the Info file, web docs or source for details.</p> <h2>SEE ALSO</h2>
<p>frr-zebra(8), <a href="/docs/linux/man/1-vtysh/">vtysh</a>(1), frr-ripd(8), frr-ripngd(8), frr-ospfd(8), frr-ospf6d(8), frr-bgpd(8), frr-isisd(8), frr-babeld(8), frr-nhrpd(8), frr-pimd(8), frr-pbrd(8), frr-ldpd(8), frr-eigrpd(8), frr-staticd(8), frr-fabricd(8), frr-vrrpd(8), mtracebis(8) &lt;https://frrouting.org/&gt;</p> <h2>BUGS</h2>
<p>FRR eats bugs for breakfast. If you have food for the maintainers, please email &lt;&lt;dev@lists.frrouting.org&gt;&gt;.</p> <h2>AUTHORS</h2>
<p>Mladen Sablic</p> <h2>Copyright</h2>
<p>2017, FRR</p>
