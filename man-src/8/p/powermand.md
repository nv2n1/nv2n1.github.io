---
title: "powermand(8)"
name: "powermand"
section: "8"
letter: "p"
url: "/docs/linux/man/8-powermand/"
description: "powermand – power control and monitoring daemon"
---

<p>powermand – power control and monitoring daemon</p> <h2>SYNOPSIS</h2>
<pre><code>powermand [-options]</code></pre><h2>DESCRIPTION</h2>
<p><b>powermand</b> provides power management in a data center or compute cluster environment.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-c, --conf filename</i></dt> 
<dd>Override the default location of the powerman configuration file <i>/etc/powerman/powerman.conf.</i></dd> 
<dt><i>-s, --stdio</i></dt> 
<dd>Talk to a client on stdin/stdout rather than listening for network connections. This is useful for testing new configurations, since the powerman client protocol is friendly to humans.</dd> 
<dt><i>-Y, --short-circuit-delay</i></dt> 
<dd>Ignore all device script delay statements. This is useful for testing with simulated devices, where the delays slow down testing for no benefit.</dd> 
<dt><i>-d, --debug mask</i></dt> 
<dd>Set mask for debugging output.</dd> 
<dt><i>-h, --help</i></dt> 
<dd>Provide a synopsis of the command options.</dd> 
<dt><i>-V, --version</i></dt> 
<dd>Display the powerman version number and exit.  </dd>
</dl> <h2>FILES</h2>
<p>/usr/sbin/powermand <br/> /etc/powerman/powerman.conf</p>
 <h2>ORIGIN</h2>
<p>PowerMan was originally developed by Andrew Uselton on LLNL's Linux clusters. This software is open source and distributed under the terms of the GNU GPL.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-powerman/">powerman</a></b>(1), <b><a href="/docs/linux/man/8-powermand/">powermand</a></b>(8), <b><a href="/docs/linux/man/8-httppower/">httppower</a></b>(8), <b><a href="/docs/linux/man/8-plmpower/">plmpower</a></b>(8), <b><a href="/docs/linux/man/8-vpcd/">vpcd</a></b>(8), <b><a href="/docs/linux/man/5-powerman-conf/">powerman.conf</a></b>(5), <b><a href="/docs/linux/man/5-powerman-dev/">powerman.dev</a></b>(5).</p>
<p><b>http://github.com/chaos/powerman</b></p>
