---
title: "lctl-pool_add(8)"
name: "lctl-pool_add"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-pool_add/"
description: "lctl-pool_add – add OSTs to a named pool"
---

<p>lctl-pool_add – add OSTs to a named pool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl pool_add</code></td> <td>[<b>--nowait</b>|<b>-n</b>] <i>FSNAME</i>.<i>POOLNAME</i> <i>OST_INDEX1</i> [<i>OST_INDEX2</i>...]</td> </tr>
</table><table> <tr> <td><code>lctl pool_add</code></td> <td>[<b>--nowait</b>|<b>-n</b>] <i>FSNAME</i>.<i>POOLNAME</i> <i>OST_RANGE1</i> [<i>OST_RANGE2</i>...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Add one or more OSTs to the pool named <i>POOLNAME</i> in the filesystem named <i>FSNAME</i>. There are several formats that the OSTs can be specified. Simplest is to just specify a list of <i>OST_INDEX</i> numbers or OST names. It is also possible to specify an <i>OST_RANGE</i> expression of the form <b>[</b><i>START</i><b>-</b><i>END</i><b>]</b> or <b>[</b><i>START</i><b>-</b><i>END</i><b>/</b><i>STEP</i><b>]</b> that adds multiple OSTs with index numbers in the range from <i>START</i> to <i>END</i> (inclusive), optionally skipping every <i>STEP</i> index values.</p>
<p><b>NOTE:</b> After updating the MGS configuration, this command will wait up to 12s and check if pools are updated on a client, unless the <b>--nowait</b> option is used. If the MGS is on a separate node from the MDS, a Lustre client must be mounted on the MGS node while the <b>lctl</b> commands are being run for this. Otherwise, the client check is skipped.</p>
<p>This named list of OSTs can be used by <b><a href="/docs/linux/man/1-lfs-setstripe/">lfs-setstripe</a></b>(1) to specify the OSTs on which new files can be created, though it is important to note that the OSTs that make up a specific pool may change over time, and it is the <i>poolname</i> used at creation time that is stored on each file, not necessarily OSTs that are in the current pool. The <b><a href="/docs/linux/man/1-lfs-find/">lfs-find</a></b>(1) command can locate files that were initially created on the specified <i>poolname</i>. As well, <b><a href="/docs/linux/man/1-lfs-df/">lfs-df</a></b>(1) can show only the free space or inodes in a named pool. The <b><a href="/docs/linux/man/1-lfs-quota/">lfs-quota</a></b>(1) and <b><a href="/docs/linux/man/1-lfs-setquota/">lfs-setquota</a></b>(1) commands can use a pool name to get/set a quota limit for OSTs in the pool.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--nowait</b></dt> 
<dd>Do not wait and check if pool is updated on a client. This is useful when calling a lot of '<b>lctl pool_*</b>' commands in a row, to avoid waiting for each command to complete.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Create a pool named <b>flash</b> in the <b>testfs</b> filesystem:</p> <pre><b># lfs pool_new testfs.flash</b>
</pre> <p>Add OSTs numbered 8, 10, and 12 through 14 to the <b>testfs.flash</b> pool:</p> <pre><b># lfs pool_add testfs.flash 8 10 12-14</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl pool_add</b> is part of the <b>lustre</b>(7) filesystem package since release 1.7.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lfs-df/">lfs-df</a></b>(1), <b><a href="/docs/linux/man/1-lfs-find/">lfs-find</a></b>(1), <b><a href="/docs/linux/man/1-lfs-setstripe/">lfs-setstripe</a></b>(1), <b>lustre</b>(7), <b>lctl</b>(8), <b>lctl-pool_new</b>(8)</p>
