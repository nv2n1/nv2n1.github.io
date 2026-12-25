---
title: "ipsec-setup(8)"
name: "ipsec-setup"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipsec-setup/"
description: "ipsec-setup – wrapper routine to the Libreswan init system"
---

<p>ipsec-setup – wrapper routine to the Libreswan init system</p> <h2>DESCRIPTION</h2>
<p><b>setup</b> is called (via <b>ipsec setup</b>) by the system administrator to perform init system related tasks to Libreswan, such as start, stop, status, reload, etc for the Internet Keying Exchange (IKE) daemon pluto. It is available for backwards compatibility with Openswan and FreeS/WAN.</p> <h2>SUPPORTED INIT SYSTEMS</h2>
<p>Currently, the classic initscripts (sysv) and systemd are supported. Support for upstart will be added soon.</p> <h2>SEE ALSO</h2>
<p><b>systemd</b>(8), <b>systemd.service</b>(5), <b><a href="/docs/linux/man/8-ipsec/">ipsec</a></b>(8), <b><a href="/docs/linux/man/8-ipsec-_plutorun/">ipsec-_plutorun</a></b>(8) .</p> <h2>HISTORY</h2>
<p>Man page written for the Linux FreeS/WAN project by Michael Richardson. Original program by Henry Spencer. Updated to <b>https://libreswan.org/</b>&gt; by Paul Wouters</p> <h2>AUTHOR</h2>
<p>Paul Wouters</p>
