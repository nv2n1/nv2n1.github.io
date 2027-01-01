---
title: "rip98d.conf(5)"
name: "rip98d-conf"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rip98d-conf/"
description: "rip98d.conf – control RIP98 routing messages."
---

<p>rip98d.conf – control RIP98 routing messages.</p> <h2>DESCRIPTION</h2>
<p><b>Rip98d.conf</b> controls the transmission of RIP98 routing messages. RIP98 is not a broadcast protocol but instead is transmitted individually to each other known RIP98 capable system. The list of these systems is kept in the RIP98 configuration file as a list of host names or IP numbers that are to be transmitted to, and messages received from.</p> <h2>FILES</h2>
<p>/etc/ax25/rip98d.conf</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-arp/">arp</a></b>(8), <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8), <b><a href="/docs/linux/man/8-rip98d/">rip98d</a></b>(8), <b><a href="/docs/linux/man/8-route/">route</a></b>(8).</p>
