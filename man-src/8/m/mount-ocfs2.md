---
title: "mount.ocfs2(8)"
name: "mount-ocfs2"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mount-ocfs2/"
description: "mount.ocfs2 – mount an OCFS2 filesystem"
---

<p>mount.ocfs2 – mount an <i>OCFS2</i> filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>mount.ocfs2 [-vn] [-o options] device dir</code></pre><h2>DESCRIPTION</h2>
<p><b>mount.ocfs2</b> mounts an <i>OCFS2</i> filesystem at <i>dir</i>. It is usually invoked indirectly by the <b><a href="/docs/linux/man/8-mount/">mount</a>(8)</b> command.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>_netdev</b></dt> 
<dd>Indicates that the file system resides on a device that requires network access (used to prevent the system from attempting to mount these filesystems until the network has been enabled on the system). <b>mount.ocfs2(8)</b> transparently appends this option during mount. However, users mounting the volume via /etc/fstab must explicitly specify this mount option to delay the system from mounting the volume until after the network has been enabled.  </dd> 
<dt><b>noatime</b></dt> 
<dd>The file system will not update access time.  </dd> 
<dt><b>relatime</b></dt> 
<dd>The file system will update atime only if the on-disk atime is older than mtime or ctime. This is the default mode.  </dd> 
<dt><b>strictatime,atime_quantum=nrsec</b></dt> 
<dd>The file system will always perform atime updates, but the minimum update interval is specified by atime_quantum which defaults to 60 secs. Set it to zero to always update atime. These two options need work together.  </dd> 
<dt><b>[no]acl</b></dt> 
<dd>Enables / disables POSIX ACLs (access control lists) support. It is enabled by default.  </dd> 
<dt><b>[no]user_xattr</b></dt> 
<dd>Enables / disables extended user attributes. It is enabled by default.  </dd> 
<dt><b>commit=nrsec</b></dt> 
<dd>Sync all data and metadata every nrsec seconds. The default value is 5 seconds. Zero means default.  </dd> 
<dt><b>data=[ordered|writeback]</b></dt> 
<dd>Specifies the handling of file data during metadata journalling.  </dd>
</dl> <dl> 
<dt><b>ordered</b></dt> 
<dd>This is the default mode. Data is flushed to disk before the corresponding meta-data is committed to the journal.  </dd> 
<dt><b>writeback</b></dt> 
<dd>Data ordering is not preserved - data may be flushed to disk after the corresponding meta-data is committed to the journal. This is rumored to be the higher-throughput option. While it guarantees internal file system integrity, it can allow old data to appear in files after a crash and journal recovery.</dd>
</dl> 
<dl> 
<dt><b>errors=[remount-ro|errors=panic|errors=continue]</b></dt> 
<dd>Specifies the behavior when an on-disk corruption is encountered.  </dd>
</dl> <dl> 
<dt><b>remount-ro</b></dt> 
<dd>This is the default mode. The file system is remounted read-only.  </dd> 
<dt><b>panic</b></dt> 
<dd>The system is halted via panic.</dd>
</dl>  <dl> 
<dt><b>continue</b></dt> 
<dd>Ignore errors. Just log error message, return error code to the calling process and continue.</dd>
</dl> 
<dl> 
<dt><b>localflocks</b></dt> 
<dd>This disables cluster-aware <b><a href="/docs/linux/man/2-flock/">flock</a>(2)</b>.  </dd> 
<dt><b>coherency=[full|coherency]</b></dt> 
<dd>Specifies the extent of coherency for the cached file data across the cluster. This mount option works with Linux kernel <b>2.6.37</b> and later.  </dd>
</dl> <dl> 
<dt><b>full</b></dt> 
<dd>This is the default mode. The file system ensures the cached file data is coherent across the cluster for all IO modes.  </dd> 
<dt><b>buffered</b></dt> 
<dd>The file system only ensures the cached file data coherency for buffered mode IOs. It does not perform IO serialization for direct IOs. This allows multiple nodes to perform concurrent direct IOs to the same file. This is the recommended mode for volumes hosting <i>database</i> files.</dd>
</dl> 
<dl> 
<dt><b>resv_level=level</b></dt> 
<dd>Specifies the level of allocation reservation for files. The higher the value, the more aggressive it is. Valid values are between 0 (reservation off) to 8 (maximum space for reservation). It defaults to 2. This mount option works with Linux kernel <b>2.6.35</b> and later.  </dd> 
<dt><b>dir_resv_level=level</b></dt> 
<dd>By default, directory reservation scales with file reserveration. Users should rarely need to change this value. If the file allocation reservation is turned off, this option will have no effect. This mount option works with Linux kernel <b>2.6.35</b> and later.</dd> 
<dt><b>inode64</b></dt> 
<dd>Indicates that the file system can create inodes at any location in the volume, including those which will result in inode numbers greater than 4 billion.  </dd> 
<dt><b>nocluster</b></dt> 
<dd>This option allows users to mount a clustered volume without configuring the cluster stack. However, you must be aware that you can only mount the file system from one node at the same time, otherwise, the file system may be damaged. Please use it with caution.  </dd> 
<dt><b>[no]intr</b></dt> 
<dd>Specifies whether a signal can interrupt IOs. It is disabled by default.  </dd> 
<dt><b>ro</b></dt> 
<dd>Mount the file system read-only.  </dd> 
<dt><b>rw</b></dt> 
<dd>Mount the file system read-write.  </dd>
</dl> <h2>NOTES</h2>
<p>To mount and umount a <i>OCFS2</i> volume, do:</p>

