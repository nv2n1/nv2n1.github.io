---
title: "smartpqi(4)"
name: "smartpqi"
section: "4"
letter: "s"
url: "/docs/linux/man/4-smartpqi/"
description: "smartpqi – Microchip Smart Storage SCSI driver"
---

<p>smartpqi – Microchip Smart Storage SCSI driver</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>modprobe smartpqi</code></td> <td>[<b>disable_device_id_wildcards=</b>{<b>0</b>|<b>1</b>}] [<b>disable_heartbeat=</b>{<b>0</b>|<b>1</b>}] [<b>disable_ctrl_shutdown=</b>{<b>0</b>|<b>1</b>}] [<b>lockup_action=</b>{<b>none</b>|<b>reboot</b>|<b>panic</b>}] [<b>expose_ld_first=</b>{<b>0</b>|<b>1</b>}] [<b>hide_vsep=</b>{<b>0</b>|<b>1</b>}] [<b>disable_managed_interrupts=</b>{<b>0</b>|<b>1</b>}] [<b>ctrl_ready_timeout=</b>{<b>0</b>|[<b>30</b>,<b>1800</b>]}]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>smartpqi</b> is a SCSI driver for Microchip Smart Storage controllers.</p> <h3>Supported <b><i>ioctl</i></b>() operations</h3>
<p>For compatibility with applications written for the <b><a href="/docs/linux/man/4-cciss/">cciss</a></b>(4) and <b><a href="/docs/linux/man/4-hpsa/">hpsa</a></b>(4) drivers, many, but not all of the <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operations supported by the <b>hpsa</b> driver are also supported by the <b>smartpqi</b> driver. The data structures used by these operations are described in the Linux kernel source file <i>include/linux/cciss_ioctl.h</i>.</p>
<dl> 
<dt><b>CCISS_DEREGDISK</b></dt> 
 
<dt><b>CCISS_REGNEWDISK</b></dt> 
 
<dt><b>CCISS_REGNEWD</b></dt> 
<dd>These operations all do exactly the same thing, which is to cause the driver to re-scan for new devices. This does exactly the same thing as writing to the <b>smartpqi</b>-specific host <i>rescan</i> attribute.</dd> 
<dt><b>CCISS_GETPCIINFO</b></dt> 
<dd>This operation returns the PCI domain, bus, device, and function and &quot;board ID&quot; (PCI subsystem ID).</dd> 
<dt><b>CCISS_GETDRIVVER</b></dt> 
<dd>This operation returns the driver version in four bytes, encoded as:</dd>
<dd><pre>(major_version &lt;&lt; 28) | (minor_version &lt;&lt; 24) |
        (release &lt;&lt; 16) | revision
    </pre> </dd></dl>
