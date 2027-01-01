---
title: "virtio_blk(4)"
name: "virtio_blk"
section: "4"
letter: "v"
url: "/docs/linux/man/4-virtio_blk/"
description: "virtio_blk – VirtIO Block driver"
---

<p><code>virtio_blk</code> – VirtIO Block driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device virtio_blk</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>virtio_blk_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>virtio_blk</code> device driver provides support for VirtIO block devices.</p> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>hw.vtblk.no_ident</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>hw.vtblk.</var><var>X</var><var>.no_ident</var></dt> 
<dd> <p>These tunables disable retrieving the device identification string from the hypervisor either globally or per-device. The default value is 0.</p> </dd> 
<dt><var>hw.vtblk.writecache_mode</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>hw.vtblk.</var><var>X</var><var>.writecache_mode</var></dt> 
<dd> <p>These tunables determine the write cache mode globally or per-device. The mode can changed only if the ConfigWCE feature is negotiated. Set to 0 for writethrough mode, 1 for writeback mode, and -1 to leave it as-is. The default value is to leave as-is.</p> </dd>
</dl> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables.</p>
<dl> 
<dt><var>dev.vtblk.</var><var>X</var><var>.writecache_mode</var></dt> 
<dd> <p>The write cache mode of the device can be either writethrough (0) or writeback (1). If the ConfigWCE feature is negotiated, the write cache mode can be toggled between writethrough and writeback.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>virtio(4)</p> <h2>HISTORY</h2>
<p>The <code>virtio_blk</code> driver was written by Bryan Venteicher &lt;<a href="mailto:bryanv@FreeBSD.org">bryanv@FreeBSD.org</a>&gt;. It first appeared in FreeBSD 9.0.</p>
