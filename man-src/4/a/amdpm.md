---
title: "amdpm(4)"
name: "amdpm"
section: "4"
letter: "a"
url: "/docs/linux/man/4-amdpm/"
description: "amdpm – AMD 756/766/768/8111 Power Management controller driver"
---

<p><code>amdpm</code> – AMD 756/766/768/8111 Power Management controller driver</p> <h2>SYNOPSIS</h2>
<pre><code>device smbus
device smb
device amdpm</code></pre><h2>DESCRIPTION</h2>
<p>This driver provides access to AMD 756/766/768/8111 Power management controllers. Currently, only the SMBus 1.0 controller function is implemented. The SMBus 2.0 functionality of the AMD 8111 controller is supported via the amdsmb(4) driver.</p>
<p>The embedded SMBus controller of the AMD 756 chipset may give you access to the monitoring facilities of your mainboard. See smb(4) for writing user code to fetch voltages, temperature and so on from the monitoring chip of your mainboard.</p> <h2>SEE ALSO</h2>
<p>amdsmb(4), intpm(4), smb(4), smbus(4)</p> <h2>HISTORY</h2>
<p>The <code>amdpm</code> driver first appeared in FreeBSD 4.5.</p> <h2>AUTHORS</h2>
<p>This driver was written by Matthew C. Forman. Based heavily on the <code>alpm</code> driver by Nicolas Souchu. This manual page was written by Murray Stokely &lt;<a href="mailto:murray@FreeBSD.org">murray@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>Only polling mode is supported.</p>
