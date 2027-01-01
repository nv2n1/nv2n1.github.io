---
title: "ahci(4)"
name: "ahci"
section: "4"
letter: "a"
url: "/docs/linux/man/4-ahci/"
description: "ahci – Serial ATA Advanced Host Controller Interface driver"
---

<p><code>ahci</code> – Serial ATA Advanced Host Controller Interface driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device pci device scbus device ahci</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ahci_load="YES"</code></pre><p>The following tunables are settable from the loader(8):</p><dl> 
<dt><var>hint.ahci.</var><var>X</var><var>.msi</var></dt> 
<dd>controls Message Signaled Interrupts (MSI) usage by the specified controller.  <dl> 
<dt>0</dt> 
<dd>MSI disabled;</dd> 
<dt>1</dt> 
<dd>single MSI vector used, if supported;</dd> 
<dt>2</dt> 
<dd>multiple MSI vectors used, if supported (default);</dd> </dl> </dd> 
<dt><var>hint.ahci.</var><var>X</var><var>.ccc</var></dt> 
<dd>controls Command Completion Coalescing (CCC) usage by the specified controller. Non-zero value enables CCC and defines maximum time (in ms), request can wait for interrupt, if there are some more requests present on controller queue. CCC reduces number of context switches on systems with many parallel requests, but it can decrease disk performance on some workloads due to additional command latency.</dd> 
<dt><var>hint.ahci.</var><var>X</var><var>.direct</var></dt> 
<dd>controls whether the driver should use direct command completion from interrupt thread(s), or queue them to CAM completion threads. Default value depends on number of MSI interrupts supported and number of implemented SATA ports.</dd> 
<dt><var>hint.ahcich.</var><var>X</var><var>.pm_level</var></dt> 
<dd>controls SATA interface Power Management for the specified channel, allowing some power to be saved at the cost of additional command latency. Possible values:  <dl> 
<dt>0</dt> 
<dd>interface Power Management is disabled (default);</dd> 
<dt>1</dt> 
<dd>device is allowed to initiate PM state change, host is passive;</dd> 
<dt>2</dt> 
<dd>host initiates PARTIAL PM state transition every time port becomes idle;</dd> 
<dt>3</dt> 
<dd>host initiates SLUMBER PM state transition every time port becomes idle.</dd> 
<dt>4</dt> 
<dd>driver initiates PARTIAL PM state transition 1ms after port becomes idle;</dd> 
<dt>5</dt> 
<dd>driver initiates SLUMBER PM state transition 125ms after port becomes idle.</dd> </dl> <p>Some controllers, such as ICH8, do not implement modes 2 and 3 with NCQ used. Because of artificial entering latency, performance degradation in modes 4 and 5 is much smaller then in modes 2 and 3.</p> <p>Note that interface Power Management complicates device presence detection. A manual bus reset/rescan may be needed after device hot-plug, unless hardware implements Cold Presence Detection.</p> </dd> 
<dt><var>hint.ahcich.</var><var>X</var><var>.sata_rev</var></dt> 
<dd>setting to nonzero value limits maximum SATA revision (speed). Values 1, 2 and 3 are respectively 1.5, 3 and 6Gbps.</dd> 
<dt><var>hw.ahci.force</var></dt> 
<dd>setting to nonzero value forces driver attach to some known AHCI-capable chips even if they are configured for legacy IDE emulation. Default is 1.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This driver provides the CAM(4) subsystem with native access to the SATA ports of AHCI-compatible controllers. Each SATA port found is represented to CAM as a separate bus with one target, or, if HBA supports Port Multipliers, 16 targets. Most of the bus-management details are handled by the SATA-specific transport of CAM. Connected ATA disks are handled by the ATA protocol disk peripheral driver ada(4). ATAPI devices are handled by the SCSI protocol peripheral drivers cd(4), da(4), sa(4), etc.</p>
<p>Driver features include support for Serial ATA and ATAPI devices, Port Multipliers (including FIS-based switching, when supported), hardware command queues (up to 32 commands per port), Native Command Queuing, SATA interface Power Management, device hot-plug and Message Signaled Interrupts.</p>
<p>Driver supports &quot;LED&quot; enclosure management messages, defined by the AHCI. When supported by hardware, it allows to control per-port activity, locate and fault LEDs via the led(4) API or emulated ses(4) device for localization and status reporting purposes. Supporting AHCI controllers may transmit that information to the backplane controllers via SGPIO interface. Backplane controllers interpret received statuses in some way (IBPI standard) to report them using present indicators.</p> <h2>HARDWARE</h2>
<p>The <code>ahci</code> driver supports AHCI compatible controllers having PCI class 1 (mass storage), subclass 6 (SATA) and programming interface 1 (AHCI).</p>
<p>Also, in cooperation with atamarvell and atajmicron drivers of ata(4), it supports AHCI part of legacy-PATA + AHCI-SATA combined controllers, such as JMicron JMB36x and Marvell 88SE61xx.</p>
<p>The <code>ahci</code> driver also supports AHCI devices that act as PCI bridges for nvme(4) using Intel Rapid Storage Technology (RST). To use the nvme(4) device, either one must set the SATA mode in the BIOS to AHCI (from RST), or one must accept the performance with RST enabled due to interrupt sharing. FreeBSD will automatically detect AHCI devices with this extension that are in RST mode. When that happens, <code>ahci</code> will attach nvme(4) children to the ahci(4) device.</p> <h2>FILES</h2>
<dl> 
<dt>/dev/led/ahci*.*.act</dt> 
<dd>activity LED device nodes</dd> 
<dt>/dev/led/ahci*.*.fault</dt> 
<dd>fault LED device nodes</dd> 
<dt>/dev/led/ahci*.*.locate</dt> 
<dd>locate LED device nodes</dd>
</dl> <h2>SYSCTL</h2>
<dl> 
<dt>dev.ahcich.X.disable_phy</dt> 
<dd>Set to 1 to disable the phy for the drive on channel X. Set to 0 to enable the phy. Useful for turning off troublemakers. Also useful for debugging when you need the ada drive to come and go.</dd>
</dl> <h2>SEE ALSO</h2>
<p>ada(4), ata(4), cam(4), cd(4), da(4), sa(4), ses(4)</p> <h2>HISTORY</h2>
<p>The <code>ahci</code> driver first appeared in FreeBSD 8.0.</p> <h2>AUTHORS</h2>
<p>Alexander Motin &lt;<a href="mailto:mav@FreeBSD.org">mav@FreeBSD.org</a>&gt;</p>
