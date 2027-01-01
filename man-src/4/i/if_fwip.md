---
title: "if_fwip(4)"
name: "if_fwip"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_fwip/"
description: "fwip – IP over FireWire driver"
---

<p><code>fwip</code> – IP over FireWire driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device firewire device fwip</p><p>Alternatively, to load the driver as a module at boot time, place the following lines in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>firewire_load="YES"
if_fwip_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>fwip</code> driver provides standard IP over FireWire (IEEE 1394) based on the protocols described in RFC 2734 and RFC 3146.</p>
<p>The firewire(4) and fwohci(4) drivers must be configured in the kernel as well.</p>
<p>This driver supports polling(4) as well if it is compiled with the <code>DEVICE_POLLING</code> option.</p> <h2>SEE ALSO</h2>
<p>arp(4), firewire(4), fwe(4), fwohci(4), netintro(4), polling(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), kldload(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>fwip</code> device driver first appeared in FreeBSD 5.3.</p> <h2>AUTHORS</h2>
<p>The <code>fwip</code> driver and this manual page were written by Doug Rabson, based on earlier work by Hidetoshi Shimokawa.</p> <h2>BUGS</h2>
<p>This driver currently does not support the MCAP protocol for multicast IP over FireWire. Multicast packets are treated as broadcast packets which is sufficient for most trivial uses of multicast.</p>
