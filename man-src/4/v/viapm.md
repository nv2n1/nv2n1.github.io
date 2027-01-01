---
title: "viapm(4)"
name: "viapm"
section: "4"
letter: "v"
url: "/docs/linux/man/4-viapm/"
description: "viapm – VIA chipsets Power Management controller driver"
---

<p><code>viapm</code> – VIA chipsets Power Management controller driver</p> <h2>SYNOPSIS</h2>
<pre><code>device iicbb
device iicbus
device iicsmb
device smbus
device smb
device viapm</code></pre><h2>DESCRIPTION</h2>
<p>This driver provides access to the VIA chipset Power Management Unit family. They are VT82C586B, VT82C596A, VT82C596B, VT82C686A and VT8233.</p>
<p>The embedded controller of the VIA chipset may give you access to the monitoring facilities of your mainboard.</p>
<p>The 586B support is made by software whereas other controllers support the SMBus protocol by hardware. See smb(4) for writing user code to fetch voltages, temperature and so on from the monitoring chip of your mainboard.</p> <h2>SEE ALSO</h2>
<p>iicbb(4), iicbus(4), iicsmb(4), smb(4), smbus(4)</p> <h2>HISTORY</h2>
<p>The <code>viapm</code> manual page first appeared in FreeBSD 4.5.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Nicolas Souchu &lt;<a href="mailto:nsouch@FreeBSD.org">nsouch@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>Only polling mode is supported.</p>
