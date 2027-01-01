---
title: "virtio_balloon(4)"
name: "virtio_balloon"
section: "4"
letter: "v"
url: "/docs/linux/man/4-virtio_balloon/"
description: "virtio_balloon – VirtIO Memory Balloon driver"
---

<p><code>virtio_balloon</code> – VirtIO Memory Balloon driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device virtio_balloon</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>virtio_balloon_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>virtio_balloon</code> device driver provides support for VirtIO memory balloon devices.</p>
<p>The memory balloon allows the guest to, at the request of the hypervisor, return memory allocated to the hypervisor so it can be made available to other guests. The hypervisor can later signal the balloon to return the memory.</p> <h2>SEE ALSO</h2>
<p>virtio(4)</p> <h2>HISTORY</h2>
<p>The <code>virtio_balloon</code> driver was written by Bryan Venteicher &lt;<a href="mailto:bryanv@FreeBSD.org">bryanv@FreeBSD.org</a>&gt;. It first appeared in FreeBSD 9.0.</p>
