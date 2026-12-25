---
title: "xfs_admin(8)"
name: "xfs_admin"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xfs_admin/"
description: "xfs_admin – change parameters of an XFS filesystem"
---

<p>xfs_admin – change parameters of an XFS filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>xfs_admin [ -eflpu ] [ -O featurelist
    ] [ -c 0|1 ] [ -L label ] [ -U
    uuid ] [ -r rtdev ] device [ logdev ]
  
  xfs_admin -V</code></pre><h2>DESCRIPTION</h2>
<p><b>xfs_admin</b> uses the <b><a href="/docs/linux/man/8-xfs_db/">xfs_db</a></b>(8) command to modify various parameters of a filesystem.</p>
<p>Devices that are mounted cannot be modified. Administrators must unmount filesystems before <b>xfs_admin</b> or <b><a href="/docs/linux/man/8-xfs_db/">xfs_db</a></b>(8) can convert parameters. A number of parameters of a mounted filesystem can be examined and modified using the <b><a href="/docs/linux/man/8-xfs_growfs/">xfs_growfs</a></b>(8) command.</p>
<p>The optional <b>logdev</b> parameter specifies the device special file where the filesystem's external log resides. This is required only for filesystems that use an external log. See the <b>mkfs.xfs -l</b> option, and refer to <b><a href="/docs/linux/man/5-xfs/">xfs</a></b>(5) for a detailed description of the XFS log.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b></dt> 
<dd>Enables unwritten extent support on a filesystem that does not already have this enabled (for legacy filesystems, it can't be disabled anymore at mkfs time).</dd>
<dd>This option only applies to the deprecated V4 format.</dd></dl>
<dl> 
<dt><b>-f</b></dt> 
<dd>Specifies that the filesystem image to be processed is stored in a regular file at <i>device</i> (see the <b>mkfs.xfs -d</b> <i>file</i> option).</dd> 
<dt><b>-j</b></dt> 
<dd>Enables version 2 log format (journal format supporting larger log buffers).</dd>
<dd>This option only applies to the deprecated V4 format.</dd></dl>
<dl> 
<dt><b>-l</b></dt> 
<dd>Print the current filesystem label.</dd> 
<dt><b>-p</b></dt> 
<dd>Enable 32bit project identifier support (PROJID32BIT feature).</dd>
<dd>This option only applies to the deprecated V4 format.</dd></dl>
<dl> 
<dt><b>-u</b></dt> 
<dd>Print the current filesystem UUID (Universally Unique IDentifier).</dd> 
<dt><b>-c 0</b>|<b>1</b></dt> 
<dd>Enable (1) or disable (0) lazy-counters in the filesystem.</dd>
<dd>Lazy-counters may not be disabled on Version 5 superblock filesystems (i.e. those with metadata CRCs enabled).</dd> 
 
<dd>In other words, this option only applies to the deprecated V4 format.</dd> 
 
<dd>This operation may take quite a bit of time on large filesystems as the entire filesystem needs to be scanned when this option is changed.</dd> 
 
<dd>With lazy-counters enabled, the superblock is not modified or logged on every change of the free-space and inode counters. Instead, enough information is kept in other parts of the filesystem to be able to maintain the counter values without needing to keep them in the superblock. This gives significant improvements in performance on some configurations and metadata intensive workloads.</dd></dl>
<dl> 
<dt><b>-L</b><i> label</i></dt> 
<dd>Set the filesystem label to <i>label</i>. XFS filesystem labels can be at most 12 characters long; if <i>label</i> is longer than 12 characters, <b>xfs_admin</b> will truncate it and print a warning message. The filesystem label can be cleared using the special &quot;<b>--</b>&quot; value for <i>label</i>.</dd> 
<dt><b>-O</b><i> feature1</i><b>=</b><i>status</i><b>,</b><i>feature2</i><b>=</b><i>status...</i></dt> 
<dd>Add or remove features on an existing V5 filesystem. The features should be specified as a comma-separated list. <i>status</i> should be either 0 to disable the feature or 1 to enable the feature. Note, however, that most features cannot be disabled.</dd>
<dd><b>NOTE:</b> Administrators must ensure the filesystem is clean by running <b>xfs_repair -n</b> to inspect the filesystem before performing the upgrade. If corruption is found, recovery procedures (e.g. reformat followed by restoration from backup; or running <b>xfs_repair</b> without the <b>-n</b>) must be followed to clean the filesystem.</dd> 
 
<dd>Supported features are as follows:</dd></dl> <dl> 
<dt><b>inobtcount</b></dt> 
<dd>Keep a count the number of blocks in each inode btree in the AGI. This reduces mount time by speeding up metadata space reservation calculations. The filesystem cannot be downgraded after this feature is enabled. Once enabled, the filesystem will not be writable by older kernels. This feature was added to Linux 5.10.</dd> 
<dt><b>bigtime</b></dt> 
<dd>Upgrade a filesystem to support larger timestamps up to the year 2486. The filesystem cannot be downgraded after this feature is enabled. Once enabled, the filesystem will not be mountable by older kernels. This feature was added to Linux 5.10.</dd> 
<dt><b>nrext64</b></dt> 
<dd>Upgrade a filesystem to support large per-inode extent counters. The maximum data fork extent count will be 2^48 - 1, while the maximum attribute fork extent count will be 2^32 - 1. The filesystem cannot be downgraded after this feature is enabled. Once enabled, the filesystem will not be mountable by older kernels. This feature was added to Linux 5.19.</dd> 
<dt><b>exchange</b></dt> 
<dd>Upgrade a filesystem to support atomic file content exchanges through the XFS_IOC_EXCHANGE_RANGE ioctl, and to support online repairs of directories, extended attributes, symbolic links, and realtime free space metadata. The filesystem cannot be downgraded after this feature is enabled. Once enabled, the filesystem will not be mountable by older kernels.</dd>
</dl> <dl> 
<dt><b>-U</b><i> uuid</i></dt> 
<dd>Set the UUID of the filesystem to <i>uuid</i>. A sample UUID looks like this: &quot;c1b9d5a2-f162-11cf-9ece-0020afc76f16&quot;. The <i>uuid</i> may also be <b>nil</b>, which will set the filesystem UUID to the null UUID. The <i>uuid</i> may also be <b>generate</b>, which will generate a new UUID for the filesystem. Note that on CRC-enabled filesystems, this will set an incompatible flag such that older kernels will not be able to mount the filesystem. To remove this incompatible flag, use <b>restore</b>, which will restore the original UUID and remove the incompatible feature flag as needed.</dd> 
<dt><b>-r</b><i> rtdev</i></dt> 
<dd>Specifies the device special file where the filesystem's realtime section resides. Only for those filesystems which use a realtime section.</dd> 
<dt><b>-V</b></dt> 
<dd>Prints the version number and exits.</dd>
</dl>
<p>The <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) manual entry describes how to mount a filesystem using its label or UUID, rather than its block special device name.</p> <h2>SEE ALSO</h2>
<p><b>mkfs.xfs</b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), <b><a href="/docs/linux/man/8-xfs_db/">xfs_db</a></b>(8), <b><a href="/docs/linux/man/8-xfs_growfs/">xfs_growfs</a></b>(8), <b><a href="/docs/linux/man/8-xfs_repair/">xfs_repair</a></b>(8), <b><a href="/docs/linux/man/5-xfs/">xfs</a></b>(5).</p>
