---
title: "dummynet(4)"
name: "dummynet"
section: "4"
letter: "d"
url: "/docs/linux/man/4-dummynet/"
description: "dummynet – traffic shaper, bandwidth manager and delay emulator"
---

<p><code>dummynet</code> – traffic shaper, bandwidth manager and delay emulator</p> <h2>DESCRIPTION</h2>
<p>The <code>dummynet</code> system facility permits the control of traffic going through the various network interfaces, by applying bandwidth and queue size limitations, implementing different scheduling and queue management policies, and emulating delays and losses.</p>
<p>The user interface for <code>dummynet</code> is implemented by the ipfw(8) utility, so please refer to the ipfw(8) manpage for a complete description of the <code>dummynet</code> capabilities and how to use it.</p> <h3>Kernel Options</h3>
<p>The following options in the kernel configuration file are related to <code>dummynet</code> operation:</p>
 <dl> 
<dt><code>IPFIREWALL</code></dt> 
<dd>enable ipfirewall (required for <code>dummynet</code>)</dd> 
<dt><code>IPFIREWALL_VERBOSE</code></dt> 
<dd>enable firewall output</dd> 
<dt><code>IPFIREWALL_VERBOSE_LIMIT</code></dt> 
<dd>limit firewall output</dd> 
<dt><code>DUMMYNET</code></dt> 
<dd>enable <code>dummynet</code> operation</dd> 
<dt><code>HZ</code></dt> 
<dd>set the timer granularity</dd>
</dl> <p>Generally, the following options are required:</p> <pre>options IPFIREWALL
options DUMMYNET
options HZ=1000		# strongly recommended</pre> <p>Additionally, one may want to increase the number of mbuf clusters (used to store network packets) according to the sum of the bandwidth-delay products and queue sizes of all configured pipes.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2), if_bridge(4), ip(4), ipfw(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>dummynet</code> facility was initially implemented as a testing tool for TCP congestion control by Luigi Rizzo &lt;<a href="mailto:luigi@iet.unipi.it">luigi@iet.unipi.it</a>&gt;, as described on ACM Computer Communication Review, Jan.97 issue. Later it has been modified to work at the IP and bridging levels, integrated with the ipfw(4) packet filter, and extended to support multiple queueing and scheduling policies.</p>
