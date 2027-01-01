---
title: "mvs(4)"
name: "mvs"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mvs/"
description: "mvs – Marvell Serial ATA Host Controller driver"
---

<p><code>mvs</code> – Marvell Serial ATA Host Controller driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device pci device scbus device mvs</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>mvs_load="YES"</code></pre><p>The following tunables are settable from the loader(8):</p><dl> 
<dt><var>hint.mvs.</var><var>X</var><var>.msi</var></dt> 
<dd>controls Message Signaled Interrupts (MSI) usage by the specified controller.</dd> 
<dt><var>hint.mvs.</var><var>X</var><var>.ccc</var></dt> 
<dd>controls Command Completion Coalescing (CCC) usage by the specified controller. Non-zero value enables CCC and defines maximum time (in us), request can wait for interrupt. CCC reduces number of context switches on systems with many parallel requests, but it can decrease disk performance on some workloads due to additional command latency.</dd> 
<dt><var>hint.mvs.</var><var>X</var><var>.cccc</var></dt> 
<dd>defines number of completed commands for CCC, which trigger interrupt without waiting for specified coalescing timeout.</dd> 
<dt><var>hint.mvsch.</var><var>X</var><var>.pm_level</var></dt> 
<dd>controls SATA interface Power Management for the specified channel, allowing some power to be saved at the cost of additional command latency. Possible values:  <dl> 
<dt>0</dt> 
<dd>interface Power Management is disabled (default);</dd> 
<dt>1</dt> 
<dd>device is allowed to initiate PM state change, host is passive;</dd> 
<dt>4</dt> 
<dd>driver initiates PARTIAL PM state transition 1ms after port becomes idle;</dd> 
<dt>5</dt> 
<dd>driver initiates SLUMBER PM state transition 125ms after port becomes idle.</dd> </dl> <p>Note that interface Power Management is not compatible with device presence detection. A manual bus reset is needed on device hot-plug.</p> </dd> 
<dt><var>hint.mvsch.</var><var>X</var><var>.sata_rev</var></dt> 
<dd>setting to nonzero value limits maximum SATA revision (speed). Values 1, 2 and 3 are respectively 1.5, 3 and 6Gbps.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This driver provides the CAM(4) subsystem with native access to the SATA ports of several generations (Gen-I/II/IIe) of Marvell SATA controllers. Each SATA port found is represented to CAM as a separate bus with one target, or, if HBA supports Port Multipliers (Gen-II/IIe), 16 targets. Most of the bus-management details are handled by the SATA-specific transport of CAM. Connected ATA disks are handled by the ATA protocol disk peripheral driver ada(4). ATAPI devices are handled by the SCSI protocol peripheral drivers cd(4), da(4), sa(4), etc.</p>
<p>Driver features include support for Serial ATA and ATAPI devices, Port Multipliers (including FIS-based switching, when supported), hardware command queues (up to 31 command per port), Native Command Queuing, SATA interface Power Management, device hot-plug and Message Signaled Interrupts.</p> <h2>HARDWARE</h2>
<p>The <code>mvs</code> driver supports the following controllers:</p>
<p>Gen-I (SATA 1.5Gbps):</p>
<ul> <li>88SX5040</li> <li>88SX5041</li> <li>88SX5080</li> <li>88SX5081</li>
</ul>
<p>Gen-II (SATA 3Gbps, NCQ, PMP):</p>
<ul> <li>88SX6040</li> <li>88SX6041 (including Adaptec 1420SA)</li> <li>88SX6080</li> <li>88SX6081</li>
</ul>
<p>Gen-IIe (SATA 3Gbps, NCQ, PMP with FBS):</p>
<ul> <li>88SX6042</li> <li>88SX7042 (including Adaptec 1430SA)</li> <li>88F5182 SoC</li> <li>88F6281 SoC</li> <li>MV78100 SoC</li>
</ul>
<p>Note, that this hardware supports command queueing and FIS-based switching only for ATA DMA commands. ATAPI and non-DMA ATA commands executed one by one for each port.</p> <h2>SEE ALSO</h2>
<p>ada(4), ata(4), cam(4), cd(4), da(4), sa(4)</p> <h2>HISTORY</h2>
<p>The <code>mvs</code> driver first appeared in FreeBSD 8.1.</p> <h2>AUTHORS</h2>
<p>Alexander Motin &lt;<a href="mailto:mav@FreeBSD.org">mav@FreeBSD.org</a>&gt;</p>
