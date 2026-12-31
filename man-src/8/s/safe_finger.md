---
title: "safe_finger(8)"
name: "safe_finger"
section: "8"
letter: "s"
url: "/docs/linux/man/8-safe_finger/"
description: "safe_finger – finger client wrapper that protects against nasty stuff from finger servers"
---

<p>safe_finger – finger client wrapper that protects against nasty stuff from finger servers</p> <h2>SYNOPSIS</h2>
<pre><code>safe_finger [finger_options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>safe_finger</b> command protects against nasty stuff from finger servers. Use this program for automatic reverse finger probes from the <b>tcp_wrapper</b> <b>(tcpd)</b> , not the raw finger command. The <b>safe_finger</b> command makes sure that the finger client is not run with root privileges. It also runs the finger client with a defined PATH environment. <b>safe_finger</b> will also protect you from problems caused by the output of some finger servers. The problem: some programs may react to stuff in the first column. Other programs may get upset by thrash anywhere on a line. File systems may fill up as the finger server keeps sending data. Text editors may bomb out on extremely long lines. The finger server may take forever because it is somehow wedged. <b>safe_finger</b> takes care of all this badness.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-hosts_access/">hosts_access</a></b>(5), <b><a href="/docs/linux/man/5-hosts_options/">hosts_options</a></b>(5), <b><a href="/docs/linux/man/8-tcpd/">tcpd</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Wietse Venema, Eindhoven University of Technology, The Netherlands.</p>
