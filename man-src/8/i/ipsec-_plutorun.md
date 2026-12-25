---
title: "ipsec-_plutorun(8)"
name: "ipsec-_plutorun"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipsec-_plutorun/"
description: "ipsec-_plutorun – internal script to (re)start pluto on old SYSV initscript systems"
---

<p>ipsec-_plutorun – internal script to (re)start pluto on old SYSV initscript systems</p> <h2>DESCRIPTION</h2>
<p><b>_plutorun</b> is called by the <b>ipsec</b> initscript to configure and bring up <i>pluto(8).</i> It invokes pluto, and watches to makes sure that pluto is restarted if it fails, as the SYSV initscripts do not provide a restart facility. When other init systems are used, such as systemd or upstart, _plutorun is not used.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ipsec/">ipsec</a></b>(8), <b>ipsec-setup</b>(8), <b><a href="/docs/linux/man/8-pluto/">pluto</a></b>(8).</p> <h2>HISTORY</h2>
<p>Man page written for the Linux FreeS/WAN project &lt;<b>https://www.freeswan.org/</b>&gt; by Michael Richardson. Original program written by Henry Spencer. Updated for the Libreswan project &lt;<b>https://libreswan.org/</b>&gt; by Paul Wouters</p> <h2>AUTHOR</h2>
<p>Paul Wouters</p>
