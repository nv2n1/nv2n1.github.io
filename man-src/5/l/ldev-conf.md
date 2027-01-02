---
title: "ldev.conf(5)"
name: "ldev-conf"
section: "5"
letter: "l"
url: "/docs/linux/man/5-ldev-conf/"
description: "/etc/ldev.conf – lustre device configuration file"
---

<p>/etc/ldev.conf – lustre device configuration file</p> <h2>DESCRIPTION</h2>
<p>The ldev.conf file contains a list of Lustre devices used by the <b>ldev</b> utility.</p> <h2>FORMAT</h2>
<p>Comments beginning with a hash (#) are ignored. Each line represents one device and includes the following information separated by a white space:</p>
<dl> 
<dt><i>lOCAL_HOSTNAME</i></dt> 
<dd>The name of the host where the device normally runs.</dd> 
<dt><i>FOREIGN_HOSTNAME</i></dt> 
<dd>The name of the host where the device runs when failed over. If failover is not used, insert a hyphen as a placeholder.</dd> 
<dt><i>LABEL</i></dt> 
<dd>The Lustre label associated with the device in the form <i>FSNAME</i><b>-</b>{<b>OST|MDT</b>}<i>NNNN</i> where <i>FSNAME</i> is the file system name, followed by either <b>OST</b> or <b>MDT</b>, and <i>NNNN</i> is the four-digit hex index of the device.</dd> 
<dt><i>DEVICE_PATH</i></dt> 
<dd>The path name of the device. In failover configurations it should be available on both local and foreign hosts, e.g. use the symlinks maintained by udev in <i>/dev/disk/by-id</i>.</dd> 
<dt><i>JOURNAL_PATH</i></dt> 
<dd>The path name of the journal device, if any. This field may be omitted unless the raidtab field is present. If a journal device is not used a hyphen may be inserted as a placeholder.</dd> 
<dt><i>RAIDTAB</i></dt> 
<dd>The path name of a Linux software raid configuration file or ZFS cache file. Using non-default names for these files may help prevent arrays from being automatically started by the system. This is important in failover configurations where the timing of device initialization must be strictly controlled. This field may be omitted.</dd>
</dl> <h2>EXAMPLES</h2>
<pre># ldiskfs on block device example
<b>#</b><i> LOCAL FOREIGN</i><b>/-</b><i> LABEL </i><b>[md:|zfs:]</b><i>DEVICE_PATH </i><b>[</b><i>JOURNAL_PATH</i><b>]/- [</b><i>RAIDTAB</i><b>]</b>
tycho-mds1 -    lc1-MDT0000 /dev/sda                /dev/sdc
tycho1  tycho5  lc1-OST0000 /dev/disk/by-id/scsi-10103a262891d340100
tycho1  tycho5  lc1-OST0008 /dev/disk/by-id/scsi-10103a262681d340200
tycho1  tycho5  lc1-OST0010 /dev/disk/by-id/scsi-10103a2629e1d340300
tycho5  tycho1  lc1-OST0004 /dev/disk/by-id/scsi-101046e6b401d341100
tycho5  tycho1  lc1-OST000c /dev/disk/by-id/scsi-101046e6b591d341200
tycho5  tycho1  lc1-OST0014 /dev/disk/by-id/scsi-101046e6bb41d341300
# ldiskfs on Linux software RAID example
<b>#</b><i> LOCAL FOREIGN</i><b>/-</b><i> LABEL </i><b>[md:|zfs:]</b><i>DEVICE_PATH </i><b>[</b><i>JOURNAL_PATH</i><b>]/- [</b><i>RAIDTAB</i><b>]</b>
zwicky-mds1  -    zwicky-MDT0000 md:/dev/md0 -         /etc/mdadm.conf.mds
zwicky1  zwicky2  zwicky-OST0000 md:/dev/md0 /dev/md10 /etc/mdadm.conf.oss
zwicky2  zwicky1  zwicky-OST0001 md:/dev/md1 /dev/md20 /etc/mdadm.conf.oss
# ZFS example
<b>#</b><i> LOCAL FOREIGN</i><b>/-</b><i> LABEL </i><b>[md:|zfs:]</b><i>DEVICE_PATH </i><b>[</b><i>JOURNAL_PATH</i><b>]/- [</b><i>RAIDTAB</i><b>]</b>
zeno-mds1 -   zeno-MDT0000 zfs:lustre-zeno-mds1/mdt1 - /etc/zfs/zpool.cache.zeno
zeno1  zeno5  zeno-OST0000 zfs:lustre-zeno1/ost1     - /etc/zfs/zpool.cache.zeno
zeno5  zeno1  zeno-OST0001 zfs:lustre-zeno5/ost1     - /etc/zfs/zpool.cache.zeno
</pre> <h2>AVAILABILITY</h2>
<p><b>/etc/ldev.conf</b> is part of the <b>lustre</b>(7) filesystem package since release 2.3.0</p> <h2>SEE ALSO</h2>
<p><b>ldev</b>(8)</p>