<dl> 
<dt><b>CCISS_PASSTHRU</b></dt> 
<dd>Allows BMIC and CISS commands to be passed through to the controller.</dd>
</dl> <h3>Boot options</h3>
<dl> 
<dt><b>disable_device_id_wildcards=</b>{<b>0</b>|<b>1</b>}</dt> 
<dd>Disables support for device ID wildcards. The default value is 0 (wildcards are enabled).</dd> 
<dt><b>disable_heartbeat=</b>{<b>0</b>|<b>1</b>}</dt> 
<dd>Disables support for the controller's heartbeat check. This parameter is used for debugging purposes. The default value is 0 (the controller's heartbeat check is enabled).</dd> 
<dt><b>disable_ctrl_shutdown=</b>{<b>0</b>|<b>1</b>}</dt> 
<dd>Disables support for shutting down the controller in the event of a controller lockup. The default value is 0 (controller will be shut down).</dd> 
<dt><b>lockup_action=</b>{<b>none</b>|<b>reboot</b>|<b>panic</b>}</dt> 
<dd>Specifies the action the driver takes when a controller lockup is detected. The default action is <b>none</b>. <table> <tr style="border-bottom-style: solid;"> <td>parameter</td> <td>action</td> </tr> <tr> <td><b>none</b></td> <td>take controller offline only</td> </tr> <tr> <td><b>reboot</b></td> <td>reboot the system</td> </tr> <tr> <td><b>panic</b></td> <td>panic the system</td> </tr> </table> </dd> 
<dt><b>expose_ld_first=</b>{<b>0</b>|<b>1</b>}</dt> 
<dd>This option exposes logical devices to the OS before physical devices. The default value is 0 (physical devices exposed first).</dd> 
<dt><b>hide_vsep=</b>{<b>0</b>|<b>1</b>}</dt> 
<dd>This option disables exposure of the virtual SEP to the OS. The default value is 0 (virtual SEP is exposed).</dd> 
<dt><b>disable_managed_interrupts=</b>{<b>0</b>|<b>1</b>}</dt> 
<dd>Disables driver utilization of Linux kernel managed interrupts for controllers. The managed interrupts feature automatically distributes interrupts to all available CPUs and assigns SMP affinity. The default value is 0 (managed interrupts enabled).</dd> 
<dt><b>ctrl_ready_timeout=</b>{<b>0</b>|[<b>30</b>,<b>1800</b>]}</dt> 
<dd>This option specifies the timeout in seconds for the driver to wait for the controller to be ready. The valid range is 0 or [<b>30</b>, <b>1800</b>]. The default value is 0, which causes the driver to use a timeout of 180 seconds.</dd>
</dl> <h2>FILES</h2> <h3>Device nodes</h3>
<p>Disk drives are accessed via the SCSI disk driver (<i>sd</i>), tape drives via the SCSI tape driver (<i>st</i>), and the RAID controller via the SCSI generic driver (<i>sg</i>), with device nodes named <i>/dev/sd</i>*, <i>/dev/st</i>*, and <i>/dev/sg</i>*, respectively.</p> <h3>SmartPQI-specific host attribute files in <b><i>/sys</i></b></h3>
<dl> 
<dt><i>/sys/class/scsi_host/host</i>*<i>/rescan</i></dt> 
<dd>The host <i>rescan</i> attribute is a write-only attribute. Writing to this attribute will cause the driver to scan for new, changed, or removed devices (e.g., hot-plugged tape drives, or newly configured or deleted logical volumes) and notify the SCSI mid-layer of any changes detected. Usually this action is triggered automatically by configuration changes, so the user should not normally have to write to this file. Doing so may be useful when hot-plugging devices such as tape drives or entire storage boxes containing pre-configured logical volumes.</dd> 
<dt><i>/sys/class/scsi_host/host</i>*<i>/lockup_action</i></dt> 
<dd>The host <i>lockup_action</i> attribute is a read/write attribute. This attribute will cause the driver to perform a specific action in the unlikely event that a controller lockup has been detected. See <b>OPTIONS</b> above for an explanation of the <i>lockup_action</i> values.</dd> 
<dt><i>/sys/class/scsi_host/host</i>*<i>/driver_version</i></dt> 
<dd>The <i>driver_version</i> attribute is read-only. This attribute contains the smartpqi driver version.</dd>
<dd>For example:</dd> 
 
<dd><pre>$ 
<b>cat /sys/class/scsi_host/host1/driver_version</b>
1.1.2-126
    </pre> </dd></dl>
<dl> 
<dt><i>/sys/class/scsi_host/host</i>*<i>/firmware_version</i></dt> 
<dd>The <i>firmware_version</i> attribute is read-only. This attribute contains the controller firmware version.</dd>
<dd>For example:</dd> 
 
<dd><pre>$ 
<b>cat /sys/class/scsi_host/host1/firmware_version</b>
1.29-112
    </pre> </dd></dl>
<dl> 
<dt><i>/sys/class/scsi_host/host</i>*<i>/model</i></dt> 
<dd>The <i>model</i> attribute is read-only. This attribute contains the product identification string of the controller.</dd>
<dd>For example:</dd> 
 
<dd><pre>$ 
<b>cat /sys/class/scsi_host/host1/model</b>
1100-16i
    </pre> </dd></dl>
<dl> 
<dt><i>/sys/class/scsi_host/host</i>*<i>/serial_number</i></dt> 
<dd>The <i>serial_number</i> attribute is read-only. This attribute contains the unique identification number of the controller.</dd>
<dd>For example:</dd> 
 
<dd><pre>$ 
<b>cat /sys/class/scsi_host/host1/serial_number</b>
6A316373777
    </pre> </dd></dl>
<dl> 
<dt><i>/sys/class/scsi_host/host</i>*<i>/vendor</i></dt> 
<dd>The <i>vendor</i> attribute is read-only. This attribute contains the vendor identification string of the controller.</dd>
<dd>For example:</dd> 
 
<dd><pre>$ 
<b>cat /sys/class/scsi_host/host1/vendor</b>
Adaptec
    </pre> </dd></dl>
