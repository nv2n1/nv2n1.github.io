---
title: "umount(8)"
name: "umount"
section: "8"
letter: "u"
url: "/docs/linux/man/8-umount/"
description: "umount – unmount filesystems"
---

<p>umount – unmount filesystems</p> <h2>SYNOPSIS</h2>
<p>umount -a [-dflnrv] [-t fstype] [-O option...]</p><p>umount [-dflnrv] {directory|device}</p><p>umount -h|-V</p><h2>DESCRIPTION</h2>
<p>The <b>umount</b> command detaches the mentioned filesystem(s) from the file hierarchy. A filesystem is specified by giving the directory where it has been mounted. Giving the special device on which the filesystem lives may also work, but is obsolete, mainly because it will fail in case this device was mounted on more than one directory.</p>
<p>Note that a filesystem cannot be unmounted when it is 'busy' - for example, when there are open files on it, or when some process has its working directory there, or when a swap file on it is in use. The offending process could even be <b>umount</b> itself - it opens libc, and libc in its turn may open for example locale files. A lazy unmount avoids this problem, but it may introduce other issues. See <b>--lazy</b> description below.</p> <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--all</b></p>
<p>All of the filesystems described in <i>/proc/self/mountinfo</i> (or in deprecated <i>/etc/mtab</i>) are unmounted, except the proc, devfs, devpts, sysfs, rpc_pipefs and nfsd filesystems. This list of the filesystems may be replaced by <b>--types</b> umount option.</p>
<p><b>-A</b>, <b>--all-targets</b></p>
<p>Unmount all mountpoints in the current mount namespace for the specified filesystem. The filesystem can be specified by one of the mountpoints or the device name (or UUID, etc.). When this option is used together with <b>--recursive</b>, then all nested mounts within the filesystem are recursively unmounted. This option is only supported on systems where <i>/etc/mtab</i> is a symlink to <i>/proc/mounts</i>.</p>
<p><b>-c</b>, <b>--no-canonicalize</b></p>
<p>Do not canonicalize paths. The paths canonicalization is based on <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) and <b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2) system calls. These system calls may hang in some cases (for example on NFS if server is not available). The option has to be used with canonical path to the mount point.</p><p>This option is silently ignored by <b>umount</b> for non-root users.</p>
<p>For more details about this option see the <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) man page. Note that <b>umount</b> does not pass this option to the <b>/sbin/umount.</b><i>type</i> helpers.</p> <p><b>-d</b>, <b>--detach-loop</b></p>
<p>When the unmounted device was a loop device, also free this loop device. This option is unnecessary for devices initialized by <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), in this case &quot;autoclear&quot; functionality is enabled by default.</p>
<p><b>--fake</b></p>
<p>Causes everything to be done except for the actual system call or umount helper execution; this 'fakes' unmounting the filesystem. It can be used to remove entries from the deprecated <i>/etc/mtab</i> that were unmounted earlier with the <b>-n</b> option.</p>
<p><b>-f</b>, <b>--force</b></p>
<p>Force an unmount (in case of an unreachable NFS system).</p><p>Note that this option does not guarantee that umount command does not hang. It’s strongly recommended to use absolute paths without symlinks to avoid unwanted <b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2) and <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) system calls on unreachable NFS in <b>umount</b>.</p> <p><b>-i</b>, <b>--internal-only</b></p>
<p>Do not call the <b>/sbin/umount.</b><i>filesystem</i> helper even if it exists. By default such a helper program is called if it exists.</p>
<p><b>-l</b>, <b>--lazy</b></p>
<p>Lazy unmount. Detach the filesystem from the file hierarchy now, and clean up all references to this filesystem as soon as it is not busy anymore.</p><p>A system reboot would be expected in near future if you’re going to use this option for network filesystem or local filesystem with submounts. The recommended use-case for <b>umount -l</b> is to prevent hangs on shutdown due to an unreachable network share where a normal <b>umount</b> will hang due to a downed server or a network partition. Remounts of the share will not be possible.</p> <p><b>-N</b>, <b>--namespace</b> <i>ns</i></p>
<p>Perform <b>umount</b> in the mount namespace specified by <i>ns</i>. <i>ns</i> is either PID of process running in that namespace or special file representing that namespace.</p><p><b>umount</b> switches to the namespace when it reads <i>/etc/fstab</i>, writes <i>/etc/mtab</i> (or writes to <i>/run/mount</i>) and calls <b><a href="/docs/linux/man/2-umount/">umount</a></b>(2) system call, otherwise it runs in the original namespace. It means that the target mount namespace does not have to contain any libraries or other requirements necessary to execute <b><a href="/docs/linux/man/2-umount/">umount</a></b>(2) command.</p>
<p>See <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7) for more information.</p> <p><b>-n</b>, <b>--no-mtab</b></p>
<p>Unmount without writing in <i>/etc/mtab</i>.</p>
<p><b>-O</b>, <b>--test-opts</b> <i>option</i>...</p>
<p>Unmount only the filesystems that have the specified option set in <i>/etc/fstab</i>. More than one option may be specified in a comma-separated list. Each option can be prefixed with <b>no</b> to indicate that no action should be taken for this option.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Suppress &quot;not mounted&quot; error messages.</p>
<p><b>-R</b>, <b>--recursive</b></p>
<p>Recursively unmount each specified directory. Recursion for each directory will stop if any unmount operation in the chain fails for any reason. The relationship between mountpoints is determined by <i>/proc/self/mountinfo</i> entries. The filesystem must be specified by mountpoint path; a recursive unmount by device name (or UUID) is unsupported. Since version 2.37 it umounts also all over-mounted filesystems (more filesystems on the same mountpoint).</p>
<p><b>-r</b>, <b>--read-only</b></p>
<p>When an unmount fails, try to remount the filesystem read-only.</p>
<p><b>-t</b>, <b>--types</b> <i>type</i>...</p>
<p>Indicate that the actions should only be taken on filesystems of the specified <i>type</i>. More than one type may be specified in a comma-separated list. The list of filesystem types can be prefixed with <b>no</b> to indicate that no action should be taken for all of the mentioned types. Note that <b>umount</b> reads information about mounted filesystems from kernel (<i>/proc/mounts</i>) and filesystem names may be different than filesystem names used in the <i>/etc/fstab</i> (e.g., &quot;nfs4&quot; vs. &quot;nfs&quot;).</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Verbose mode.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>NON-SUPERUSER UMOUNTS</h2>
<p>Normally, only the superuser can umount filesystems. However, when <i>fstab</i> contains the <b>user</b> option on a line, anybody can umount the corresponding filesystem. For more details see <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) man page.</p>
<p>Since version 2.34 the <b>umount</b> command can be used to perform umount operation also for fuse filesystems if kernel mount table contains user’s ID. In this case <i>fstab</i> <b>user=</b> mount option is not required.</p>
<p>Since version 2.35 <b>umount</b> command does not exit when user permissions are inadequate by internal <b>libmount</b> security rules. It drops suid permissions and continue as regular non-root user. This can be used to support use-cases where root permissions are not necessary (e.g., fuse filesystems, user namespaces, etc).</p> <h2>LOOP DEVICE</h2>
<p>The <b>umount</b> command will automatically detach loop device previously initialized by <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) command independently of <i>/etc/mtab</i>.</p>
<p>In this case the device is initialized with &quot;autoclear&quot; flag (see <b><a href="/docs/linux/man/8-losetup/">losetup</a></b>(8) output for more details), otherwise it’s necessary to use the option <b>--detach-loop</b> or call <b>losetup -d</b> <i>device</i>. The autoclear feature is supported since Linux 2.6.25.</p>
<p>Note that since Linux v3.7 kernel uses &quot;lazy device destruction&quot;. The system just marks the loop device by autoclear flag and destroys it later. If you need to wait for a complete removal of the loop device, call <b>udevadm settle</b> after <b>umount</b>.</p> <h2>EXIT STATUS</h2>
<p><b>umount</b> has the following exit status values (the bits can be ORed):</p>
<p><b>0</b></p>
<p>success</p>
<p><b>1</b></p>
<p>incorrect invocation or permissions</p>
<p><b>2</b></p>
<p>system error (out of memory, cannot fork, no more loop devices)</p>
<p><b>4</b></p>
<p>internal <b>mount</b> bug</p>
<p><b>8</b></p>
<p>user interrupt</p>
<p><b>16</b></p>
<p>problems writing or locking <i>/etc/mtab</i></p>
<p><b>32</b></p>
<p>mount failure</p>
<p><b>64</b></p>
<p>some umount succeeded</p><p>The command <b>umount -a</b> returns 0 (all succeeded), 32 (all failed), or 64 (some failed, some succeeded).</p> <p><b>126</b></p>
<p>failed to execute external /sbin/umount.&lt;type&gt; mount helper (since util-linux v2.41)</p> <h2>EXTERNAL HELPERS</h2>
<p>The syntax of external unmount helpers is:</p> <p><b>umount.</b><i>suffix</i> {<i>directory</i>|<i>device</i>} [<b>-flnrv</b>] [<b>-N</b> <i>namespace</i>] [<b>-t</b> <i>type</i>.<i>subtype</i>] <br/>
</p> <p>where <i>suffix</i> is the filesystem type (or the value from a <b>uhelper=</b> or <b>helper=</b> marker in the mtab file). The <b>-t</b> option can be used for filesystems that have subtype support. For example:</p> <p><b>umount.fuse -t fuse.sshfs</b> <br/>
</p> <p>A <b>uhelper=</b><i>something</i> marker (unprivileged helper) can appear in the <i>/etc/mtab</i> file when ordinary users need to be able to unmount a mountpoint that is not defined in <i>/etc/fstab</i> (for example for a device that was mounted by <b><a href="/docs/linux/man/1-udisks/">udisks</a></b>(1)).</p>
<p>A <b>helper=</b><i>type</i> marker in the <i>mtab</i> file will redirect all unmount requests to the <b>/sbin/umount.</b><i>type</i> helper independently of UID.</p>
<p>Note that <i>/etc/mtab</i> is currently deprecated and <b>helper=</b> and other userspace mount options are maintained by <b>libmount</b>.</p>
<p>The exit status value of the helper is returned as the exit status of <b><a href="/docs/linux/man/8-umount/">umount</a></b>(8). The value 126 is used if the mount helper program is found, but the <b><a href="/docs/linux/man/3-execl/">execl</a></b>(3) failed.</p> <h2>ENVIRONMENT</h2>
<p><b>LIBMOUNT_FSTAB</b>=&lt;path&gt;</p>
<p>overrides the default location of the <i>fstab</i> file (ignored for <b>suid</b>)</p>
<p><b>LIBMOUNT_DEBUG</b>=all</p>
<p>enables <b>libmount</b> debug output</p> <h2>FILES</h2>
<p><i>/etc/mtab</i></p>
<p>table of mounted filesystems (deprecated and usually replaced by symlink to <i>/proc/mounts</i>)</p>
<p><i>/etc/fstab</i></p>
<p>table of known filesystems</p>
<p><i>/proc/self/mountinfo</i></p>
<p>table of mounted filesystems generated by kernel.</p> <h2>HISTORY</h2>
<p>A <b>umount</b> command appeared in Version 6 AT&amp;T UNIX.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-umount/">umount</a></b>(2), <b><a href="/docs/linux/man/8-losetup/">losetup</a></b>(8), <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>umount</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
