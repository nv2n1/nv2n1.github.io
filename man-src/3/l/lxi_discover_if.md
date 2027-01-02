---
title: "lxi_discover_if(3)"
name: "lxi_discover_if"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lxi_discover_if/"
description: "lxi_discover_if – search for LXI devices on network via specified network interface"
---

<p>lxi_discover_if – search for LXI devices on network via specified network interface</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lxi.h&gt;
int lxi_discover_if(lxi_info_t *info, const char *ifname, int timeout, lxi_discover_t type);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lxi_discover_if()</b> function works exactly like <b>lxi_discover()</b> but adds an additional parameter <i>ifname</i> which specifies the name of the network interface to broadcast on when using the <i>DISCOVER_VXI11</i> discovery type. The <i>ifname</i> parameter is ignored for other discovery types.</p>

 <h2>SEE ALSO</h2>
<p><b>lxi_discover</b>(3)</p>
