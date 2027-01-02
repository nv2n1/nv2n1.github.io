---
title: "cdist-type__filesystem(7)"
name: "cdist-type__filesystem"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__filesystem/"
description: "cdist-type__filesystem – Create Filesystems."
---

<p>cdist-type__filesystem – Create Filesystems.</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to create filesystems on devices.</p>
<p>If the device is mounted on target, it refuses to do anything.</p>
<p>If the device has a filesystem other then the specified and/or the label is not correct, it only makes a new filesystem if you have specified --force option.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>fstype</b></dt> 
<dd>Filesystem type, for example 'ext3', 'btrfs' or 'xfs'.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>device</b></dt> 
<dd>Blockdevice for filesystem, Defaults to object_id. On linux, it can be any lsblk accepted device notation. <pre>For example:
/dev/sdx
or /dev/disk/by-xxxx/xxx
or /dev/mapper/xxxx
    </pre>  </dd> 
<dt><b>label</b></dt> 
<dd>Label which should be applied on the filesystem.</dd> 
<dt><b>mkfsoptions</b></dt> 
<dd>Additional options which are inserted to the mkfs.xxx call.</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>force</b></dt> 
<dd>Normally, this type does nothing if a filesystem is found on the target device. If you specify force, it's formatted if the filesystem type or label differs from parameters. Warning: This option can easily lead into data loss!</dd>
</dl><h2>MESSAGES</h2> <dl> 
<dt><b>filesystem &lt;fstype&gt; on &lt;device&gt; : &lt;discoverd device&gt; created</b></dt> 
<dd>Filesystem was created on &lt;discoverd device&gt;</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Ensures that device /dev/sdb is formatted with xfs
__filesystem /dev/sdb --fstype xfs --label Testdisk1
# The same thing with btrfs and disk spezified by pci path to disk 1:0 on vmware
__filesystem dev_sdb --fstype btrfs --device /dev/disk/by-path/pci-0000:0b:00.0-scsi-0:0:0:0 --label Testdisk2
# Make sure that a multipath san device has a filesystem ...
__filesystem dev_sdb --fstype xfs --device /dev/mapper/360060e80432f560050202f22000023ff --label Testdisk3
</pre>
<h2>AUTHORS</h2>
<p>Daniel Heule &lt;&lt;hda--@--sfs.biz&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2016 Daniel Heule. Free use of this software is granted under the terms of the GNU General Public License version 3 or any later version (GPLv3+).</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
