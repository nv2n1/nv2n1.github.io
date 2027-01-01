---
title: "cdceem(4)"
name: "cdceem"
section: "4"
letter: "c"
url: "/docs/linux/man/4-cdceem/"
description: "cdceem – USB Communication Device Class Ethernet Emulation Model (CDC EEM) driver"
---

<p><code>cdceem</code> – USB Communication Device Class Ethernet Emulation Model (CDC EEM) driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device uhci device ohci device usb device miibus device uether device cdceem</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_cdceem_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>cdceem</code> driver provides support for USB devices based on the USB Communication Device Class Ethernet Emulation Model (CDC EEM) specification.</p>
<p>The driver works on both host, and device-side; see usb_template(4) for details.</p>
<p>The USB device appears as a regular network interface on both sides, transporting Ethernet frames.</p>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p>
<p>The <code>cdceem</code> driver does not support different media types or options.</p> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>hw.usb.cdceem.debug</var></dt> 
<dd>Verbosity level for log messages from the <code>cdceem</code> driver. Set to 0 to disable logging or 1 to warn about potential problems. Larger values enable debugging output. Defaults to 1.</dd> 
<dt><var>hw.usb.cdceem.send_echoes</var></dt> 
<dd>If set to 1, the driver will send an Echo EEM packet when the interface is brought up. While responding to Echo is mandatory, some devices cannot handle it. Only use for debugging. Defaults to 0.</dd> 
<dt><var>hw.usb.cdceem.send_fake_crc</var></dt> 
<dd>If set to 1, the driver will use 0xdeadbeef as the CRC value for outgoing Data EEM packets. Only use for debugging. Defaults to 0.</dd>
</dl> <h2>SEE ALSO</h2>
<p>arp(4), cdce(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), ipheth(4), netintro(4), urndis(4), usb(4), usb_template(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p>
<p><cite>Universal Serial Bus Communications Class Subclass Specification for Ethernet Emulation Model Devices, <a href="https://usb.org/sites/default/files/CDC_EEM10.pdf">https://usb.org/sites/default/files/CDC_EEM10.pdf</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>cdceem</code> device driver first appeared in FreeBSD 13.0.</p> <h2>AUTHORS</h2>
<p>The <code>cdceem</code> driver was written by Edward Tomasz Napierala &lt;<a href="mailto:trasz@FreeBSD.org">trasz@FreeBSD.org</a>&gt; under sponsorship from Hewlett Packard Enterprise.</p>
