---
title: "virtio_scsi(4)"
name: "virtio_scsi"
section: "4"
letter: "v"
url: "/docs/linux/man/4-virtio_scsi/"
description: "virtio_scsi – VirtIO SCSI driver"
---

<p><code>virtio_scsi</code> – VirtIO SCSI driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device virtio_scsi</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>virtio_scsi_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>virtio_scsi</code> device driver provides support for VirtIO SCSI devices.</p> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>hw.vtscsi.bus_reset_disable</var></dt> 
<dd>In the initial QEMU release with VirtIO SCSI support, in-flight operations were not aborted when stopping the device, rendering bus reset ineffective. This tunable disables attempts to issue reset bus commands. The default value is 1.</dd>
</dl> <h2>DEBUGGING</h2>
<p>To enable debugging prints from the <code>virtio_scsi</code> driver, set the</p> <pre>hw.vtscsi.X.debug_level</pre> <p>variable, where X is the adapter number, either in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5) or via <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8). The following bits have the described effects:</p> <dl> 
<dt>0x01</dt> 
<dd>Enable informational prints.</dd> 
<dt>0x02</dt> 
<dd>Enable prints for driver errors.</dd> 
<dt>0x04</dt> 
<dd>Enable tracing prints.</dd>
</dl> <h2>SEE ALSO</h2>
<p>virtio(4)</p> <h2>HISTORY</h2>
<p>The <code>virtio_scsi</code> driver was written by Bryan Venteicher &lt;<a href="mailto:bryanv@FreeBSD.org">bryanv@FreeBSD.org</a>&gt;. It first appeared in FreeBSD 10.0.</p>
