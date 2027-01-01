---
title: "mly(4)"
name: "mly"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mly/"
description: "mly – Mylex AcceleRAID/eXtremeRAID family driver"
---

<p><code>mly</code> – Mylex AcceleRAID/eXtremeRAID family driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device pci device scbus device da device mly</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>mly_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mly</code> driver provides support for Mylex AcceleRAID and eXtremeRAID-family PCI to SCSI RAID controllers with version 6.00 and later firmware.</p>
<p>Logical devices (array drives) attached to the controller are presented to the SCSI subsystem as though they were direct-access devices on a virtual SCSI bus. Physical devices which are not claimed by a logical device are presented on SCSI channels which match the physical channels on the controller.</p> <h2>HARDWARE</h2>
<p>Controllers supported by the <code>mly</code> driver include:</p>

<ul> <li>Mylex AcceleRAID 160</li> <li>Mylex AcceleRAID 170</li> <li>Mylex AcceleRAID 352</li> <li>Mylex eXtremeRAID 2000</li> <li>Mylex eXtremeRAID 3000</li>
</ul>
<p>Compatible Mylex controllers not listed should work, but have not been verified.</p> <h2>DIAGNOSTICS</h2> <h3>Controller initialisation phase</h3>
<dl> 
<dt>mly%d: controller initialisation started</dt> 
 
<dt>mly%d: initialisation complete</dt> 
<dd> <p>The controller firmware has started initialisation. Normally this process is performed by the controller BIOS, but the driver may need to do this in cases where the BIOS has failed, or is not compatible (e.g. on non-x86 systems).</p> </dd> 
<dt>mly%d: drive spinup in progress</dt> 
<dd> <p>Drive startup is in progress; this may take several minutes.</p> </dd> 
<dt>mly%d: mirror race recovery failed, one or more drives offline</dt> 
 
<dt>mly%d: mirror race recovery in progress</dt> 
 
<dt>mly%d: mirror race recovery on a critical drive</dt> 
<dd> <p>These error codes are undocumented.</p> </dd> 
<dt>mly%d: FATAL MEMORY PARITY ERROR</dt> 
<dd> <p>Firmware detected a fatal memory error; the driver will not attempt to attach to this controller.</p> </dd> 
<dt>mly%d: unknown initialisation code %x</dt> 
<dd> <p>An unknown error occurred during initialisation; it will be ignored.</p> </dd>
</dl> <h3>Driver initialisation/shutdown phase</h3>
<dl> 
<dt>mly%d: can't enable busmaster feature</dt> 
 
<dt>mly%d: memory window not available</dt> 
 
<dt>mly%d: can't allocate register window</dt> 
 
<dt>mly%d: can't allocate interrupt</dt> 
 
<dt>mly%d: can't set up interrupt</dt> 
<dd> <p>The system's PCI BIOS has not correctly configured the controller's PCI interface; initialisation has failed and the driver will not attach to this controller.</p> </dd> 
<dt>mly%d: can't allocate parent DMA tag</dt> 
 
<dt>mly%d: can't allocate buffer DMA tag</dt> 
 
<dt>mly%d: can't allocate command packet DMA tag</dt> 
 
<dt>mly%d: can't allocate scatter/gather DMA tag</dt> 
 
<dt>mly%d: can't allocate s/g table</dt> 
 
<dt>mly%d: can't allocate memory mailbox DMA tag</dt> 
 
<dt>mly%d: can't allocate memory mailbox</dt> 
<dd> <p>A resource allocation error occurred while initialising the driver; initialisation has failed and the driver will not attach to this controller.</p> </dd> 
<dt>mly%d: BTL rescan result corrupted</dt> 
<dd> <p>The results of a scan for an attached device were corrupted. One or more devices may not be correctly reported.</p> </dd> 
<dt>mly%d: flushing cache...</dt> 
<dd> <p>The controller cache is being flushed prior to detach or shutdown.</p> </dd>
</dl> <h3>Operational diagnostics</h3>
<dl> 
<dt>mly%d: physical device %d:%d online</dt> 
 
<dt>mly%d: physical device %d:%d standby</dt> 
 
<dt>mly%d: physical device %d:%d automatic rebuild started</dt> 
 
<dt>mly%d: physical device %d:%d manual rebuild started</dt> 
 