<dl> 
<dt><i>/sys/class/scsi_host/host</i>*<i>/enable_stream_detection</i></dt> 
<dd>The <i>enable_stream_detection</i> attribute is read-write. This attribute enables/disables stream detection in the driver. Enabling stream detection can improve sequential write performance for ioaccel-enabled volumes. See the <b>ssd_smart_path_enabled</b> disk attribute section for details on ioaccel-enabled volumes. The default value is 1 (stream detection enabled).</dd>
<dd>Enable example:</dd> 
 
<dd><pre>$ 
<b>echo 1 &gt; /sys/class/scsi_host/host1/enable_stream_detection</b>
    </pre> </dd></dl>
<dl> 
<dt><i>/sys/class/scsi_host/host</i>*<i>/enable_r5_writes</i></dt> 
<dd>The <i>enable_r5_writes</i> attribute is read-write. This attribute enables/disables RAID 5 write operations for ioaccel-enabled volumes. Enabling can improve sequential write performance. See the <b>ssd_smart_path_enabled</b> disk attribute section for details on ioaccel-enabled volumes. The default value is 1 (RAID 5 writes enabled).</dd>
<dd>Enable example:</dd> 
 
<dd><pre>$ 
<b>echo 1 &gt; /sys/class/scsi_host/host1/enable_r5_writes</b>
    </pre> </dd></dl>
<dl> 
<dt><i>/sys/class/scsi_host/host</i>*<i>/enable_r6_writes</i></dt> 
<dd>The <i>enable_r6_writes</i> attribute is read-write. This attribute enables/disables RAID 6 write operations for ioaccel-enabled volumes. Enabling can improve sequential write performance. See the <b>ssd_smart_path_enabled</b> disk attribute section for details on ioaccel-enabled volumes. The default value is 1 (RAID 6 writes enabled).</dd>
<dd>Enable example:</dd> 
 
<dd><pre>$ 
<b>echo 1 &gt; /sys/class/scsi_host/host1/enable_r6_writes</b>
    </pre> </dd></dl> <h3>SmartPQI-specific disk attribute files in <b><i>/sys</i></b></h3>
<p>In the file specifications below, <i>c</i> stands for the number of the appropriate SCSI controller, <i>b</i> is the bus number, <i>t</i> the target number, and <i>l</i> is the logical unit number (LUN).</p>
<dl> 
<dt><i>/sys/class/scsi_disk/</i>c<i>:</i>b<i>:</i>t<i>:</i>l<i>/device/raid_level</i></dt> 
<dd>The <i>raid_level</i> attribute is read-only. This attribute contains the RAID level of the logical volume.</dd>
<dd>For example:</dd> 
 
<dd><pre>$ 
<b>cat /sys/class/scsi_disk/4:0:0:0/device/raid_level</b>
RAID 0
    </pre> </dd></dl>
<dl> 
<dt><i>/sys/class/scsi_disk/</i>c<i>:</i>b<i>:</i>t<i>:</i>l<i>/device/sas_address</i></dt> 
<dd>The <i>sas_address</i> attribute is read-only. This attribute contains the SAS address of the device.</dd>
<dd>For example:</dd> 
 
<dd><pre>$ 
<b>cat /sys/class/scsi_disk/1:0:3:0/device/sas_address</b>
0x5001173d028543a2
    </pre> </dd></dl>
<dl> 
<dt><i>/sys/class/scsi_disk/</i>c<i>:</i>b<i>:</i>t<i>:</i>l<i>/device/ssd_smart_path_enabled</i></dt> 
<dd>The <i>ssd_smart_path_enabled</i> attribute is read-only. This attribute is for ioaccel-enabled volumes. (Ioaccel is an alternative driver submission path that allows the driver to send I/O requests directly to backend SCSI devices, bypassing the controller firmware. This results in an increase in performance. This method is used for HBA disks and for logical volumes comprised of SSDs.) Contains 1 if ioaccel is enabled for the volume and 0 otherwise.</dd>
<dd>For example:</dd> 
 
<dd><pre>$ 
<b>cat /sys/class/scsi_disk/1:0:3:0/device/ssd_smart_path_enabled</b>
0
    </pre> </dd></dl>
<dl> 
<dt><i>/sys/class/scsi_disk/</i>c<i>:</i>b<i>:</i>t<i>:</i>l<i>/device/lunid</i></dt> 
<dd>The <i>lunid</i> attribute is read-only. This attribute contains the SCSI LUN ID for the device.</dd>
<dd>For example:</dd> 
 
