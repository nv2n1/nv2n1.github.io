---
title: "mrsas(4)"
name: "mrsas"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mrsas/"
description: "mrsas – LSI MegaRAID 6Gb/s and 12Gb/s SAS+SATA RAID controller driver"
---

<p><code>mrsas</code> – LSI MegaRAID 6Gb/s and 12Gb/s SAS+SATA RAID controller driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device pci device mrsas</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>mrsas_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mrsas</code> driver will detect LSI's next generation (6Gb/s and 12Gb/s) PCI Express SAS/SATA RAID controllers. See the <code>HARDWARE</code> section for the supported devices list. A disk (virtual disk/physical disk) attached to the <code>mrsas</code> driver will be visible to the user through camcontrol(8) as /dev/da? device nodes. A simple management interface is also provided on a per-controller basis via the /dev/mrsas? device node.</p>
<p>The <code>mrsas</code> name is derived from the phrase &quot;MegaRAID SAS HBA&quot;, which is substantially different than the old &quot;MegaRAID&quot; Driver mfi(4) which does not connect targets to the cam(4) layer and thus requires a new driver which attaches targets to the cam(4) layer. Older MegaRAID controllers are supported by mfi(4) and will not work with <code>mrsas</code>, but both the mfi(4) and <code>mrsas</code> drivers can detect and manage the LSI MegaRAID SAS 2208/2308/3008/3108 series of controllers.</p>
<p>The device.hints(5) option is provided to tune the <code>mrsas</code> driver's behavior for LSI MegaRAID SAS 2208/2308/3008/3108 controllers. By default, the mfi(4) driver will detect these controllers. See the <code>PRIORITY</code> section to know more about driver priority for MR-Fusion devices.</p>
<p><code>mrsas</code> will provide a priority of (-30) (between <code>BUS_PROBE_DEFAULT</code> and <code>BUS_PROBE_LOW_PRIORITY</code>) at probe call for device id's 0x005B, 0x005D, and 0x005F so that <code>mrsas</code> does not take control of these devices without user intervention.</p>
<p>Solid-state drives (SSD) get ATA TRIM support with <code>mrsas</code> if underlying adapter allows it. This may require configuring SSD as Non-RAID drive rather then JBOD virtual mode.</p> <h2>HARDWARE</h2>
<p>The <code>mrsas</code> driver supports the following hardware:</p>
<p>[ Thunderbolt 6Gb/s MR controller ]</p>
<ul> <li>LSI MegaRAID SAS 9265</li> <li>LSI MegaRAID SAS 9266</li> <li>LSI MegaRAID SAS 9267</li> <li>LSI MegaRAID SAS 9270</li> <li>LSI MegaRAID SAS 9271</li> <li>LSI MegaRAID SAS 9272</li> <li>LSI MegaRAID SAS 9285</li> <li>LSI MegaRAID SAS 9286</li> <li>DELL PERC H810</li> <li>DELL PERC H710/P</li>
</ul>
<p>[ Invader/Fury 12Gb/s MR controller ]</p>
<ul> <li>LSI MegaRAID SAS 9380</li> <li>LSI MegaRAID SAS 9361</li> <li>LSI MegaRAID SAS 9341</li> <li>DELL PERC H830</li> <li>DELL PERC H730/P</li> <li>DELL PERC H330</li>
</ul> <h2>CONFIGURATION</h2>
<p>To disable Online Controller Reset(OCR) for a specific <code>mrsas</code> driver instance, set the following tunable value in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p> <pre>dev.mrsas.X.disable_ocr=1</pre> <p>where X is the adapter number.</p>
<p>To change the I/O timeout value for a specific <code>mrsas</code> driver instance, set the following tunable value in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p> <pre>dev.mrsas.X.mrsas_io_timeout=NNNNNN</pre> <p>where NNNNNN is the timeout value in milli-seconds.</p>
<p>To change the firmware fault check timer value for a specific <code>mrsas</code> driver instance, set the following tunable value in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p> <pre>dev.mrsas.X.mrsas_fw_fault_check_delay=NN</pre> <p>where NN is the fault check delay value in seconds.</p>
<p>The current number of active I/O commands is shown in the <var>dev.mrsas.X.fw_outstanding</var> <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable.</p> <h2>DEBUGGING</h2>
<p>To enable debugging prints from the <code>mrsas</code> driver, set the <var>hw.mrsas.X.debug_level</var> variable, where X is the adapter number, either in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5) or via <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8). The following bits have the described effects:</p> <dl> 
<dt>0x01</dt> 
<dd>Enable informational prints.</dd> 
<dt>0x02</dt> 
<dd>Enable tracing prints.</dd> 
<dt>0x04</dt> 
<dd>Enable prints for driver faults.</dd> 
<dt>0x08</dt> 
<dd>Enable prints for OCR and I/O timeout.</dd> 
<dt>0x10</dt> 
<dd>Enable prints for AEN events.</dd>
</dl> <h2>PRIORITY</h2>
<p>The <code>mrsas</code> driver will always set a default (-30) priority in the PCI subsystem for selection of MR-Fusion cards. (It is between <code>BUS_PROBE_DEFAULT</code> and <code>BUS_PROBE_LOW_PRIORITY</code>). MR-Fusion Controllers include all cards with the Device IDs - 0x005B, 0x005D, 0x005F.</p>
<p>The mfi(4) driver will set a priority of either <code>BUS_PROBE_DEFAULT</code> or <code>BUS_PROBE_LOW_PRIORITY</code> (depending on the device.hints setting) in the PCI subsystem for selection of MR-Fusion cards. With the above design in place, the mfi(4) driver will attach to a MR-Fusion card given that it has a higher priority than <code>mrsas</code>.</p>
<p>Using /boot/device.hints (as mentioned below), the user can provide a preference for the <code>mrsas</code> driver to detect a MR-Fusion card instead of the mfi(4) driver.</p>
<p><code>hw.mfi.mrsas_enable=&quot;1&quot;</code></p>
<p>At boot time, the mfi(4) driver will get priority to detect MR-Fusion controllers by default. Before changing this default driver selection policy, LSI advises users to understand how the driver selection policy works. LSI's policy is to provide priority to the mfi(4) driver to detect MR-Fusion cards, but allow for the ability to choose the <code>mrsas</code> driver to detect MR-Fusion cards.</p>
<p>LSI recommends setting hw.mfi.mrsas_enable=&quot;0&quot; for customers who are using the older mfi(4) driver and do not want to switch to <code>mrsas</code>. For those customers who are using a MR-Fusion controller for the first time, LSI recommends using the <code>mrsas</code> driver and setting hw.mfi.mrsas_enable=&quot;1&quot;.</p>
<p>Changing the default behavior is well tested under most conditions, but unexpected behavior may pop up if more complex and unrealistic operations are executed by switching between the mfi(4) and <code>mrsas</code> drivers for MR-Fusion. Switching drivers is designed to happen only one time. Although multiple switching is possible, it is not recommended. The user should decide from <code>Start of Day</code> which driver they want to use for the MR-Fusion card.</p>
<p>The user may see different device names when switching from mfi(4) to <code>mrsas</code>. This behavior is <code>Functions As Designed</code> and the user needs to change the <a href="/docs/linux/man/5-fstab/">fstab</a>(5) entry manually if they are doing any experiments with mfi(4) and <code>mrsas</code> interoperability.</p> <h2>FILES</h2>
<dl> 
<dt>/dev/da?</dt> 
<dd>array/logical disk interface</dd> 
<dt>/dev/mrsas?</dt> 
<dd>management interface</dd>
</dl> <h2>SEE ALSO</h2>
<p>cam(4), mfi(4), pci(4), device.hints(5), camcontrol(8)</p> <h2>HISTORY</h2>
<p>The <code>mrsas</code> driver first appeared in FreeBSD 10.1.</p>
<p><code>mfi Driver:</code> mfi(4) is the old FreeBSD driver which started with support for Gen-1 Controllers and was extended to support up to MR-Fusion (Device ID = 0x005B, 0x005D, 0x005F).</p>
<p><code>mrsas Driver:</code> <code>mrsas</code> is the new driver reworked by LSI which supports Thunderbolt and onward products. The SAS+SATA RAID controller with device id 0x005b is referred to as the Thunderbolt controller throughout this man page.</p>
<p><code>cam aware HBA drivers:</code> FreeBSD has a cam(4) layer which attaches storage devices and provides a common access mechanism to storage controllers and attached devices. The <code>mrsas</code> driver is cam(4) aware and devices associated with <code>mrsas</code> can be seen using camcontrol(8). The mfi(4) driver does not understand the cam(4) layer and it directly associates storage disks to the block layer.</p><p><code>Thunderbolt Controller:</code> This is the 6Gb/s MegaRAID HBA card which has device id 0x005B.</p>
<p><code>Invader Controller:</code> This is 12Gb/s MegaRAID HBA card which has device id 0x005D.</p>
<p><code>Fury Controller:</code> This is the 12Gb/s MegaRAID HBA card which has device id 0x005F.</p> <h2>AUTHORS</h2>
<p>The <code>mrsas</code> driver and this manual page were written by Kashyap Desai &lt;<a href="mailto:Kashyap.Desai@lsi.com">Kashyap.Desai@lsi.com</a>&gt;.</p> <h2>TODO</h2>
<p>The driver does not support big-endian architectures at this time.</p>
<p>The driver does not support alias for device name (it is required when the user switches between two drivers and does not want to edit /etc/fstab manually).</p>
<p>The <code>mrsas</code> driver exposes devices as /dev/da?, whereas mfi(4) exposes devices as /dev/mfid?.</p>
<p><code>mrsas</code> does not support the Linux Emulator interface.</p>
<p><code>mrsas</code> will not work with mfiutil(8).</p>
