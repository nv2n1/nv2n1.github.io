---
title: "virtio_console(4)"
name: "virtio_console"
section: "4"
letter: "v"
url: "/docs/linux/man/4-virtio_console/"
description: "virtio_console – VirtIO Console driver"
---

<p><code>virtio_console</code> – VirtIO Console driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device virtio_console</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>virtio_console_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>virtio_console</code> device driver provides support for VirtIO console devices.</p>
<p>The console device may have one or more ports. Each port is similar to a simple serial interface, and each port is accessible through <a href="/docs/linux/man/4-tty/">tty</a>(4).</p> <h2>FILES</h2>
<dl> 
<dt>/dev/ttyV?.??</dt> <dd style="width: auto;"> </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/4-tty/">tty</a>(4), virtio(4)</p> <h2>HISTORY</h2>
<p>The <code>virtio_console</code> driver was written by Bryan Venteicher ⟨bryanv@FreeBSD.org⟩.</p>
