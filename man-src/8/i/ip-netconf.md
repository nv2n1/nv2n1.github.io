---
title: "ip-netconf(8)"
name: "ip-netconf"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ip-netconf/"
description: "ip-netconf – network configuration monitoring"
---

<p>ip-netconf – network configuration monitoring</p> <h2>SYNOPSIS</h2>
<pre><code>ip  [ ip-OPTIONS ] netconf show [ dev
    NAME ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ip netconf</b> utility can monitor IPv4 and IPv6 parameters (see <b>/proc/sys/net/ipv[4|6]/conf/[all|DEV]/</b>) like forwarding, rp_filter, proxy_neigh, ignore_routes_with_linkdown or mc_forwarding status.</p>
<p>If no interface is specified, the entry <b>all</b> is displayed.</p>
 <h3>ip netconf show - display network parameters</h3>
<dl> 
<dt><b>dev</b><i> NAME</i></dt> 
<dd>the name of the device to display network parameters for.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>Original Manpage by Nicolas Dichtel &lt;nicolas.dichtel@6wind.com&gt;</p>