<pre># mount /dev/sda1 /mount/path
 ...
# umount /mount/path
</pre>
<p>Users mounting a clustered volume should be aware of the following:</p>
<p> <br/> 1. The cluster stack must to be online for a clustered mount to succeed.</p>
<p>2. The clustered mount operation is not instantaneous; it must wait for the node to join the DLM domain.</p>
<p>3. Likewise, clustered umount is also not instantaneous; it involves migrating all mastered lock-resources to the other nodes in the cluster. <br/>
</p>
<p>If the mount fails, detailed errors can be found via <b>dmesg(8)</b>. These might include incorrect cluster configuration (say, a missing node or incorrect IP address) or a firewall interfering with <b>o2cb</b> network traffic. Check the configuration as listed in <b><a href="/docs/linux/man/7-o2cb/">o2cb</a>(7)</b> or the man page of the active cluster stack.</p>
<p>To auto-mount volumes on startup, the file system tools include an <i>ocfs2</i> init service. This runs after the <i>o2cb</i> init service has started the cluster. The <i>ocfs2</i> init service mounts all <i>OCFS2</i> volumes listed in /etc/fstab.</p>

<pre># chkconfig --add o2cb
o2cb 0:off 1:off 2:on 3:on 4:off 5:on 6:off
$ chkconfig --add ocfs2
o2cb 0:off 1:off 2:on 3:on 4:off 5:on 6:off
$ cat /etc/fstab
 ...
/dev/sda1     /u01     ocfs2     _netdev,defaults     0  0
 ...
</pre>
 <h2>SEE ALSO</h2>
<p><b>debugfs.ocfs2(8)</b> <b>fsck.ocfs2(8)</b> <b>mkfs.ocfs2(8)</b> <b>mounted.ocfs2(8)</b> <b><a href="/docs/linux/man/7-o2cb/">o2cb</a>(7)</b> <b>o2cluster(8)</b> <b><a href="/docs/linux/man/8-o2image/">o2image</a>(8)</b> <b><a href="/docs/linux/man/1-o2info/">o2info</a>(1)</b> <b>tunefs.ocfs2(8)</b></p>
 <h2>AUTHORS</h2>
<p>Oracle Corporation</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2004, 2012 Oracle. All rights reserved.</p>
