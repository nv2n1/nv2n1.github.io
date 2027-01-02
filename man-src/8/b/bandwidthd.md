---
title: "bandwidthd(8)"
name: "bandwidthd"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bandwidthd/"
description: "bandwidthd – Tracks usage of TCP/IP and builds html files with graphs."
---

<p>bandwidthd – Tracks usage of TCP/IP and builds html files with graphs.</p> <h2>DESCRIPTION</h2>
<p>BandwidthD tracks usage of TCP/IP network subnets and builds html files with graphs to display utilization. Charts are built by individual IPs, and display utilization over 2 day, 8 day, 40 day, and 400 day periods. Furthermore, each ip address's utilization can be logged out at intervals of 2.5 minutes, 10 minutes, 1 hour or 12 hours in cdf format. HTTP, TCP, UDP, ICMP, VPN, and P2P traffic are color coded.</p>
<p>The configuration file &quot;bandwidthd.conf&quot; is described in it's own manual page.</p> <h2>FILES</h2>
<pre>/usr/sbin/bandwidthd			- daemon binary.
/etc/init.d/bandwidthd			- startscript.
/etc/bandwidthd/bandwidthd.conf	- configuration file.
/var/run/bandwidthd.pid			- main process id file.
/var/lib/bandwidthd/			- log directory.
/var/lib/bandwidtd/htdocs/		- html and graphs output directory.</pre> <h2>SEE ALSO</h2>
<p>bandwidthd.conf(5)</p>
<p>Furter information available at the website: <br/> <i>http://bandwidthd.sourceforge.net</i></p> <h2>AUTHOR</h2>
<p>This manual page was written by Andreas Henriksson &lt;andreas@fatal.se&gt;, for the Debian GNU/Linux system.</p>
