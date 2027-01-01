---
title: "geom_uzip(4)"
name: "geom_uzip"
section: "4"
letter: "g"
url: "/docs/linux/man/4-geom_uzip/"
description: "geom_uzip – GEOM based compressed disk images and partitions"
---

<p><code>geom_uzip</code> – GEOM based compressed disk images and partitions</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device xz options GEOM_UZIP</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>geom_uzip_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>geom_uzip</code> framework provides support for compressed read-only disk images. This allows significant storage savings at the expense of a some CPU time on each read. Data written in the GEOM label area allows <code>geom_uzip</code> to detect compressed images which have been created with mkuzip(8) and presented to the kernel as a logical disk device via <a href="/docs/linux/man/4-md/">md</a>(4). <code>geom_uzip</code> creates a unique md#.uzip device for each image.</p>
<p><code>geom_uzip</code> is not limited to supporting only <a href="/docs/linux/man/4-md/">md</a>(4) images. The image can also reside on a block device. (For example, a disk, USB flash drive, DVD-ROM, etc.) The appropriate device node will appear with the .uzip suffix.</p> <pre># gpart show da0
=&gt;      0  7833600  da0  BSD  (3.7G)
        0  2097152    1  freebsd-ufs  (1.0G)
  2097152  5736448       - free -  (2.7G)
# gpart add -t freebsd-ufs -s 1G da0
da0b added
# dd if=/tmp/20160217_dcomp_zcomp.uzip bs=256k of=/dev/da0b
3190+1 records in
3190+1 records out
836331008 bytes transferred in 111.021489 secs (7533055 bytes/sec)
# fsck -t ffs /dev/da0b.uzip
** /dev/da0b.uzip (NO WRITE)
** Last Mounted on /mnt
** Phase 1 - Check Blocks and Sizes
** Phase 2 - Check Pathnames
** Phase 3 - Check Connectivity
** Phase 4 - Check Reference Counts
** Phase 5 - Check Cyl groups
97455 files, 604242 used, 184741 free (2349 frags, 22799 blocks,
   0.3% fragmentation)
# mount -o ro /dev/da0b.uzip /mnt
# df /dev/da0b.uzip
Filesystem     1K-blocks    Used  Avail Capacity  Mounted on
/dev/da0b.uzip   3155932 2416968 738964    77%    /mnt</pre> <p>The <code>geom_uzip</code> device is subsequently used by FreeBSD kernel to access the uncompressed data. The <code>geom_uzip</code> driver does not allow write operations to the underlying disk image. To check which “providers” match a given <code>geom_uzip</code> device:</p> <pre># geom uzip list
Geom name: md1.uzip
Providers:
1. Name: md1.uzip
   Mediasize: 22003712 (21M)
   Sectorsize: 512
Consumers:
1. Name: md1
   Mediasize: 9563648 (9.1M)
   Sectorsize: 512

Geom name: da0b.uzip
Providers:
1. Name: da0b.uzip
   Mediasize: 3355443200 (3.1G)
   Sectorsize: 512
Consumers:
1. Name: da0b
   Mediasize: 1073741824 (1.0G)
   Sectorsize: 512</pre> <p><code>geom_uzip</code> allows mounting the root file system from a compressed disk partition by setting the <code>vfs.root.mountfrom</code> tunable. See <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5) for details.</p> <h2>DIAGNOSTICS</h2>
<p>Several flags are provided for tracing <code>geom_uzip</code> I/O operations and TOC parsing via the following sysctls.</p>
<dl> 
<dt><var>kern.geom.uzip.debug</var></dt> 
<dd>Log level. Zero disables logging. Higher values enable more verbose debug logging for <code>geom_uzip</code>. Supported levels are from 0 (no logging) to 4 (maximum amount of logging).</dd> 
<dt><var>kern.geom.uzip.debug_block</var></dt> 
<dd>Log operations involving compressed cluster number.</dd>
</dl> <h2>SEE ALSO</h2>
<p>GEOM(4), <a href="/docs/linux/man/4-md/">md</a>(4), geom(8), mkuzip(8)</p> <h2>AUTHORS</h2>
<p>The <code>geom_uzip</code> driver was written by Max Khon &lt;<a href="mailto:fjoe@FreeBSD.org">fjoe@FreeBSD.org</a>&gt;. The block de-duplication code as well as some <code>geom_uzip</code> driver optimizations have been contributed by Maxim Sobolev &lt;<a href="mailto:sobomax@FreeBSD.org">sobomax@FreeBSD.org</a>&gt;. The LZMA decompression support and CLOOP 3.0 support have been added by Aleksandr Rybalko &lt;<a href="mailto:ray@FreeBSD.org">ray@FreeBSD.org</a>&gt;.</p>
<p>This manual page was written by Ceri Davies &lt;<a href="mailto:ceri@FreeBSD.org">ceri@FreeBSD.org</a>&gt;.</p>
