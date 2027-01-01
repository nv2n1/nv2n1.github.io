---
title: "alpm(4)"
name: "alpm"
section: "4"
letter: "a"
url: "/docs/linux/man/4-alpm/"
description: "alpm – Acer Aladdin 15x3 Power Management controller driver"
---

<p><code>alpm</code> – Acer Aladdin 15x3 Power Management controller driver</p> <h2>SYNOPSIS</h2>
<pre><code>device smbus
device smb
device alpm</code></pre><h2>DESCRIPTION</h2>
<p>This driver provides access to the Aladdin 15x3 Power Management Unit. Currently, only smbus controller function is implemented.</p>
<p>The embedded SMBus controller of the Aladdin chipset may give you access to the monitoring facilities of your mainboard. See smb(4) for writing user code to fetch voltages, temperature and so on from the monitoring chip of your mainboard.</p> <h2>SEE ALSO</h2>
<p>smb(4), smbus(4)</p> <h2>HISTORY</h2>
<p>The <code>alpm</code> manual page first appeared in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Nicolas Souchu &lt;<a href="mailto:nsouch@FreeBSD.org">nsouch@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>Only polling mode is supported.</p>
