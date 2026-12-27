---
title: "vdev_id.conf(5)"
name: "vdev_id-conf"
section: "5"
letter: "v"
url: "/docs/linux/man/5-vdev_id-conf/"
description: "vdev_id.conf – configuration file for vdev_id(8)"
---

<p><code>vdev_id.conf</code> – configuration file for vdev_id(8)</p> <h2>DESCRIPTION</h2>
<p><code>vdev_id.conf</code> is the configuration file for vdev_id(8). It controls the default behavior of vdev_id(8) while it is mapping a disk device name to an alias.</p>
<p>The <code>vdev_id.conf</code> file uses a simple format consisting of a keyword followed by one or more values on a single line. Any line not beginning with a recognized keyword is ignored. Comments may optionally begin with a hash character.</p>
<p>The following keywords and values are used.</p>
<dl> 
<dt><b>alias</b> <var>name</var> <var>devlink</var></dt> 
<dd>Maps a device link in the /dev directory hierarchy to a new device name. The udev rule defining the device link must have run prior to vdev_id(8). A defined alias takes precedence over a topology-derived name, but the two naming methods can otherwise coexist. For example, one might name drives in a JBOD with the <b>sas_direct</b> topology while naming an internal L2ARC device with an alias. <p><var>name</var> is the name of the link to the device that will by created under /dev/disk/by-vdev.</p> <p><var>devlink</var> is the name of the device link that has already been defined by udev. This may be an absolute path or the base filename.</p> </dd> 
<dt><b>channel</b> [<var>pci_slot</var>] <var>port</var> <var>name</var></dt> 
<dd>Maps a physical path to a channel name (typically representing a single disk enclosure).</dd> 
<dt><b>enclosure_symlinks</b> <b>yes</b>|<b>no</b></dt> 
<dd>Additionally create /dev/by-enclosure symlinks to the disk enclosure <i>sg</i> devices using the naming scheme from vdev_id.conf. <b>enclosure_symlinks</b> is only allowed for <b>sas_direct</b> mode.</dd> 
<dt><b>enclosure_symlinks_prefix</b> <var>prefix</var></dt> 
<dd>Specify the prefix for the enclosure symlinks in the form /dev/by-enclosure/⟨<var>prefix</var>⟩-⟨<var>channel</var>⟩⟨<var>num</var>⟩ <p>Defaults to “<i>enc</i>”.</p> </dd> 
<dt><b>slot</b> <var>prefix</var> <var>new</var> [<var>channel</var>]</dt> 
<dd>Maps a disk slot number as reported by the operating system to an alternative slot number. If the <var>channel</var> parameter is specified then the mapping is only applied to slots in the named channel, otherwise the mapping is applied to all channels. The first-specified <var>slot</var> rule that can match a slot takes precedence. Therefore a channel-specific mapping for a given slot should generally appear before a generic mapping for the same slot. In this way a custom mapping may be applied to a particular channel and a default mapping applied to the others.</dd> 
<dt><b>zpad_slot</b> <var>digits</var></dt> 
<dd>Pad slot numbers with zeros to make them <var>digits</var> long, which can help to make disk names a consistent length and easier to sort.</dd> 
<dt><b>multipath</b> <b>yes</b>|<b>no</b></dt> 
<dd>Specifies whether vdev_id(8) will handle only dm-multipath devices. If set to <b>yes</b> then vdev_id(8) will examine the first running component disk of a dm-multipath device as provided by the driver command to determine the physical path.</dd> 
<dt><b>topology</b> <b>sas_direct</b>|<b>sas_switch</b>|<b>scsi</b></dt> 
<dd>Identifies a physical topology that governs how physical paths are mapped to channels: <dl> 
<dt><b>sas_direct</b> and <b>scsi</b></dt> 
<dd>channels are uniquely identified by a PCI slot and HBA port number</dd> 
<dt><b>sas_switch</b></dt> 
<dd>channels are uniquely identified by a SAS switch port number</dd> </dl> </dd> 
<dt><b>phys_per_port</b> <var>num</var></dt> 
<dd>Specifies the number of PHY devices associated with a SAS HBA port or SAS switch port. vdev_id(8) internally uses this value to determine which HBA or switch port a device is connected to. The default is <b>4</b>.</dd> 
<dt><b>slot</b> <b>bay</b>|<b>phy</b>|<b>port</b>|<b>id</b>|<b>lun</b>|<b>bay_lun</b>|<b>ses</b></dt> 
<dd>Specifies from which element of a SAS identifier the slot number is taken. The default is <b>bay</b>: <dl> 
<dt><b>bay</b></dt> 
<dd>read the slot number from the bay identifier.</dd> 
<dt><b>phy</b></dt> 
<dd>read the slot number from the phy identifier.</dd> 
<dt><b>port</b></dt> 
<dd>use the SAS port as the slot number.</dd> 
<dt><b>id</b></dt> 
<dd>use the scsi id as the slot number.</dd> 
<dt><b>lun</b></dt> 
<dd>use the scsi lun as the slot number.</dd> 
<dt><b>bay_lun</b></dt> 
<dd>read the slot number from the bay identifier and append the lun number. Useful for multi-lun multi-actuator hard drives.</dd> 
<dt><b>ses</b></dt> 
<dd>use the SCSI Enclosure Services (SES) enclosure device slot number, as reported by <a href="/docs/linux/man/8-sg_ses/">sg_ses</a>(8). Intended for use only on systems where <b>bay</b> is unsupported, noting that <b>port</b> and <b>id</b> may be unstable across disk replacement.</dd> </dl> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/zfs/vdev_id.conf</dt> 
<dd>The configuration file for vdev_id(8).</dd>
</dl> <h2>EXAMPLES</h2>
<p>A non-multipath configuration with direct-attached SAS enclosures and an arbitrary slot re-mapping:</p> <pre>multipath     no
topology      sas_direct
phys_per_port 4
slot          bay

