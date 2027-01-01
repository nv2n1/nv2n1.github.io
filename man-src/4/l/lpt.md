---
title: "lpt(4)"
name: "lpt"
section: "4"
letter: "l"
url: "/docs/linux/man/4-lpt/"
description: "lpt – generic printer device driver"
---

<p><code>lpt</code> – generic printer device driver</p> <h2>SYNOPSIS</h2>
<pre><code>device ppc
device ppbus
device lpt</code></pre><h2>DESCRIPTION</h2>
<p>The current <i>lpt</i> driver is the port of the original lpt driver to the ppbus(4) system.</p>
<p>One purpose of this port was to allow parallel port sharing with other parallel devices. Secondly, inb()/outb() calls have been replaced by ppbus function calls. lpt is now arch-independent thanks to the ppbus interface. See ppbus(4) for more info about the ppbus system.</p>
<p>The parallel port bus is allocated by lpt when the printer device is opened and released only when the transfer is completed: either when the device is closed or when the entire buffer is sent in interrupt driven mode.</p>
<p>The driver can be configured to be either interrupt-driven, or to poll the printer. Ports that are configured to be interrupt-driven can be switched to polled mode by using the lptcontrol(8) command.</p>
<p>Depending on your hardware, extended capabilities may be configured with the lptcontrol(8) command. With an ECP/ISA port, you can take advantage of FIFO and DMA.</p>
<p>In order to retrieve printer info from /dev/lpt0, just apply the <code>cat</code> command to the device. If the printer supports IEEE1284 nibble mode and has data to send to the host, you will get it.</p> <h2>FILES</h2>
<dl> 
<dt>/dev/lpt0</dt> 
<dd>first parallel port driver</dd>
</dl> <h2>SEE ALSO</h2>
<p>ppbus(4), ppc(4), lptcontrol(8)</p> <h2>HISTORY</h2>
<p>This driver replaces the functionality of the lpa driver, which is now defunct.</p> <h2>BUGS</h2>
<p>There are lots of them, especially in cheap parallel port implementations.</p>
<p>It is only possible to open a lpt port when a printer is connected and on-line, making it impossible to run lptcontrol(8) when there is no printer connected.</p>
<p>This driver could still stand a rewrite.</p>
