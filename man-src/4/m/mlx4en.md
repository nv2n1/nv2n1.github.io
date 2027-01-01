---
title: "mlx4en(4)"
name: "mlx4en"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mlx4en/"
description: "mlx4en – Mellanox ConnectX-3 10GbE/40GbE network adapter driver"
---

<p><code>mlx4en</code> – Mellanox ConnectX-3 10GbE/40GbE network adapter driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place these lines in your kernel configuration file:</p><p>options COMPAT_LINUXKPI device mlx4 device mlx4en</p><p>To load the driver as a module at run-time, run this command as root:</p><pre><code>kldload mlx4en</code></pre><p>To load the driver as a module at boot time, place this line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>mlx4en_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>Mellanox ConnectX adapter cards with Virtual Protocol Interconnect (VPI) provide the highest performing and most flexible interconnect solution for Enterprise Data Centers, High-Performance Computing, and Embedded environments. Clustered data bases, parallelized applications, transactional services and high-performance embedded I/O applications will achieve significant performance improvements resulting in reduced completion time and lower cost per operation.</p> <h2>HARDWARE</h2>
<p>The <code>mlx4en</code> driver supports the following network adapters:</p>

<ul> <li>Mellanox ConnectX-2 (ETH)</li> <li>Mellanox ConnectX-3 (ETH)</li>
</ul> <h2>SUPPORT</h2>
<p>For general information and support, go to the Mellanox support website at: <a href="http://www.mellanox.com/">http://www.mellanox.com/</a>.</p>
<p>If an issue is identified with this driver and a supported network adapter, please email the specific information to &lt;<a href="mailto:freebsd-drivers@mellanox.com">freebsd-drivers@mellanox.com</a>&gt;.</p> <h2>SEE ALSO</h2>
<p>mlx4ib(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>mlx4en</code> device driver first appeared in FreeBSD 9.x.</p> <h2>AUTHORS</h2>
<p>The <code>mlx4en</code> driver was written by Mellanox Technologies &lt;freebsd-drivers@mellanox.com&gt;.</p>
