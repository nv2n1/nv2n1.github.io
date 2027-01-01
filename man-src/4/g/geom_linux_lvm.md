---
title: "geom_linux_lvm(4)"
name: "geom_linux_lvm"
section: "4"
letter: "g"
url: "/docs/linux/man/4-geom_linux_lvm/"
description: "geom_linux_lvm – GEOM based Linux LVM logical volume mapping"
---

<p><code>geom_linux_lvm</code> – GEOM based Linux LVM logical volume mapping</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>options GEOM_LINUX_LVM</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>geom_linux_lvm_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>geom_linux_lvm</code> framework provides support for mapping Linux LVM volumes to GEOM providers. <code>geom_linux_lvm</code> currently supports linear stripes with segments on one or more physical disks. The parser is able to read LVM2 Text Format metadata, the logical volumes will be assembled and made available under /dev/linux_lvm/. The metadata is read-only, logical volumes cannot be allocated or resized.</p> <h2>EXAMPLES</h2>
<p>To view which <code>geom_linux_lvm</code> devices are available:</p> <pre># geom linux_lvm list
Geom name: vg1
Providers:
1. Name: linux_lvm/vg1-home
   Mediasize: 4294967296 (4.0G)
   Sectorsize: 512
   Mode: r0w0e0
2. Name: linux_lvm/vg1-logs
   Mediasize: 4294967296 (4.0G)
   Sectorsize: 512
   Mode: r0w0e0
Consumers:
1. Name: ada0s1
   Mediasize: 80023716864 (75G)
   Sectorsize: 512
   Mode: r0w0e0</pre> <h2>SEE ALSO</h2>
<p>GEOM(4), geom(8)</p> <h2>AUTHORS</h2>
<p>The <code>geom_linux_lvm</code> driver was written by Andrew Thompson &lt;<a href="mailto:thompsa@FreeBSD.org">thompsa@FreeBSD.org</a>&gt;.</p>
