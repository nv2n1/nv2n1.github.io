---
title: "scbus(4)"
name: "scbus"
section: "4"
letter: "s"
url: "/docs/linux/man/4-scbus/"
description: "CAM – Common Access Method Storage subsystem"
---

<p><code>CAM</code> – Common Access Method Storage subsystem</p> <h2>SYNOPSIS</h2>
<pre><code>device scbus
device ada
device cd
device ch
device da
device pass
device pt
device sa
options CAMDEBUG
options CAM_DEBUG_BUS=-1
options CAM_DEBUG_TARGET=-1
options CAM_DEBUG_LUN=-1
options CAM_DEBUG_COMPILE=CAM_DEBUG_INFO|CAM_DEBUG_CDB|CAM_DEBUG_PROBE
options CAM_DEBUG_FLAGS=CAM_DEBUG_INFO|CAM_DEBUG_CDB
options CAM_MAX_HIGHPOWER=4
options SCSI_NO_SENSE_STRINGS
options SCSI_NO_OP_STRINGS
options SCSI_DELAY=8000</code></pre><h2>DESCRIPTION</h2>
<p>The <code>CAM</code> subsystem provides a uniform and modular system for the implementation of drivers to control various SCSI, ATA, NMVe, and MMC / SD devices, and to utilize different SCSI, ATA, NVMe, and MMC / SD host adapters through host adapter drivers. When the system probes buses, it attaches any devices it finds to the appropriate drivers. The pass(4) driver, if it is configured in the kernel, will attach to all devices.</p> <h2>KERNEL CONFIGURATION</h2>
<p>There are a number of generic kernel configuration options for the <code>CAM</code> subsystem:</p>
<dl> 
<dt><code>CAMDEBUG</code></dt> 
<dd>This option compiles in all the <code>CAM</code> debugging printf code. This will not actually cause any debugging information to be printed out when included by itself. See below for details.</dd> 
<dt><code>CAM_MAX_HIGHPOWER=4</code></dt> 
<dd>This sets the maximum allowable number of concurrent &quot;high power&quot; commands. A &quot;high power&quot; command is a command that takes more electrical power than most to complete. An example of this is the SCSI START UNIT command. Starting a disk often takes significantly more electrical power than normal operation. This option allows the user to specify how many concurrent high power commands may be outstanding without overloading the power supply on his computer.</dd> 
<dt><code>SCSI_NO_SENSE_STRINGS</code></dt> 
<dd>This eliminates text descriptions of each SCSI Additional Sense Code and Additional Sense Code Qualifier pair. Since this is a fairly large text database, eliminating it reduces the size of the kernel somewhat. This is primarily necessary for boot floppies and other low disk space or low memory space environments. In most cases, though, this should be enabled, since it speeds the interpretation of SCSI error messages. Do not let the &quot;kernel bloat&quot; zealots get to you -- leave the sense descriptions in your kernel!</dd> 
<dt><code>SCSI_NO_OP_STRINGS</code></dt> 
<dd>This disables text descriptions of each SCSI opcode. This option, like the sense string option above, is primarily useful for environments like a boot floppy where kernel size is critical. Enabling this option for normal use is not recommended, since it slows debugging of SCSI problems.</dd> 
<dt><code>SCSI_DELAY=8000</code></dt> 
<dd>This is the SCSI &quot;bus settle delay.&quot; In <code>CAM</code>, it is specified in <i>milliseconds</i>, not seconds like the old SCSI layer used to do. When the kernel boots, it sends a bus reset to each SCSI bus to tell each device to reset itself to a default set of transfer negotiations and other settings. Most SCSI devices need some amount of time to recover from a bus reset. Newer disks may need as little as 100ms, while old, slow devices may need much longer. If the <code>SCSI_DELAY</code> is not specified, it defaults to 2 seconds. The minimum allowable value for <code>SCSI_DELAY</code> is &quot;100&quot;, or 100ms. One special case is that if the <code>SCSI_DELAY</code> is set to 0, that will be taken to mean the &quot;lowest possible value.&quot; In that case, the <code>SCSI_DELAY</code> will be reset to 100ms.</dd>
</dl>
<p>All devices and buses support dynamic allocation so that an upper number of devices and controllers does not need to be configured; <code>device da</code> will suffice for any number of disk drivers.</p>
<p>The devices are either <i>wired</i> so they appear as a particular device unit or <i>counted</i> so that they appear as the next available unused unit.</p>
<p>Units are wired down by setting kernel environment hints. This is usually done either interactively from the loader(8), or automatically via the /boot/device.hints file. The basic syntax is:</p> <pre>hint.device.unit.property=&quot;value&quot;</pre> <p>Individual <code>CAM</code> bus numbers can be wired down to specific controllers with a config line similar to the following:</p> <pre>hint.scbus.0.at=&quot;ahd1&quot;</pre> <p>This assigns <code>CAM</code> bus number 0 to the <i>ahd1</i> driver instance. For controllers supporting more than one bus, a particular bus can be assigned as follows:</p> <pre>hint.scbus.0.at=&quot;ahc1&quot;
hint.scbus.0.bus=&quot;1&quot;</pre> <p>This assigns <code>CAM</code> bus 0 to the bus 1 instance on <i>ahc1</i>. Peripheral drivers can be wired to a specific bus, target, and lun as so:</p> <pre>hint.da.0.at=&quot;scbus0&quot;
hint.da.0.target=&quot;0&quot;
hint.da.0.unit=&quot;0&quot;</pre> <p>This assigns <i>da0</i> to target 0, unit (lun) 0 of scbus 0. Omitting the target or unit hints will instruct <code>CAM</code> to treat them as wildcards and use the first respective counted instances. These examples can be combined together to allow a peripheral device to be wired to any particular controller, bus, target, and/or unit instance.</p>
<p>This also works with nvme(4) drives as well.</p> <pre>hint.nvme.4.at=&quot;pci7:0:0&quot;
hint.scbus.10.at=&quot;nvme4&quot;
hint.nda.10.at=&quot;scbus10&quot;
hint.nda.10.target=&quot;1&quot;
hint.nda.10.unit=&quot;12&quot;
hint.nda.11.at=&quot;scbus10&quot;
hint.nda.11.target=&quot;1&quot;
hint.nda.11.unit=&quot;2&quot;</pre> <p>This assigns the NVMe card living at PCI bus 7 to scbus 10 (in PCIe, slot and function are rarely used and usually 0). The target for nda(4) devices is always 1. The unit is the namespace identifier from the drive. The namespace id 1 is exported as nda10 and namespace id 2 is exported as nda11.</p>
<p>When you have a mixture of wired down and counted devices then the counting begins with the first non-wired down unit for a particular type. That is, if you have a disk wired down as <i>device da1</i>, then the first non-wired disk shall come on line as <i>da2</i>.</p> <h2>ADAPTERS</h2>
<p>The system allows common device drivers to work through many different types of adapters. The adapters take requests from the upper layers and do all IO between the SCSI, ATA, NVMe, or MMC / SD bus and the system. The maximum size of a transfer is governed by the adapter. Most adapters can transfer 64KB in a single operation, however many can transfer larger amounts.</p> <h2>TARGET MODE</h2>
<p>Some adapters support <i>target mode</i> in which the system is capable of operating as a device, responding to operations initiated by another system. Target mode is supported for some adapters, but is not yet complete for this version of the <code>CAM</code> SCSI subsystem.</p> <h2>FILES</h2>
<p>see other <code>CAM</code> device entries.</p> <h2>DIAGNOSTICS</h2>
<p>An XPT_DEBUG CCB can be used to enable various amounts of tracing information on any specific bus/device from the list of options compiled into the kernel. There are currently seven debugging flags that may be compiled in and used:</p>
<dl> 
<dt><code>CAM_DEBUG_INFO</code></dt> 
<dd>This flag enables general informational printfs for the device or devices in question.</dd> 
<dt><code>CAM_DEBUG_TRACE</code></dt> 
<dd>This flag enables function-level command flow tracing i.e., kernel printfs will happen at the entrance and exit of various functions.</dd> 
<dt><code>CAM_DEBUG_SUBTRACE</code></dt> 
<dd>This flag enables debugging output internal to various functions.</dd> 
<dt><code>CAM_DEBUG_CDB</code></dt> 
<dd>This flag will cause the kernel to print out all ATA and SCSI commands sent to a particular device or devices.</dd> 
<dt><code>CAM_DEBUG_XPT</code></dt> 
<dd>This flag will enable command scheduler tracing.</dd> 
<dt><code>CAM_DEBUG_PERIPH</code></dt> 
<dd>This flag will enable peripheral drivers messages.</dd> 
<dt><code>CAM_DEBUG_PROBE</code></dt> 
<dd>This flag will enable devices probe process tracing.</dd>
</dl>
<p>Some of these flags, most notably <code>CAM_DEBUG_TRACE</code> and <code>CAM_DEBUG_SUBTRACE</code>, will produce kernel printfs in EXTREME numbers.</p>
<p>Users can enable debugging from their kernel config file, by using the following kernel config options:</p>
<dl> 
<dt><code>CAMDEBUG</code></dt> 
<dd>This builds into the kernel all possible <code>CAM</code> debugging.</dd> 
<dt><code>CAM_DEBUG_COMPILE</code></dt> 
<dd>This allows to specify support for which debugging flags described above should be built into the kernel. Flags may be ORed together if the user wishes to see printfs for multiple debugging levels.</dd> 
<dt><code>CAM_DEBUG_FLAGS</code></dt> 
<dd>This allows to set the various debugging flags from a kernel config file.</dd> 
<dt><code>CAM_DEBUG_BUS</code></dt> 
<dd>Specify a bus to debug. To debug all buses, set this to -1.</dd> 
<dt><code>CAM_DEBUG_TARGET</code></dt> 
<dd>Specify a target to debug. To debug all targets, set this to -1.</dd> 
<dt><code>CAM_DEBUG_LUN</code></dt> 
<dd>Specify a lun to debug. To debug all luns, set this to -1.</dd>
</dl>
<p>Users may also enable debugging on the fly by using the camcontrol(8) utility, if wanted options built into the kernel. See camcontrol(8) for details.</p> <h2>SEE ALSO</h2>
<p>ada(4), aha(4), ahc(4), ahci(4), ahd(4), ata(4), bt(4), cd(4), ch(4), da(4), nda(4), nvme(4), pass(4), pt(4), sa(4), xpt(4), camcontrol(8)</p> <h2>HISTORY</h2>
<p>The <code>CAM</code> SCSI subsystem first appeared in FreeBSD 3.0. The <code>CAM</code> ATA support was added in FreeBSD 8.0.</p> <h2>AUTHORS</h2>
<p>The <code>CAM</code> SCSI subsystem was written by Justin Gibbs and Kenneth Merry. The <code>CAM</code> ATA support was added by Alexander Motin &lt;<a href="mailto:mav@FreeBSD.org">mav@FreeBSD.org</a>&gt;. The <code>CAM</code> NVMe support was added by Warner Losh &lt;<a href="mailto:imp@FreeBSD.org">imp@FreeBSD.org</a>&gt;.</p>
