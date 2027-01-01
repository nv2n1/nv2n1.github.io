---
title: "ax25rtd(8)"
name: "ax25rtd"
section: "8"
letter: "a"
url: "/docs/linux/man/8-ax25rtd/"
description: "ax25rtd – AX.25 routing daemon"
---

<p>ax25rtd – AX.25 routing daemon</p> <h2>SYNOPSIS</h2>
<pre><code>ax25rtd</code></pre><h2>DESCRIPTION</h2>
<p><b>ax25rtd</b> is a daemon that:</p>
<p>- emulates the ceased &quot;autorouter&quot; of Linux Kernel AX.25 <br/> - sets up ARP entries automagically <br/> - may adjust IP routes and encapsulation mode <br/> (although I really do not recommend to use this feature...)</p>
<p>The &quot;autorouter&quot; is not really an autorouter. It just listens to the AX.25 traffic on your ports and uses this information to setup AX.25 routes. This can be turned on or off by altering the configuration file /etc/ax25/ax25rtd.conf.</p>
<p>Ax25rtd provides a socket /var/ax25/ax25rtd/control which is used for runtime maintenance through <b>ax25rtctl</b> or to set up new routes by other daemons (a Flexnet router, perhaps?)</p>
<p>On startup ax25rtd reads the configuration file and afterwards preloads the caches from the files /var/ax25/ax25rtd/ax25_route and /var/ax25/ax25rtd/ip_route. On SIGTERM or <b>ax25rtctl --save</b> it saves the caches to those files.</p> <h2>FILES</h2>
<p>/etc/ax25/ax25rtd.conf <br/> /var/ax25/ax25rtd/ax25_route <br/> /var/ax25/ax25rtd/control <br/> /etc/iproute/rt_tables <br/> /etc/iproute2/rt_protos</p> <h2>SEE ALSO</h2>
<p><b>ax25rtd.conf</b>(5), <b>ax25rtctl</b>(8).</p> <h2>AUTHORS</h2>
<pre>Joerg Reuter &lt;jreuter@poboxes.com&gt;
Klaus Kudielka OE1KIB</pre>
