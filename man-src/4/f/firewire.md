---
title: "firewire(4)"
name: "firewire"
section: "4"
letter: "f"
url: "/docs/linux/man/4-firewire/"
description: "firewire – IEEE1394 High-performance Serial Bus"
---

<p><code>firewire</code> – IEEE1394 High-performance Serial Bus</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device firewire</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>firewire_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>FreeBSD provides machine-independent bus support and raw drivers for <code>firewire</code> interfaces.</p>
<p>The <code>firewire</code> driver consists of two layers: the controller and the bus layer. The controller attaches to a physical bus (like pci(4)). The <code>firewire</code> bus attaches to the controller. Additional drivers can be attached to the bus.</p>
<p>Up to 63 devices, including the host itself, can be attached to a <code>firewire</code> bus. The root node is dynamically assigned with a PHY device function. Also, the other <code>firewire</code> bus specific parameters, e.g., node ID, cycle master, isochronous resource manager and bus manager, are dynamically assigned, after bus reset is initiated. On the <code>firewire</code> bus, every device is identified by an EUI 64 address.</p>
<p>Debugging over the firewire interace is possible with the dcons(4) driver. Please see https://wiki.freebsd.org/DebugWithDcons for details on how to setup debugging with firewire.</p> <h2>FILES</h2>
<dl> 
<dt>/dev/fw0.0</dt> <dd style="width: auto;"> </dd> 
<dt>/dev/fwmem0.0</dt> <dd style="width: auto;"> </dd>
</dl> <h2>SEE ALSO</h2>
<p>dcons(4), fwe(4), fwip(4), fwohci(4), pci(4), sbp(4), eui64(5), fwcontrol(8), kldload(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>firewire</code> driver first appeared in FreeBSD 5.0.</p> <h2>AUTHORS</h2>
<p>The <code>firewire</code> driver was written by Katsushi Kobayashi and Hidetoshi Shimokawa for the FreeBSD project.</p> <h2>BUGS</h2>
<p>See fwohci(4) for security notes.</p>