<dd><pre>$ 
<b>cat /sys/class/scsi_disk/13:1:0:3/device/lunid</b>
0x0300004000000000
    </pre> </dd></dl>
<dl> 
<dt><i>/sys/class/scsi_disk/</i>c<i>:</i>b<i>:</i>t<i>:</i>l<i>/device/unique_id</i></dt> 
<dd>The <i>unique_id</i> attribute is read-only. This attribute contains a 16-byte ID that uniquely identifies the device within the controller.</dd>
<dd>For example:</dd> 
 
<dd><pre>$ 
<b>cat /sys/class/scsi_disk/13:1:0:3/device/unique_id</b>
600508B1001C6D4723A8E98D704FDB94
    </pre> </dd></dl>
<dl> 
<dt><i>/sys/class/scsi_disk/</i>c<i>:</i>b<i>:</i>t<i>:</i>l<i>/device/path_info</i></dt> 
<dd>The <i>path_info</i> attribute is read-only. This attribute contains the <i>c</i>:<i>b</i>:<i>t</i>:<i>l</i> of the device along with the device type and whether the device is Active or Inactive. If the device is an HBA device, <i>path_info</i> will also display the PORT, BOX, and BAY the device is plugged into.</dd>
<dd>For example:</dd> 
 
<dd><pre>$ 
<b>cat /sys/class/scsi_disk/13:1:0:3/device/path_info</b>
[13:1:0:3]    Direct-Access     Active
$ 
<b>cat /sys/class/scsi_disk/12:0:9:0/device/path_info</b>
[12:0:9:0]  Direct-Access   PORT: C1 BOX: 1 BAY: 14 Inactive
[12:0:9:0]  Direct-Access   PORT: C0 BOX: 1 BAY: 14 Active
    </pre> </dd></dl>
<dl> 
<dt><i>/sys/class/scsi_disk/</i>c<i>:</i>b<i>:</i>t<i>:</i>l<i>/device/raid_bypass_cnt</i></dt> 
<dd>The <i>raid_bypass_cnt</i> attribute is read-only. This attribute contains the number of I/O requests that have gone through the ioaccel path for ioaccel-enabled volumes. See the <b>ssd_smart_path_enabled</b> disk attribute section for details on ioaccel-enabled volumes.</dd>
<dd>For example:</dd> 
 
<dd><pre>$ 
<b>cat /sys/class/scsi_disk/13:1:0:3/device/raid_bypass_cnt</b>
0x300
    </pre> </dd></dl>
<dl> 
<dt><i>/sys/class/scsi_disk/</i>c<i>:</i>b<i>:</i>t<i>:</i>l<i>/device/sas_ncq_prio_enable</i></dt> 
<dd>The <i>sas_ncq_prio_enable</i> attribute is read/write. This attribute enables SATA NCQ priority support. This attribute works only when device has NCQ support and controller firmware can handle IO with NCQ priority attribute.</dd>
<dd>For example:</dd> 
 
<dd><pre>$ 
<b>echo 1 &gt; /sys/class/scsi_disk/13:1:0:3/device/sas_ncq_prio_enable</b>
    </pre> </dd></dl> <h2>VERSIONS</h2>
<p>The <b>smartpqi</b> driver was added in Linux 4.9.</p> <h2>NOTES</h2> <h3>Configuration</h3>
<p>To configure a Microchip Smart Storage controller, refer to the User Guide for the controller, which can be found by searching for the specific controller at <a href="https://www.microchip.com/design-centers/storage">https://www.microchip.com/design-centers/storage</a>.</p> <h2>HISTORY</h2>
<p><i>/sys/class/scsi_host/host*/version</i> was replaced by two sysfs entries:</p>
<dl> 
 
<dd><i>/sys/class/scsi_host/host*/driver_version</i></dd> 
 
<dd><i>/sys/class/scsi_host/host*/firmware_version</i></dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/4-cciss/">cciss</a></b>(4), <b><a href="/docs/linux/man/4-hpsa/">hpsa</a></b>(4), <b><a href="/docs/linux/man/4-sd/">sd</a></b>(4), <b><a href="/docs/linux/man/4-st/">st</a></b>(4), <b>sg</b>(4)</p>
<p><i>Documentation/ABI/testing/sysfs-bus-pci-devices-cciss</i> in the Linux kernel source tree.</p>
