---
title: "ulpt(4)"
name: "ulpt"
section: "4"
letter: "u"
url: "/docs/linux/man/4-ulpt/"
description: "ulpt – USB printer support"
---

<p><code>ulpt</code> – USB printer support</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device ulpt</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ulpt_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ulpt</code> driver provides support for USB printers that follow the printer bi- or uni-directional protocol. The bits in the minor number select various features of the driver.</p>
<table> <tr> <td><i>Minor Bit</i></td> <td><i>Function</i></td> </tr> <tr> <td>64</td> <td>Do not initialize (reset) the device on the port.</td> </tr>
</table>
<p>Some printers cannot handle the reset on open; in case of problems try the unlpt device.</p> <h2>HARDWARE</h2>
<p>The <code>ulpt</code> driver provides support for USB printers and parallel printer conversion cables, including the following:</p>

<ul> <li>ATen parallel printer adapter</li> <li>Belkin F5U002 parallel printer adapter</li> <li>Canon BJ F850, S600</li> <li>Canon LBP-1310, 350</li> <li>Entrega USB-to-parallel printer adapter</li> <li>Hewlett-Packard HP Deskjet 3420 (P/N: C8947A #ABJ)</li> <li>Oki Data MICROLINE ML660PS</li> <li>Seiko Epson PM-900C, 880C, 820C, 730C</li>
</ul> <h2>FILES</h2>
<dl> 
<dt>/dev/ulpt?</dt> 
<dd>device with reset</dd> 
<dt>/dev/unlpt?</dt> 
<dd>device without reset</dd>
</dl> <h2>SEE ALSO</h2>
<p>lpt(4), usb(4)</p> <h2>HISTORY</h2>
<p>The <code>ulpt</code> driver appeared in NetBSD 1.4. This manual page was adopted from NetBSD by Tom Rhodes &lt;<a href="mailto:trhodes@FreeBSD.org">trhodes@FreeBSD.org</a>&gt; in April 2002.</p>