<dt>mly%d: physical device %d:%d rebuild completed</dt> 
 
<dt>mly%d: physical device %d:%d rebuild cancelled</dt> 
 
<dt>mly%d: physical device %d:%d rebuild failed for unknown reasons</dt> 
 
<dt>mly%d: physical device %d:%d rebuild failed due to new physical device</dt> 
 
<dt>mly%d: physical device %d:%d rebuild failed due to logical drive failure</dt> 
 
<dt>mly%d: physical device %d:%d found</dt> 
 
<dt>mly%d: physical device %d:%d gone</dt> 
 
<dt>mly%d: physical device %d:%d unconfigured</dt> 
 
<dt>mly%d: physical device %d:%d expand capacity started</dt> 
 
<dt>mly%d: physical device %d:%d expand capacity completed</dt> 
 
<dt>mly%d: physical device %d:%d expand capacity failed</dt> 
 
<dt>mly%d: physical device %d:%d parity error</dt> 
 
<dt>mly%d: physical device %d:%d soft error</dt> 
 
<dt>mly%d: physical device %d:%d miscellaneous error</dt> 
 
<dt>mly%d: physical device %d:%d reset</dt> 
 
<dt>mly%d: physical device %d:%d active spare found</dt> 
 
<dt>mly%d: physical device %d:%d warm spare found</dt> 
 
<dt>mly%d: physical device %d:%d initialization started</dt> 
 
<dt>mly%d: physical device %d:%d initialization completed</dt> 
 
<dt>mly%d: physical device %d:%d initialization failed</dt> 
 
<dt>mly%d: physical device %d:%d initialization cancelled</dt> 
 
<dt>mly%d: physical device %d:%d write recovery failed</dt> 
 
<dt>mly%d: physical device %d:%d scsi bus reset failed</dt> 
 
<dt>mly%d: physical device %d:%d double check condition</dt> 
 
<dt>mly%d: physical device %d:%d device cannot be accessed</dt> 
 
<dt>mly%d: physical device %d:%d gross error on scsi processor</dt> 
 
<dt>mly%d: physical device %d:%d bad tag from device</dt> 
 
<dt>mly%d: physical device %d:%d command timeout</dt> 
 
<dt>mly%d: physical device %d:%d system reset</dt> 
 
<dt>mly%d: physical device %d:%d busy status or parity error</dt> 
 
<dt>mly%d: physical device %d:%d host set device to failed state</dt> 
 
<dt>mly%d: physical device %d:%d selection timeout</dt> 
 
<dt>mly%d: physical device %d:%d scsi bus phase error</dt> 
 
<dt>mly%d: physical device %d:%d device returned unknown status</dt> 
 
<dt>mly%d: physical device %d:%d device not ready</dt> 
 
<dt>mly%d: physical device %d:%d device not found at startup</dt> 
 
<dt>mly%d: physical device %d:%d COD write operation failed</dt> 
 
<dt>mly%d: physical device %d:%d BDT write operation failed</dt> 
 
<dt>mly%d: physical device %d:%d missing at startup</dt> 
 
<dt>mly%d: physical device %d:%d start rebuild failed due to physical drive too small</dt> 
 
<dt>mly%d: physical device %d:%d sense data received</dt> 
 
<dt>mly%d: sense key %d asc %02x ascq %02x</dt> 
 
<dt>mly%d: info %4D csi %4D</dt> 
 
<dt>mly%d: physical device %d:%d offline</dt> 
 
<dt>mly%d: sense key %d asc %02x ascq %02x</dt> 
 
<dt>mly%d: info %4D csi %4D</dt> 
<dd> <p>The reported event refers to the physical device at the given channel:target address.</p> </dd> 
<dt>mly%d: logical device %d (%s) consistency check started</dt> 
 
<dt>mly%d: logical device %d (%s) consistency check completed</dt> 
 
<dt>mly%d: logical device %d (%s) consistency check cancelled</dt> 
 
<dt>mly%d: logical device %d (%s) consistency check completed with errors</dt> 
 
<dt>mly%d: logical device %d (%s) consistency check failed due to logical drive failure</dt> 
 
<dt>mly%d: logical device %d (%s) consistency check failed due to physical device failure</dt> 
 
<dt>mly%d: logical device %d (%s) automatic rebuild started</dt> 
 
