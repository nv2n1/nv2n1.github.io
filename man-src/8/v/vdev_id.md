---
title: "vdev_id(8)"
name: "vdev_id"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vdev_id/"
description: "vdev_id – generate user-friendly names for JBOD disks"
---

<p><code>vdev_id</code> – generate user-friendly names for JBOD disks</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>vdev_id</code></td> <td><code>-d</code> <var>dev</var> <code>-c</code> <var>config_file</var> <code>-g</code> <b>sas_direct</b>|<b>sas_switch</b>|<b>scsi</b> <code>-m</code> <code>-p</code> <var>phys_per_port</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>vdev_id</code> is an udev helper which parses vdev_id.conf(5) to map a physical path in a storage topology to a channel name. The channel name is combined with a disk enclosure slot number to create an alias that reflects the physical location of the drive. This is particularly helpful when it comes to tasks like replacing failed drives. Slot numbers may also be remapped in case the default numbering is unsatisfactory. The drive aliases will be created as symbolic links in /dev/disk/by-vdev.</p>
<p>The currently supported topologies are <b>sas_direct</b>, <b>sas_switch</b>, and <b>scsi</b>. A multipath mode is supported in which dm-mpath devices are handled by examining the first running component disk as reported by the driver. In multipath mode the configuration file should contain a channel definition with the same name for each path to a given enclosure.</p>
<p><code>vdev_id</code> also supports creating aliases based on existing udev links in the /dev hierarchy using the <b>alias</b> configuration file keyword. See vdev_id.conf(5) for details.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-d</code> <var>device</var></dt> 
<dd>The device node to classify, like /dev/sda.</dd> 
<dt><code>-c</code> <var>config_file</var></dt> 
<dd>Specifies the path to an alternate configuration file. The default is /etc/zfs/vdev_id.conf.</dd> 
<dt><code>-g</code> <b>sas_direct</b>|<b>sas_switch</b>|<b>scsi</b></dt> 
<dd>Identifies a physical topology that governs how physical paths are mapped to channels: <dl> 
<dt><b>sas_direct</b> and <b>scsi</b></dt> 
<dd>channels are uniquely identified by a PCI slot and HBA port number</dd> 
<dt><b>sas_switch</b></dt> 
<dd>channels are uniquely identified by a SAS switch port number</dd> </dl> </dd> 
<dt><code>-m</code></dt> 
<dd>Only handle dm-multipath devices. If specified, examine the first running component disk of a dm-multipath device as provided by the driver to determine the physical path.</dd> 
<dt><code>-p</code> <var>phys_per_port</var></dt> 
<dd>Specifies the number of PHY devices associated with a SAS HBA port or SAS switch port. <code>vdev_id</code> internally uses this value to determine which HBA or switch port a device is connected to. The default is <b>4</b>.</dd> 
<dt><code>-h</code></dt> 
<dd>Print a usage summary.</dd>
</dl> <h2>SEE ALSO</h2>
<p>vdev_id.conf(5)</p>
