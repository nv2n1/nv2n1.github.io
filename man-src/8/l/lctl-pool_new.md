---
title: "lctl-pool_new(8)"
name: "lctl-pool_new"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-pool_new/"
description: "lctl-pool_new – create a new named list of OSTs"
---

<p>lctl-pool_new – create a new named list of OSTs</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl pool_new</code></td> <td>[<b>--nowait</b>|<b>-n</b>] <i>FSNAME</i>.<i>POOLNAME</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Create a list of OSTs with the name <i>POOLNAME</i> in the filesystem named <i>FSNAME</i>. The <b>lctl pool_new</b> command must be run on the MGS node and can only be used by the root user.</p>
<p>The <i>POOLNAME</i> must be 15 or fewer alphanumeric characters ('A-Za-z0-9'), and may contain hyphen ('-') and underscore ('_') characters. The period ('.') character can only be used to separate the <i>FSNAME</i> from the <i>POOLNAME</i> in commands to uniquely identify the pool when multiple filesystems are mounted on a node. The pool name must not be one of the reserved keywords '<b>none</b>', '<b>ignore</b>', or '<b>inherit</b>'.</p> <h2>NOTES</h2>
<p>After updating the MGS configuration, this command will wait up to 12s and check if pools are updated on a client, unless the <b>--nowait</b> option is used. If the MGS is on a separate node from the MDS, a Lustre client must be mounted on the MGS node while the <b>lctl</b> commands are being run for this. Otherwise, the client check is skipped.</p>
<p>This named list of OSTs can be used by <b><a href="/docs/linux/man/1-lfs-setstripe/">lfs-setstripe</a></b>(1) to specify the OSTs on which new files can be created, and <b><a href="/docs/linux/man/1-lfs-find/">lfs-find</a></b>(1) to locate files that were created on the specified pool. As well, <b><a href="/docs/linux/man/1-lfs-df/">lfs-df</a></b>(1) can show only the free space or inodes in a named pool. The <b><a href="/docs/linux/man/1-lfs-quota/">lfs-quota</a></b>(1) and <b><a href="/docs/linux/man/1-lfs-setquota/">lfs-setquota</a></b>(1) commands can use a pool name to get/set a quota limit for OSTs in the pool.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--nowait</b></dt> 
<dd>Do not wait and check if pool is updated on a client. This is useful when calling a lot of '<b>lctl pool_*</b>' commands in a row, to avoid waiting for each command to complete.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Create a pool named <b>flash</b> in the <b>testfs</b> filesystem:</p> <pre><b># lfs pool_new testfs.flash</b>
</pre> <p>Add OSTs numbered 8, 10, and 12 through 14 to the <b>testfs.flash</b> pool:</p> <pre><b># lfs pool_add testfs.flash 8 10 12-14</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl pool_new</b> is part of the <b>lustre</b>(7) filesystem package since release 1.7.0</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lctl</b>(8), <b>lctl-pool_add</b>(8), <b><a href="/docs/linux/man/1-lfs-df/">lfs-df</a></b>(1), <b><a href="/docs/linux/man/1-lfs-find/">lfs-find</a></b>(1), <b><a href="/docs/linux/man/1-lfs-setquota/">lfs-setquota</a></b>(1), <b><a href="/docs/linux/man/1-lfs-setstripe/">lfs-setstripe</a></b>(1)</p>