<dt>mly%d: logical device %d (%s) manual rebuild started</dt> 
 
<dt>mly%d: logical device %d (%s) rebuild completed</dt> 
 
<dt>mly%d: logical device %d (%s) rebuild cancelled</dt> 
 
<dt>mly%d: logical device %d (%s) rebuild failed for unknown reasons</dt> 
 
<dt>mly%d: logical device %d (%s) rebuild failed due to new physical device</dt> 
 
<dt>mly%d: logical device %d (%s) rebuild failed due to logical drive failure</dt> 
 
<dt>mly%d: logical device %d (%s) offline</dt> 
 
<dt>mly%d: logical device %d (%s) critical</dt> 
 
<dt>mly%d: logical device %d (%s) online</dt> 
 
<dt>mly%d: logical device %d (%s) initialization started</dt> 
 
<dt>mly%d: logical device %d (%s) initialization completed</dt> 
 
<dt>mly%d: logical device %d (%s) initialization cancelled</dt> 
 
<dt>mly%d: logical device %d (%s) initialization failed</dt> 
 
<dt>mly%d: logical device %d (%s) found</dt> 
 
<dt>mly%d: logical device %d (%s) gone</dt> 
 
<dt>mly%d: logical device %d (%s) expand capacity started</dt> 
 
<dt>mly%d: logical device %d (%s) expand capacity completed</dt> 
 
<dt>mly%d: logical device %d (%s) expand capacity failed</dt> 
 
<dt>mly%d: logical device %d (%s) bad block found</dt> 
 
<dt>mly%d: logical device %d (%s) size changed</dt> 
 
<dt>mly%d: logical device %d (%s) type changed</dt> 
 
<dt>mly%d: logical device %d (%s) bad data block found</dt> 
 
<dt>mly%d: logical device %d (%s) read of data block in bdt</dt> 
 
<dt>mly%d: logical device %d (%s) write back data for disk block lost</dt> 
<dd> <p>The event report will include the name of the SCSI device which has attached to the device if possible.</p> </dd> 
<dt>mly%d: enclosure %d fan %d failed</dt> 
 
<dt>mly%d: enclosure %d fan %d ok</dt> 
 
<dt>mly%d: enclosure %d fan %d not present</dt> 
 
<dt>mly%d: enclosure %d power supply %d failed</dt> 
 
<dt>mly%d: enclosure %d power supply %d ok</dt> 
 
<dt>mly%d: enclosure %d power supply %d not present</dt> 
 
<dt>mly%d: enclosure %d temperature sensor %d failed</dt> 
 
<dt>mly%d: enclosure %d temperature sensor %d critical</dt> 
 
<dt>mly%d: enclosure %d temperature sensor %d ok</dt> 
 
<dt>mly%d: enclosure %d temperature sensor %d not present</dt> 
 
<dt>mly%d: enclosure %d unit %d access critical</dt> 
 
<dt>mly%d: enclosure %d unit %d access ok</dt> 
 
<dt>mly%d: enclosure %d unit %d access offline</dt> 
<dd> <p>These events refer to external enclosures by number. The driver does not attempt to name the enclosures.</p> </dd> 
<dt>mly%d: controller cache write back error</dt> 
 
<dt>mly%d: controller battery backup unit found</dt> 
 
<dt>mly%d: controller battery backup unit charge level low</dt> 
 
<dt>mly%d: controller battery backup unit charge level ok</dt> 
 
<dt>mly%d: controller installation aborted</dt> 
 
<dt>mly%d: controller mirror race recovery in progress</dt> 
 
<dt>mly%d: controller mirror race on critical drive</dt> 
 
<dt>mly%d: controller memory soft ecc error</dt> 
 
<dt>mly%d: controller memory hard ecc error</dt> 
 
<dt>mly%d: controller battery backup unit failed</dt> 
<dd> <p>These events report controller status changes.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>The <code>mly</code> driver was written by Michael Smith &lt;<a href="mailto:msmith@FreeBSD.org">msmith@FreeBSD.org</a>&gt;.</p>
<p>This manual page was written by Michael Smith &lt;<a href="mailto:msmith@FreeBSD.org">msmith@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>The driver does not yet provide an external management interface.</p>
<p>Enclosures are not named or otherwise identified in event messages.</p>