#       PCI_SLOT HBA PORT  CHANNEL NAME
channel 85:00.0  1         A
channel 85:00.0  0         B
channel 86:00.0  1         C
channel 86:00.0  0         D

# Custom mapping for Channel A

#    Linux      Mapped
#    Slot       Slot      Channel
slot 1          7         A
slot 2          10        A
slot 3          3         A
slot 4          6         A

# Default mapping for B, C, and D

slot 1          4
slot 2          2
slot 3          1
slot 4          3</pre> <p>A SAS-switch topology. Note, that the <var>channel</var> keyword takes only two arguments in this example:</p> <pre>topology      sas_switch

#       SWITCH PORT  CHANNEL NAME
channel 1            A
channel 2            B
channel 3            C
channel 4            D</pre> <p>A multipath configuration. Note that channel names have multiple definitions - one per physical path:</p> <pre>multipath yes

#       PCI_SLOT HBA PORT  CHANNEL NAME
channel 85:00.0  1         A
channel 85:00.0  0         B
channel 86:00.0  1         A
channel 86:00.0  0         B</pre> <p>A configuration with enclosure_symlinks enabled:</p> <pre>multipath yes
enclosure_symlinks yes

#          PCI_ID      HBA PORT     CHANNEL NAME
channel    05:00.0     1            U
channel    05:00.0     0            L
channel    06:00.0     1            U
channel    06:00.0     0            L</pre><p>In addition to the disks symlinks, this configuration will create:</p><pre>/dev/by-enclosure/enc-L0
/dev/by-enclosure/enc-L1
/dev/by-enclosure/enc-U0
/dev/by-enclosure/enc-U1</pre> <p>A configuration using device link aliases:</p> <pre>#     by-vdev
#     name     fully qualified or base name of device link
alias d1       /dev/disk/by-id/wwn-0x5000c5002de3b9ca
alias d2       wwn-0x5000c5002def789e</pre> <h2>SEE ALSO</h2>
<p>vdev_id(8)</p>
