---
title: "mount.nilfs2(8)"
name: "mount-nilfs2"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mount-nilfs2/"
description: "mount.nilfs2 – mount a NILFS2 file system"
---

<p>mount.nilfs2 – mount a NILFS2 file system</p> <h2>SYNOPSIS</h2>
<p>mount -t nilfs2 [-finrvw] [-o options [,...]] device dir mount -t nilfs2 [-finrvw] [-o options [,...]] device | dir</p><p>mount.nilfs2 [-fnrvw] [-o options [,...]] device dir</p><p>mount.nilfs2 [-V]</p><h2>DESCRIPTION</h2>
<p><b>mount.nilfs2</b> serves to attach a NILFS2 file system on the specified directory <i>dir</i>. It is intended to be executed from <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), and will invoke the garbage collector <b><a href="/docs/linux/man/8-nilfs_cleanerd/">nilfs_cleanerd</a></b>(8) after an actual mount system call has succeeded. Conversely, <b>umount.nilfs2</b>(8) will shutdown the garbage collector before detaching the file system.</p>
<p>The standard command line interface is the first form:</p>
<p><br/>
<b>mount -t nilfs2</b><i> [options] device dir</i></p><p>This tells the kernel to attach the NILFS2 file system on <i>device</i> at the directory <i>dir</i>. With the second form, the mount program tries to find out a missing <i>device</i> or <i>dir</i> argument from the <i>/etc/fstab</i> table.</p><p>The third form, which directly invokes <b>mount.nilfs2</b>, is also usable since <b>mount.nilfs2</b> maintains by itself the system mount state such as the list of mounted file systems described in <i>/etc/mtab</i>. However, the first or the second form is usually recommended because some expansive options are not supported by the third form.</p> <h2>OPTIONS</h2>
<p>The full set of options used by an invocation of <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) is determined by extracting the options from the <i>fstab</i> table, then applying any options specified by the <b>-o</b> argument, and finally applying a <b>-r</b> or <b>-w</b> option, when present.</p>
<p>See <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) for the full set of options. Commonly used options are as follows:</p>
<dl> 
<dt><b>-V</b></dt> 
<dd>Output version.</dd> 
<dt><b>-f</b></dt> 
<dd>Fakes mounting the file system, meaning that the actual system call will be skipped. This option is used to add entries for devices that were mounted earlier with the <b>-n</b> option. It can also be used for invoking <b><a href="/docs/linux/man/8-nilfs_cleanerd/">nilfs_cleanerd</a></b>(8) skipped previously.</dd> 
<dt><b>-i</b></dt> 
<dd>Don't call <b>mount.nilfs2</b>. This disables garbage collection and handling of pseudo mount options.</dd> 
<dt><b>-n</b></dt> 
<dd>Mount without writing in <i>/etc/mtab</i>. This is necessary for example when <i>/etc</i> is on a read-only file system.</dd> 
<dt><b>-r</b></dt> 
<dd>Mount the file system read-only. A synonym is <b>&quot;-o ro&quot;</b>.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode.</dd> 
<dt><b>-w</b></dt> 
<dd>Mount the file system read/write. This is the default. A synonym is <b>&quot;-o rw&quot;</b>.</dd> 
<dt><b>-o</b></dt> 
<dd>Options are specified with a <b>-o</b> flag followed by a comma separated string of options. Some of these options are only useful when they appear in the <i>/etc/fstab</i> file. For standard filesystem options, see <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8).</dd>
</dl> <h2>NILFS2 SPECIFIC MOUNT OPTIONS</h2>
<p>The following options apply only to the NILFS2 filesystem. They all follow the <b>-o</b> flag.</p>
<dl> 
<dt><b>barrier</b> / <b>nobarrier</b></dt> 
<dd>These options enable/disable (default is enabled) barrier writes for the block I/O to a lower device. The barrier write serves an important role to ensure consistency of filesystems after a system crash or power failure. NILFS2 uses this feature by default to assure the reliability. For devices not supporting the barrier write, it will be disabled automatically and a warning will be logged.</dd> 
<dt><b>cp=<b></b><i>checkpoint-number</i><b></b></b></dt> 
<dd>Specify the <i>checkpoint-number</i> of the snapshot to be mounted. Checkpoints and snapshots are listed by <b><a href="/docs/linux/man/1-lscp/">lscp</a></b>(1). Only the checkpoints marked as snapshot are mountable with this option. Note that the read-only mount option must be specified together.</dd> 
<dt><b>errors=continue</b> / <b>errors=remount-ro</b> / <b>errors=panic</b></dt> 
<dd>Define the behaviour when an error is encountered. (Either ignore errors and just mark the file system erroneous and continue, or remount the file system read-only, or panic and halt the system.) The default is remount-ro. In earlier kernels than Linux 2.6.35, continue was the default.</dd> 
<dt><b>pp=<b></b><i>protection-period</i><b></b></b></dt> 
<dd>Specify the <i>protection-period</i> for the cleaner daemon (in seconds). nilfs_cleanerd never deletes recent checkpoints whose elapsed time from its creation is smaller than <i>protection-period</i>.</dd> 
<dt><b>nogc</b></dt> 
<dd>Disable garbage collection. The cleaner daemon will not be started. It can be be started manually, but in that case it must also be stopped manually before unmounting.</dd> 
<dt><b>order=relaxed</b> / <b>order=strict</b></dt> 
<dd>Specify order semantics for file data. Metadata is always written to follow the POSIX semantics about the order of filesystem operations.</dd>
</dl> <dl> 
<dt><b>relaxed</b></dt> 
<dd>Apply relaxed order semantics that allows modified data blocks to be written to disk without making a checkpoint if no metadata update is going. This mode is equivalent to the ordered data mode of the ext3 filesystem except for the updates on data blocks still conserve atomicity. This will improve synchronous write performance for overwriting. This is the default mode.</dd> 
<dt><b>strict</b></dt> 
<dd>Apply strict in-order semantics that preserves sequence of all file operations including overwriting of data blocks. That means, it is guaranteed that no overtaking of events occurs in the recovered file system after a crash. Unlike journaling filesystems, NILFS2 does not write a same block twice to disk. So there is no significant performance degradation in comparison with the relaxed mode except for file overwriting.</dd>
</dl> <dl> 
<dt><b>norecovery</b></dt> 
<dd>Disable recovery of the filesystem on mount. This disables every write access on the device for read-only mounts or snapshots. This option will fail for r/w mounts on an unclean volume.</dd> 
<dt><b>discard</b> / <b>nodiscard</b></dt> 
<dd>These options enable/disable (default is disabled) the use of discard/TRIM commands. The discard/TRIM commands are sent to the underlying block device when blocks are freed. This is useful for SSD devices and sparse/thinly-provisioned LUNs. (since 2.6.34).</dd>
</dl> <h2>RETURN CODES</h2>
<p>The return codes of <b>mount.nilfs2</b> conform to those of <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8); the following codes could be returned (the bits can be ORed):</p>
<dl> 
<dt><b>0</b></dt> 
<dd>success</dd> 
<dt><b>1</b></dt> 
<dd>incorrect invocation or permissions</dd> 
<dt><b>2</b></dt> 
<dd>system error (out of memory, cannot fork, no more loop devices)</dd> 
<dt><b>4</b></dt> 
<dd>internal bug</dd> 
<dt><b>8</b></dt> 
<dd>user interrupt</dd> 
<dt><b>16</b></dt> 
<dd>problems writing or locking /etc/mtab</dd> 
<dt><b>32</b></dt> 
<dd>mount failure</dd> 
<dt><b>64</b></dt> 
<dd>some mount succeeded</dd>
</dl> <h2>AUTHOR</h2>
<p><b>mount.nilfs2</b> is written by Ryusuke Konishi &lt;konishi.ryusuke@gmail.com&gt; for NILFS2, based on the mount program included in the util-linux package.</p> <h2>AVAILABILITY</h2>
<p><b>mount.nilfs2</b> is part of the nilfs-utils package and is available from https://nilfs.sourceforge.io.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-nilfs/">nilfs</a></b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), <b>umount.nilfs2</b>(8), <b><a href="/docs/linux/man/8-nilfs_cleanerd/">nilfs_cleanerd</a></b>(8), <b><a href="/docs/linux/man/1-lscp/">lscp</a></b>(1).</p>
