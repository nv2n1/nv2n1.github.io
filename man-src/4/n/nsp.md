---
title: "nsp(4)"
name: "nsp"
section: "4"
letter: "n"
url: "/docs/linux/man/4-nsp/"
description: "nsp – Workbit Ninja SCSI-3 based PC-Card SCSI host adapter driver"
---

<p><code>nsp</code> – Workbit Ninja SCSI-3 based PC-Card SCSI host adapter driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device scbus device nsp</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>nsp_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>nsp</code> driver provides access to the SCSI bus connected to a PC-Card SCSI host adapter based on a Ninja SCSI-3 controller by Workbit.</p> <h2>HARDWARE</h2>
<p>Controllers supported by the <code>nsp</code> driver include:</p>

<ul> <li>Alpha-Data AD-PCS201</li> <li>I-O DATA CBSC16</li>
</ul> <h2>SEE ALSO</h2>
<p>cd(4), ch(4), da(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), pccard(4), sa(4), scsi(4)</p> <h2>HISTORY</h2>
<p>The <code>nsp</code> driver has been developed for NetBSD/pc98 and ported for FreeBSD. It first appeared in FreeBSD 3.4 with PAO3 and merged in FreeBSD 4.2.</p> <h2>AUTHORS</h2>
<p>The <code>nsp</code> driver was written by Naofumi HONDA.</p>
<p>This manual page was written by Noriaki MITSUNAGA &lt;<a href="mailto:non@FreeBSD.org">non@FreeBSD.org</a>&gt; and Hideyuki KURASHINA &lt;<a href="mailto:rushani@FreeBSD.org">rushani@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>SMIT mode is only supported under OLDCARD now.</p>
