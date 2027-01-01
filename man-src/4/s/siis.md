---
title: "siis(4)"
name: "siis"
section: "4"
letter: "s"
url: "/docs/linux/man/4-siis/"
description: "siis – SiliconImage Serial ATA Host Controller driver"
---

<p><code>siis</code> – SiliconImage Serial ATA Host Controller driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device pci device scbus device siis</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>siis_load="YES"</code></pre><p>The following tunables are settable from the loader(8):</p><dl> 
<dt><var>hint.siis.</var><var>X</var><var>.msi</var></dt> 
<dd>controls Message Signaled Interrupts (MSI) usage by the specified controller.</dd> 
<dt><var>hint.siisch.</var><var>X</var><var>.pm_level</var></dt> 
<dd>controls SATA interface Power Management for the specified channel, allowing some power to be saved at the cost of additional command latency. Possible values: <dl> 
<dt>0</dt> 
<dd>interface Power Management is disabled (default);</dd> 
<dt>1</dt> 
<dd>device is allowed to initiate PM state change, host is passive.</dd> </dl> <p>Note that interface Power Management is not compatible with device presence detection. A manual bus reset is needed on device hot-plug.</p> </dd> 
<dt><var>hint.siisch.</var><var>X</var><var>.sata_rev</var></dt> 
<dd>setting to nonzero value limits maximum SATA revision (speed). Values 1, 2 and 3 are respectively 1.5, 3 and 6Gbps.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This driver provides the CAM(4) subsystem with native access to the SATA ports of controller. Each SATA port is represented to CAM as a separate bus with 16 targets. Most of the bus-management details are handled by the SATA-specific transport of CAM. Connected ATA disks are handled by the ATA protocol disk peripheral driver ada(4). ATAPI devices are handled by the SCSI protocol peripheral drivers cd(4), da(4), sa(4), etc.</p>
<p>Driver features include support for Serial ATA and ATAPI devices, Port Multipliers (including FIS-based switching), hardware command queues (31 command per port), Native Command Queuing, SATA interface Power Management, device hot-plug and Message Signaled Interrupts.</p>
<p>The activity LEDs of the adapters supported by the <code>siis</code> driver can be controlled via the led(4) API for localization or status reporting purposes.</p> <h2>HARDWARE</h2>
<p>The <code>siis</code> driver supports the following controller chips:</p>

<ul> <li>SiI3124 (PCI-X 133MHz/64bit, 4 ports)</li> <li>SiI3131 (PCIe 1.0 x1, 1 port)</li> <li>SiI3132 (PCIe 1.0 x1, 2 ports)</li> <li>SiI3531 (PCIe 1.0 x1, 1 port)</li>
</ul> <h2>FILES</h2>
<dl> 
<dt>/dev/led/siisch*</dt> 
<dd>identification LED device nodes</dd>
</dl> <h2>SEE ALSO</h2>
<p>ada(4), ata(4), cam(4), cd(4), da(4), led(4), sa(4)</p> <h2>HISTORY</h2>
<p>The <code>siis</code> driver first appeared in FreeBSD 8.0.</p> <h2>AUTHORS</h2>
<p>Alexander Motin &lt;<a href="mailto:mav@FreeBSD.org">mav@FreeBSD.org</a>&gt;</p>
