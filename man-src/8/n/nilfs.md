---
title: "nilfs(8)"
name: "nilfs"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nilfs/"
description: "NILFS – the new implementation of a log-structured file system"
---

<p>NILFS – the new implementation of a log-structured file system</p> <h2>SYNOPSIS</h2>
<pre><code>Overview of the NILFS file system and the related tools.</code></pre><h2>DESCRIPTION</h2>
<p>NILFS is a log-structured file system developed for Linux. NILFS provides versioning capability of an entire file system and continuous snapshotting that allows users to restore files mistakenly overwritten or destroyed a while ago.</p>
<p>The current major version of NILFS is version 2, which is referred to as NILFS2. NILFS2 is equipped with an online garbage collector (also called cleaner) that reclaims disk space in the background with keeping multiple snapshots.</p>
<p>When data is written or any change is made to a NILFS2 file system, it automatically creates a checkpoint. A checkpoint represents a consistent state of the NILFS2 file system of a certain instant. It becomes mountable after being changed into a snapshot. A snapshot is the checkpoint marked not to be deleted by the cleaner. NILFS2 creates a number of checkpoints at regular intervals (unless there is no change) or with synchronous writings. There is no practical limit on the number of checkpoints and snapshots.</p>
<p>The following tools are available to manage the checkpoint and the snapshot:</p>
<dl> 
<dt><b>lscp</b></dt> 
<dd>lists checkpoints or snapshots</dd> 
<dt><b>mkcp</b></dt> 
<dd>makes a checkpoint or a snapshot</dd> 
<dt><b>chcp</b></dt> 
<dd>changes an existing checkpoint to a snapshot or vice versa</dd> 
<dt><b>rmcp</b></dt> 
<dd>invalidates specified checkpoint(s)</dd>
</dl>
<p>These tools give the versioning capability to NILFS2; a user can select significant versions among continuously created checkpoints and can change them to snapshots to be preserved for long periods.</p>
<p>Every checkpoint except for the snapshot will become unprotected from the cleaner after a given period of time. This period is controlled by the <b>protection_period</b> parameter defined in the <b>/etc/nilfs_cleanerd.conf</b>(5) file.</p> <h2>MOUNT OPTIONS</h2>
<p>Refer to the <b>mount.nilfs2</b>(8).</p> <h2>EXAMPLES</h2>
<dl> 
<dt><b>mkfs -t nilfs2 <b>/dev/sdb1</b></b></dt> 
<dd>creates a NILFS2 file system on a block device `/dev/sdb1'.</dd> 
<dt><b>mount -t nilfs2 <b>/dev/sdb1 /nilfs</b></b></dt> 
<dd>mounts the NILFS2 file system on a mount point `/nilfs' like an ordinary POSIX file system. This will invoke a cleaner process <b><a href="/docs/linux/man/8-nilfs_cleanerd/">nilfs_cleanerd</a></b>(8) through an external mount program (i.e. <b>mount.nilfs2</b>(8)).</dd> 
<dt><b>lscp</b></dt> 
<dd>lists checkpoints created in the file system as follows:</dd>
</dl>
<p> <br/> CNO DATE TIME MODE FLG BLKCNT ICNT <br/> 1 2014-01-18 20:49:54 cp - 4 2 <br/> 2 2014-01-18 20:51:45 cp - 3990 11 <br/> 3 2014-01-18 20:51:45 cp - 6058 3 <br/> 4 2014-01-18 20:51:49 cp - 4807 6 <br/> 5 2014-01-18 20:51:49 cp - 262 3 <br/> ...</p>
<dl> 
<dt><b>chcp ss <b>2</b></b></dt> 
<dd>changes the checkpoint whose <i>checkpoint-number</i> is two to a snapshot. Then the checkpoint list will become as follows:</dd>
</dl>
<p> <br/> CNO DATE TIME MODE FLG BLKCNT ICNT <br/> 1 2014-01-18 20:49:54 cp - 4 2 <br/> 2 2014-01-18 20:51:45 ss - 3990 11 <br/> 3 2014-01-18 20:51:45 cp - 6058 3 <br/> 4 2014-01-18 20:51:49 cp - 4807 6 <br/> 5 2014-01-18 20:51:49 cp - 262 3 <br/> ...</p>
<dl> 
<dt><b>mount -t nilfs2 -r -o cp=2 <i>/dev/sdb1 /snapshot</i></b></dt> 
<dd>mounts the snapshot on another directory `/snapshot' as a read-only file system. Here the snapshot mount requires at least two options, a read-only option (<b>-r</b> or <b>-o ro</b>) and the <b>cp</b> option (<b>-o cp=</b><i>checkpoint-number</i>). Note that a read/write mount and one or more snapshots are mountable independently, so the online backup is possible through the snapshot mounts.</dd>
</dl>
<p> <br/> # mount -t nilfs2 <br/> /dev/sdb1 on /nilfs type nilfs2 (rw,gcpid=13296) <br/> /dev/sdb1 on /snapshot type nilfs2 (ro,cp=2)</p>
<dl> 
<dt><b>umount <i>/nilfs</i></b></dt> 
<dd>unmounts the NILFS2 file system mounted on `/nilfs' and will shutdown the <b><a href="/docs/linux/man/8-nilfs_cleanerd/">nilfs_cleanerd</a></b>(8) through an external umount program (<b>umount.nilfs2</b>(8)) for the read/write mount.</dd>
</dl> <h2>AUTHORS</h2>
<p><b>NILFS2</b> was developed by NILFS development team.</p> <h2>SEE ALSO</h2>
<p><b>mkfs.nilfs2</b>(8), <b>mount.nilfs2</b>(8), <b>umount.nilfs2</b>(8), <b><a href="/docs/linux/man/8-nilfs_cleanerd/">nilfs_cleanerd</a></b>(8), <b>nilfs_cleanerd.conf</b>(5), <b>nilfs-tune</b>(8), <b>nilfs-clean</b>(8), <b>nilfs-resize</b>(8), <b><a href="/docs/linux/man/1-lscp/">lscp</a></b>(1), <b><a href="/docs/linux/man/8-mkcp/">mkcp</a></b>(8), <b><a href="/docs/linux/man/8-chcp/">chcp</a></b>(8), <b><a href="/docs/linux/man/8-rmcp/">rmcp</a></b>(8), <b><a href="/docs/linux/man/1-lssu/">lssu</a></b>(1), <b><a href="/docs/linux/man/8-dumpseg/">dumpseg</a></b>(8)</p>
<p>https://nilfs.sourceforge.io/</p>
