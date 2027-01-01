---
title: "gfs2_fsck(8)"
name: "gfs2_fsck"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gfs2_fsck/"
description: "fsck.gfs2 – offline GFS and GFS2 file system checker"
---

<p>fsck.gfs2 – offline GFS and GFS2 file system checker</p>
 <h2>SYNOPSIS</h2>
<pre><code>fsck.gfs2 [options] device</code></pre><h2>WARNING</h2>
<p>All computers <i>must</i> have the filesystem unmounted before running fsck.gfs2. Failure to unmount from all nodes in a cluster will likely result in filesystem corruption.</p>
 <h2>DESCRIPTION</h2>
<p>fsck.gfs2 will check that the GFS or GFS2 file system on a device is structurally valid. It should not be run on a mounted file system. If file system corruption is detected, it will attempt to repair the file system. There is a limit to what fsck.gfs2 can do. If important file system structures are destroyed, such that the checker cannot determine what the repairs should be, reparations could fail.</p>
<p>Other file system checkers will not check the file system if it is &quot;clean&quot; (i.e. unmounted since the last use). With gfs2, storage may be shared among several nodes in a cluster, and therefore problems may have been introduced on a different computer. Therefore, fsck.gfs2 will always check the file system unless the -p (preen) option is used, in which case it follows special rules (see below).</p>
<p>fsck.gfs2 will log a message to the system log on start and exit to aid debugging and administration.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Same as the <b>-p</b> (preen) option.</dd> 
<dt><b>-f</b></dt> 
<dd>Force checking even if the file system seems clean.</dd> 
<dt><b>-h</b></dt> 
<dd>Help. <p>This prints out the proper command line usage syntax.</p> </dd> 
<dt><b>-q</b></dt> 
<dd>Quiet.</dd> 
<dt><b>-n</b></dt> 
<dd>No to all questions. By specifying this option, fsck.gfs2 will only show the changes that would be made, but not make any changes to the filesystem. <p>This option may not be used with the <b>-y</b> or <b>-p</b>/<b>-a</b> options.</p> </dd> 
<dt><b>-p</b></dt> 
<dd>Automatically repair (&quot;preen&quot;) the file system if it is dirty and safe to do so, otherwise exit. <p>If the file system has locking protocol <i>lock_nolock</i>, it is considered a non-shared storage device and it is considered safe. If the locking protocol is lock_dlm and <b>-a</b> or <b>-p</b> was specified, the check is considered unsafe as it cannot be determined whether the device is mounted by other nodes in the cluster. In this case a warning is given if any damage or dirty journals are found. The file system should then be unmounted from all nodes in the cluster and fsck.gfs2 should be run manually without the <b>-a</b> or <b>-p</b> options.</p> <p>This option may not be used with the <b>-n</b> or <b>-y</b> options.</p> </dd> 
<dt><b>-V</b></dt> 
<dd>Print out the program version information.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose operation. <p>Print more information while running.</p> </dd> 
<dt><b>-y</b></dt> 
<dd>Yes to all questions. By specifying this option, fsck.gfs2 will not prompt before making changes. <p>This option may not be used with the <b>-n</b> or <b>-p</b>/<b>-a</b> options.</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-gfs2/">gfs2</a></b>(5), <b><a href="/docs/linux/man/8-gfs2_jadd/">gfs2_jadd</a></b>(8), <b><a href="/docs/linux/man/8-gfs2_grow/">gfs2_grow</a></b>(8)</p>
