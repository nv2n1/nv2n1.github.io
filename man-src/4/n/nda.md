---
title: "nda(4)"
name: "nda"
section: "4"
letter: "n"
url: "/docs/linux/man/4-nda/"
description: "nda – NVMe Direct Access device driver"
---

<p><code>nda</code> – NVMe Direct Access device driver</p> <h2>SYNOPSIS</h2>
<pre><code>device nvme
device scbus</code></pre><h2>DESCRIPTION</h2>
<p>The <code>nda</code> driver provides support for direct access devices, implementing the NVMe command protocol, that are attached to the system through a host adapter supported by the CAM subsystem.</p> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>hw.nvme.use_nvd</var></dt> 
<dd>The nvme(4) driver will create <code>nda</code> device nodes for block storage when set to 0. Create nvd(4) device nodes for block storage when set to 1. See nvd(4) when set to 1.</dd> 
<dt><var>kern.cam.nda.nvd_compat</var></dt> 
<dd>When set to 1, nvd(4) aliases will be created for all <code>nda</code> devices, including partitions and other geom(4) providers that take their names from the disk's name. nvd devices will not, however, be reported in the <var>kern.disks</var> <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8).</dd> 
<dt><var>kern.cam.nda.sort_io_queue</var></dt> 
<dd>This variable determines whether the software queued entries are sorted in LBA order or not. Sorting is almost always a waste of time. The default is to not sort.</dd> 
<dt><var>kern.cam.nda.enable_biospeedup</var></dt> 
<dd>This variable determines if the <code>nda</code> devices participate in the speedup protocol. When the device participates in the speedup, then when the upper layers send a <var>BIO_SPEEDUP</var>, all current <var>BIO_DELETE</var> requests not yet sent to the hardware are completed successfully immediate without sending them to the hardware. Used in low disk space scenarios when the filesystem encounters a critical shortage and needs blocks immediately. Since trims have maximum benefit when the LBA is unused for a long time, skipping the trim when space is needed for immediate writes results in little to no excess wear. When participation is disabled, <var>BIO_SPEEDUP</var> requests are ignored.</dd> 
<dt><var>kern.cam.nda.max_trim</var></dt> 
<dd>The maximum number of LBA ranges to be collected together for each DSM trims send to the hardware. Defaults to 256, which is the maximum number of ranges the protocol supports. Sometimes poor trim performance can be mitigated by limiting the number of ranges sent to the device. This value must be between 1 and 256 inclusive.</dd>
</dl>
<p>The following report per-device settings, and are read-only unless otherwise indicated. Replace <var>N</var> with the device unit number.</p>
<dl> 
<dt><var>kern.cam.nda.N.rotating</var></dt> 
<dd>This variable reports whether the storage volume is spinning or flash. Its value is hard coded to 0 indicating flash.</dd> 
<dt><var>kern.cam.nda.N.unmapped_io</var></dt> 
<dd>This variable reports whether the <code>nda</code> driver accepts unmapped I/O for this unit.</dd> 
<dt><var>kern.cam.nda.N.flags</var></dt> 
<dd>This variable reports the current flags. <dl> 
<dt><var>OPEN</var></dt> 
<dd>The device is open.</dd> 
<dt><var>DIRTY</var></dt> 
<dd>Set when a write to the drive is scheduled. Cleared after flush commands.</dd> 
<dt><var>SCTX_INIT</var></dt> 
<dd>Internal flag set after <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) nodes have been created.</dd> </dl> </dd> 
<dt><var>kern.cam.nda.N.sort_io_queue</var></dt> 
<dd>Same as the <var>kern.cam.nda.sort_io_queue</var> tunable.</dd> 
<dt><var>kern.cam.nda.N.trim_ticks</var></dt> 
<dd>Writable. When greater than zero, hold trims for up to this many ticks before sending to the drive. Sometimes waiting a little bit to collect more trims to send at one time improves trim performance. When 0, no delaying of trims are done.</dd> 
<dt><var>kern.cam.nda.N.trim_goal</var></dt> 
<dd>Writable. When delaying a bit to collect multiple trims, send the accumulated DSM TRIM to the drive.</dd> 
<dt><var>kern.cam.nda.N.trim_lbas</var></dt> 
<dd>Total number of LBAs that have been trimmed.</dd> 
<dt><var>kern.cam.nda.N.trim_ranges</var></dt> 
<dd>Total number of LBA ranges that have been trimmed.</dd> 
<dt><var>kern.cam.nda.N.trim_count</var></dt> 
<dd>Total number of trims sent to the hardware.</dd> 
<dt><var>kern.cam.nda.N.deletes</var></dt> 
<dd>Total number of <var>BIO_DELETE</var> requests queued to the device.</dd>
</dl> <h2>NAMESPACE MAPPING</h2>
<p>Each nvme(4) drive has one or more namespaces associated with it. One instance of the <code>nda</code> driver will be created for each of the namespaces on the drive. All the <code>nda</code> nodes for a nvme(4) device are at target 0. However, the namespace ID maps to the CAM lun, as reported in kernel messages and in the <var>devlist</var> sub command of camcontrol(8).</p>
<p>Namespaces are managed with the <var>ns</var> sub command of nvmecontrol(8). Not all drives support namespace management, but all drives support at least one namespace. Device nodes for <code>nda</code> will be created and destroyed dynamically as namespaces are activated or detached.</p> <h2>FILES</h2>
<dl> 
<dt>/dev/nda*</dt> 
<dd>NVMe storage device nodes</dd>
</dl> <h2>SEE ALSO</h2>
<p>cam(4), geom(4), nvd(4), nvme(4), gpart(8)</p> <h2>HISTORY</h2>
<p>The <code>nda</code> driver first appeared in FreeBSD 12.0.</p> <h2>AUTHORS</h2>
<p>Warner Losh &lt;<a href="mailto:imp@FreeBSD.org">imp@FreeBSD.org</a>&gt;</p>
