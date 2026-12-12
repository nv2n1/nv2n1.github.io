---
title: "nilfs(8)"
name: "nilfs"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nilfs/"
description: "NILFS – the new implementation of a log-structured file system"
---

<p>NILFS &#8211; the new implementation of a log-structured file system</p>
<h2>Synopsis</h2>
<p>Overview of the NILFS file system and the related tools.</p>
<h2>Description</h2>
<p>NILFS is a log-structured file system developed for Linux. NILFS provides versioning capability of an entire file system and continuous snapshotting that allows users to restore files mistakenly overwritten or destroyed a while ago. </p>
<p> The current major version of NILFS is version 2, which is referred to as NILFS2. NILFS2 is equipped with an online garbage collector (also called cleaner) that reclaims disk space in the background with keeping multiple snapshots. </p>
<p> When data is written or any change is made to a NILFS2 file system, it automatically creates a checkpoint. A checkpoint represents a consistent state of the NILFS2 file system of a certain instant. It becomes mountable after being changed into a snapshot. A snapshot is the checkpoint marked not to be deleted by the cleaner. NILFS2 creates a number of checkpoints at regular intervals (unless there is no change) or with synchronous writings. There is no practical limit on the number of checkpoints and snapshots. </p>
<p> The following tools are available to manage the checkpoint and the snapshot:</p>
<dl>
<dt><code>lscp</dt>
<dd>lists checkpoints or snapshots</dd>
<dt>mkcp</dt>
<dd>makes a checkpoint or a snapshot</dd>
<dt>chcp</dt>
<dd>changes an existing checkpoint to a snapshot or vice versa</dd>
<dt>rmcp</dt>
<dd>invalidates specified checkpoint(s)</dd></dl>
<p> These tools give the versioning capability to NILFS2; a user can select significant versions among continuously created checkpoints and can change them to snapshots to be preserved for long periods. </p>
<p> Every checkpoint except for the snapshot will become unprotected from the cleaner after a given period of time. This period is controlled by the protection_period</code> parameter defined in the <code>/etc/nilfs_cleanerd.conf</code>(5) file.</p>
<h2>Mount Options</h2>
<p>Refer to the <code>mount.nilfs2</code>(8).</p>
<h2>Examples</h2>
<dl>
<dt><code>mkfs -t nilfs2 </code>/dev/sdb1</dt>
<dd>creates a NILFS2 file system on a block device `/dev/sdb1&#8242;.</dd>
<dt><code>mount -t nilfs2 </code>/dev/sdb1 /nilfs</dt>
<dd>mounts the NILFS2 file system on a mount point `/nilfs&#8217; like an ordinary POSIX file system. This will invoke a cleaner process <code><a href="/docs/linux/man/8-nilfs_cleanerd/">nilfs_cleanerd</a></code>(8) through an external mount program (i.e. <code>mount.nilfs2</code>(8)).</dd>
<dt><code>lscp</code></dt>
<dd>lists checkpoints created in the file system as follows:</dd></dl>
<p>&nbsp;&nbsp;CNO&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;DATE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TIME&nbsp;&nbsp;MODE&nbsp;&nbsp;FLG&nbsp;&nbsp;&nbsp;NBLKINC&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;ICNT<br/>
&nbsp;&nbsp;&nbsp;&nbsp;1&nbsp;&nbsp;2008-05-08 14:45:49&nbsp;&nbsp;&nbsp;cp&nbsp;&nbsp;&nbsp;&nbsp;&#8211;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;11&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;3<br/>
&nbsp;&nbsp;&nbsp;&nbsp;2&nbsp;&nbsp;2008-05-08 14:50:22&nbsp;&nbsp;&nbsp;cp&nbsp;&nbsp;&nbsp;&nbsp;&#8211;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;200523&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;81<br/>
&nbsp;&nbsp;&nbsp;&nbsp;3&nbsp;&nbsp;2008-05-08 20:40:34&nbsp;&nbsp;&nbsp;cp&nbsp;&nbsp;&nbsp;&nbsp;&#8211;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;136&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;61<br/>
&nbsp;&nbsp;&nbsp;&nbsp;4&nbsp;&nbsp;2008-05-08 20:41:20&nbsp;&nbsp;&nbsp;cp&nbsp;&nbsp;&nbsp;&nbsp;&#8211;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;187666&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;1604<br/>
&nbsp;&nbsp;&nbsp;&nbsp;5&nbsp;&nbsp;2008-05-08 20:41:42&nbsp;&nbsp;&nbsp;cp&nbsp;&nbsp;&nbsp;&nbsp;&#8211;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;51&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;1634<br/>
&nbsp;&nbsp;&#8230;</p>
<dl>
<dt><code>chcp ss </code>2</dt>
<dd>changes the checkpoint whose <i>checkpoint-number</i> is two to a snapshot. Then the checkpoint list will become as follows:</dd></dl>
<p>&nbsp;&nbsp;CNO&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;DATE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TIME&nbsp;&nbsp;MODE&nbsp;&nbsp;FLG&nbsp;&nbsp;&nbsp;NBLKINC&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;ICNT<br/>
&nbsp;&nbsp;&nbsp;&nbsp;1&nbsp;&nbsp;2008-05-08 14:45:49&nbsp;&nbsp;&nbsp;cp&nbsp;&nbsp;&nbsp;&nbsp;&#8211;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;11&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;3<br/>
&nbsp;&nbsp;&nbsp;&nbsp;2&nbsp;&nbsp;2008-05-08 14:50:22&nbsp;&nbsp;&nbsp;ss&nbsp;&nbsp;&nbsp;&nbsp;&#8211;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;200523&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;81<br/>
&nbsp;&nbsp;&nbsp;&nbsp;3&nbsp;&nbsp;2008-05-08 20:40:34&nbsp;&nbsp;&nbsp;cp&nbsp;&nbsp;&nbsp;&nbsp;&#8211;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;136&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;61<br/>
&nbsp;&nbsp;&nbsp;&nbsp;4&nbsp;&nbsp;2008-05-08 20:41:20&nbsp;&nbsp;&nbsp;cp&nbsp;&nbsp;&nbsp;&nbsp;&#8211;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;187666&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;1604<br/>
&nbsp;&nbsp;&nbsp;&nbsp;5&nbsp;&nbsp;2008-05-08 20:41:42&nbsp;&nbsp;&nbsp;cp&nbsp;&nbsp;&nbsp;&nbsp;&#8211;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;51&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;1634<br/>
&nbsp;&nbsp;&#8230;</p>
<dl>
<dt><code>mount -t nilfs2 -r -o cp=2 </code>/dev/sdb1 /snapshot</dt>
<dd>mounts the snapshot on another directory `/snapshot&#8217; as a read-only file system. Here the snapshot mount requires at least two options, a read-only option (<code>-r</code> or <code>-o ro</code>) and the <code>cp</code> option (<code>-o cp=</code><i>checkpoint-number</i>). Note that a read/write mount and one or more snapshots are mountable independently, so the online backup is possible through the snapshot mounts.</dd></dl>
<p>&nbsp;&nbsp;#&nbsp;mount -t nilfs2<br/>
&nbsp;&nbsp;/dev/sdb1 on&nbsp;/nilfs type nilfs2&nbsp;(rw,gcpid=13296)<br/>
&nbsp;&nbsp;/dev/sdb1 on&nbsp;/snapshot type nilfs2&nbsp;(ro,cp=2)</p>
<dl>
<dt><code>umount </code>/nilfs</dt>
<dd>unmounts the NILFS2 file system mounted on `/nilfs&#8217; and will shutdown the <code><a href="/docs/linux/man/8-nilfs_cleanerd/">nilfs_cleanerd</a></code>(8) through an external umount program (<code>umount.nilfs2</code>(8)) for the read/write mount.</dd></dl>
<h2>Authors</h2>
<p><code>NILFS2</code> was developed by NILFS development team &lt;nilfs [at] osrg.net&gt;.</p>
<h2>See Also</h2>
<p><code>mkfs.nilfs2</code>(8), <code>mount.nilfs2</code>(8), <code>umount.nilfs2</code>(8), <code><a href="/docs/linux/man/8-nilfs_cleanerd/">nilfs_cleanerd</a></code>(8), <code>nilfs_cleanerd.conf</code>(5), <code><a href="/docs/linux/man/1-lscp/">lscp</a></code>(1), <code><a href="/docs/linux/man/8-mkcp/">mkcp</a></code>(8), <code><a href="/docs/linux/man/8-chcp/">chcp</a></code>(8), <code><a href="/docs/linux/man/8-rmcp/">rmcp</a></code>(8), <code><a href="/docs/linux/man/1-lssu/">lssu</a></code>(1), <code><a href="/docs/linux/man/8-dumpseg/">dumpseg</a></code>(8) <a rel="nofollow" href="http://www.nilfs.org/">http://www.nilfs.org/</a> </p>
