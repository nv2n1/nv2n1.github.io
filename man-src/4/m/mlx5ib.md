---
title: "mlx5ib(4)"
name: "mlx5ib"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mlx5ib/"
description: "mlx5ib – Mellanox ConnectX-4 and ConnectX-4 LX based 100Gb, 50Gb, 40Gb, 25Gb and 10Gb network adapter driver"
---

<p><code>mlx5ib</code> – Mellanox ConnectX-4 and ConnectX-4 LX based 100Gb, 50Gb, 40Gb, 25Gb and 10Gb network adapter driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place these lines in your kernel configuration file:</p><p>options COMPAT_LINUXKPI device mlx5 device mlx5ib</p><p>To load the driver as a module at run-time, run this command as root:</p><pre><code>kldload mlx5ib</code></pre><p>To load the driver as a module at boot time, place this line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>mlx5ib_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mlx5ib</code> driver provides support for infiniband and Remote DMA over Converged Ethernet, RoCE, for PCI Express network adapters based on ConnectX-4 and ConnectX-4 LX. <br/> For further hardware information and questions related to hardware requirements, see http://www.mellanox.com/.</p>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>mlx5ib</code> driver supports 100Gb, 50Gb, 40Gb, 25Gb and 10Gb network adapters. ConnectX-4 supports: 10/20/25/40/50/56/100Gb/s speeds. ConnectX-4 LX supports: 10/25/40/50Gb/s speeds (and reduced power consumption):</p>

<ul> <li>Mellanox MCX455A-ECAT</li> <li>Mellanox MCX456A-ECAT</li> <li>Mellanox MCX415A-CCAT</li> <li>Mellanox MCX416A-CCAT</li> <li>Mellanox MCX455A-FCAT</li> <li>Mellanox MCX456A-FCAT</li> <li>Mellanox MCX415A-BCAT</li> <li>Mellanox MCX416A-BCAT</li> <li>Mellanox MCX4131A-GCAT</li> <li>Mellanox MCX4131A-BCAT</li> <li>Mellanox MCX4121A-ACAT</li> <li>Mellanox MCX4111A-ACAT</li> <li>Mellanox MCX4121A-XCAT</li> <li>Mellanox MCX4111A-XCAT</li>
</ul> <h2>SUPPORT</h2>
<p>For general information and support, go to the Mellanox support website at: http://www.mellanox.com/.</p>
<p>If an issue is identified with this driver with a supported adapter, email all the specific information related to the issue to &lt;<a href="mailto:freebsd-drivers@mellanox.com">freebsd-drivers@mellanox.com</a>&gt;.</p> <h2>SEE ALSO</h2>
<p>mlx5en(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>mlx5ib</code> device driver first appeared in FreeBSD 12.x.</p> <h2>AUTHORS</h2>
<p>The <code>mlx5ib</code> driver was written by Mellanox Technologies &lt;freebsd-drivers@mellanox.com&gt;.</p>
