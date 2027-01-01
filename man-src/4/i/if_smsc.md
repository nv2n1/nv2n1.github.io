---
title: "if_smsc(4)"
name: "if_smsc"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_smsc/"
description: "smsc – USB SMSC LAN9xxx Fast Ethernet driver"
---

<p><code>smsc</code> – USB SMSC LAN9xxx Fast Ethernet driver</p> <h2>SYNOPSIS</h2>
<p>To load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_smsc_load="YES"</code></pre><p>Alternatively, to compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device uhci device ohci device usb device miibus device uether device smsc</p><h2>DESCRIPTION</h2>
<p>The <code>smsc</code> device driver provides support for USB Fast Ethernet adapters based on the SMSC LAN9xxx chipsets.</p>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The following devices are supported by the <code>smsc</code> driver:</p>

<ul> <li>SMSC LAN9500, LAN9500A, LAN9505 and LAN9505A based Ethernet adapters</li> <li>SMSC LAN89530, LAN9530 and LAN9730 based Ethernet adapters</li> <li>SMSC LAN951x Ethernet adapters with integrated USB hub</li>
</ul> <h2>SEE ALSO</h2>
<p>arp(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), miibus(4), netintro(4), usb(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>smsc</code> device driver first appeared in FreeBSD 10.0.</p> <h2>AUTHORS</h2>
<p>The <code>smsc</code> driver was written by Ben Gray &lt;<a href="mailto:bgray@FreeBSD.org">bgray@FreeBSD.org</a>&gt;.</p>
