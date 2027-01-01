---
title: "virtio_random(4)"
name: "virtio_random"
section: "4"
letter: "v"
url: "/docs/linux/man/4-virtio_random/"
description: "virtio_random – VirtIO Entropy driver"
---

<p><code>virtio_random</code> – VirtIO Entropy driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device virtio_random</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>virtio_random_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>virtio_random</code> device driver provides support for VirtIO entropy devices.</p>
<p>The entropy device supplies high-quality randomness from the hypervisor to the guest.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/4-random/">random</a>(4), virtio(4)</p> <h2>HISTORY</h2>
<p>The <code>virtio_random</code> driver was written by Bryan Venteicher &lt;<a href="mailto:bryanv@FreeBSD.org">bryanv@FreeBSD.org</a>&gt;.</p>
