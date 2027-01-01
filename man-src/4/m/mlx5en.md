---
title: "mlx5en(4)"
name: "mlx5en"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mlx5en/"
description: "mlx5en – Mellanox ConnectX-4, ConnectX-4 LX and ConnectX-5 based 100Gb, 50Gb, 40Gb, 25Gb and 10Gb Ethernet adapter driver"
---

<p><code>mlx5en</code> – Mellanox ConnectX-4, ConnectX-4 LX and ConnectX-5 based 100Gb, 50Gb, 40Gb, 25Gb and 10Gb Ethernet adapter driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>options COMPAT_LINUXKPI options RATELIMIT device xz device mlxfw device firmware device mlx5 device mlx5en</p><p>To load the driver as a module at run-time, run the following command as root:</p><pre><code>kldload mlx5en</code></pre><p>To load the driver as a module at boot time, place the following lines in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>mlx5en_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mlx5en</code> driver provides support for PCI Express Ethernet adapters based on ConnectX-4, ConnectX-4 LX and ConnectX-5. The driver supports Jumbo Frames, Transmit/Receive checksum offload, TCP segmentation offload (TSO), Large Receive Offload (LRO), HW Large Receive Offload (HW LRO), VLAN tag insertion/extraction, VLAN checksum offload, VLAN TSO, hardware rate limiting (TXRTLMT) and Receive Side Steering (RSS). <br/> The network interface is named mce. <br/> For further hardware information and questions related to hardware requirements, see http://www.mellanox.com/.</p>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>mlx5en</code> driver supports 100Gb, 50Gb, 40Gb, 25Gb and 10Gb Ethernet adapters. ConnectX-5 supports:10/20/25/40/50/56/100Gb/s speeds. ConnectX-4 supports:10/20/25/40/50/56/100Gb/s speeds. ConnectX-4 LX supports:10/25/40/50Gb/s speeds (and reduced power consumption) :</p>

<ul> <li>Mellanox MCX455A-ECAT</li> <li>Mellanox MCX456A-ECAT</li> <li>Mellanox MCX415A-CCAT</li> <li>Mellanox MCX416A-CCAT</li> <li>Mellanox MCX455A-FCAT</li> <li>Mellanox MCX456A-FCAT</li> <li>Mellanox MCX415A-BCAT</li> <li>Mellanox MCX416A-BCAT</li> <li>Mellanox MCX4131A-GCAT</li> <li>Mellanox MCX4131A-BCAT</li> <li>Mellanox MCX4121A-ACAT</li> <li>Mellanox MCX4111A-ACAT</li> <li>Mellanox MCX4121A-XCAT</li> <li>Mellanox MCX4111A-XCAT</li>
</ul> <h2>SUPPORT</h2>
<p>For general information and support, go to the Mellanox support website at: http://www.mellanox.com/.</p>
<p>If an issue is identified with this driver with a supported adapter, email all the specific information related to the issue to &lt;<a href="mailto:freebsd-drivers@mellanox.com">freebsd-drivers@mellanox.com</a>&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>mlx5en</code> device driver first appeared in FreeBSD 11.0.</p> <h2>AUTHORS</h2>
<p>The <code>mlx5en</code> driver was written by Mellanox Technologies &lt;freebsd-drivers@mellanox.com&gt;.</p>
