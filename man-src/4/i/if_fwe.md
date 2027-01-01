---
title: "if_fwe(4)"
name: "if_fwe"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_fwe/"
description: "fwe – Ethernet emulation driver for FireWire"
---

<p><code>fwe</code> – Ethernet emulation driver for FireWire</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device firewire device fwe</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_fwe_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>fwe</code> driver provides non-standard Ethernet emulation over FireWire (IEEE 1394).</p>
<p>firewire(4) and fwohci(4) must be configured in the kernel as well.</p>
<p>This driver exploits asynchronous stream over IEEE 1394 to carry Ethernet frames. The stream channel can be specified by the <var>hw.firewire.fwe.stream_ch</var> <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8).</p>
<p>This driver supports polling(4) as well if it is compiled with the <code>DEVICE_POLLING</code> option.</p> <h2>SEE ALSO</h2>
<p>arp(4), firewire(4), fwip(4), fwohci(4), netintro(4), ng_ether(4), polling(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), kldload(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>fwe</code> device driver first appeared in FreeBSD 5.0.</p> <h2>AUTHORS</h2>
<p>The <code>fwe</code> driver and this manual page were written by Hidetoshi Shimokawa.</p> <h2>BUGS</h2>
<p>This driver emulates Ethernet in a very adhoc way and it does not reserve a stream channel using an isochronous manager. Note that this driver uses a protocol which is very different from RFC 2734 (IPv4 over IEEE 1394).</p>
