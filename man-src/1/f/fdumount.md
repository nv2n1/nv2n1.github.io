---
title: "fdumount(1)"
name: "fdumount"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fdumount/"
description: "fdmount – Floppy disk mount utility"
---

<p>fdmount - Floppy disk mount utility</p>

 <h2>Note</h2>
<p>This manpage has been automatically generated from fdutils's texinfo documentation. However, this process is only approximative, and some items, such as cross-references, footnotes and indices are lost in this translation process. Indeed, these items have no appropriate representation in the manpage format. Moreover, only the items specific to each command have been translated, and the general information about fdutils has been dropped in the manpage version. Thus I strongly advise you to use the original texinfo doc.</p>
<dl> 
<dt>*   </dt> 
<dd>To generate a printable copy from the texinfo doc, run the following commands:  <pre>
    ./configure; make dvi; dvips fdutils.dvi</pre>  </dd> 
<dt>*   </dt> 
<dd>To generate a HTML copy, run:  <pre>
    ./configure; make html</pre> <p>A pre-made HTML can be found at: `http://www.tux.org/pub/knaff/fdutils'</p> </dd> 
<dt>*   </dt> 
<dd>To generate an info copy (browsable using emacs' info mode), run:  <pre>
    ./configure; make info</pre>  </dd>
</dl>
<p>The texinfo doc looks most pretty when printed or as HTML. Indeed, in the info version certain examples are difficult to read due to the quoting conventions used in info.</p> <h2>Description</h2>
<pre>fdmount [-l] [--list] [-d] [--daemon] [--detach]
[-i <i>interval</i>] [--interval <i>interval</i>] [-o <i>mount-options</i>]
[-r] [-readonly] [-s] [--sync] [--nosync] [--nodev]
[--nosuid] [--noexec] [-f] [--force] [-h] [--help]
[<i>drivename</i>] [<i>mountpoint</i>]

fdumount [-f] [--force] [<i>drivename</i>]

fdlist

fdmountd [-i <i>interval</i>] [--interval <i>interval</i>] [-r]
[-readonly] [-s] [--sync] [--nosync] [--nodev]
[--nosuid] [--noexec] [--help] [<i>drivename</i>] [<i>mountpoint</i>]]
</pre>
<p>The fdmount program mounts a floppy disk in the specified drive. It tries to figure out the exact format and filesystem type of the disk from data in the disk's boot sector or super block and the auto-detected track layout.</p>
<p>Currently, fdmount supports the filesystems minix, ext, ext2, xia, and msdos, and includes special support for disks formatted by the 2M utility for MS-DOS.</p>
<p>It also checks whether the disk is write protected, in which case it is mounted read-only.</p>
<p>The symbolic <i>drivename</i> is (currently) one of `fd[0-7]', corresponding to the special device files `/dev/fd[0-7]'. If <i>drivename</i> is not specified, `fd0' is assumed.</p>
<p>The disk is mounted on the directory <i>mountpoint</i>, if specified, or on `/fd[0-7]'. In either case, the mount point must be an existing, writable directory.</p>
<p><b>Due to a bug in the floppy driver (?), the polling interval (-i</b> <b>flag) must be longer than the spindown offset. Thus you need to do (for</b> <b>example) floppycontrol --spindown 99 before starting fdmountd in daemon</b> <b>mode</b></p> <h2>Options</h2>
<dl> 
<dt>-l <i>--list</i> </dt> 
<dd>List all known drives with their symbolic name, type, and mount status.</dd> 
<dt>-d <i>--daemon</i> </dt> 
<dd>Run in daemon mode (see below).</dd> 
<dt>--detach </dt> 
<dd>Runs daemon in background, and detaches it from its tty. Messages produced after the fork are logged to syslog.</dd> 
<dt>-p <i>file</i> </dt> 
<dd></dd> 
<dt>--pidfile <i>file</i></dt> 

<dd>Dumps the process id of the daemon to <i>file</i>. This makes killing the daemon easier: kill -9 `cat <i>file</i>`</dd></dl>
<dl> 
<dt>-i <i>interval</i> </dt> 
<dd></dd> 
<dt>--interval <i>interval</i></dt> 
<dd>Set the polling interval for daemon mode. The unit for <i>interval</i> is 0.1 seconds, the default value is 10 (i.e. 1 second).</dd> 
<dt>-o <i>options</i> </dt> 
<dd></dd> 
<dt>--options <i>options</i></dt> 
<dd>Sets filesystem-specific options. So far, these are only available for DOS and Ext2 disks. The following DOS options are supported: check, conv, dotsOK, debug, fat, quiet, blocksize. The following Ext2 options are supported: check, errors, grpid, bsdgroups, nogrpid, sysvgroups, bsddf, minixdf, resgid, debug, nocheck. When running as a daemon, options not applying to the disk that is inserted (because of its filesystem type) are not passed to mount.</dd> 
<dt>-r <i>--readonly</i> </dt> 
<dd>Mount the disk read-only. This is automatically assumed if the disk is write protected.</dd> 
<dt>-s <i>--sync</i> </dt> 
<dd>Mount with the SYNC option.</dd> 
<dt>--nosync </dt> 
<dd>Mounts without the SYNC option, even when running as daemon.</dd> 
<dt>--nodev </dt> 
<dd>Mount with the NODEV option. Ignored for msdos filesystems, otherwise always set for non-root users.</dd> 
<dt>--nosuid </dt> 
<dd>Mount with the NOSUID option. Ignored for msdos filesystems, otherwise always set for non-root users.</dd> 
<dt>--noexec </dt> 
<dd>Mount with the NOEXEC option.</dd> 
<dt>-f <i>--force</i> </dt> 
<dd>Attempt a mount or unmount operation even `/etc/mtab' says that the drive is already mounted, or not mounted, respectively. This option is useful if `/etc/mtab' got out of sync with the actual state for some reason.</dd> 
<dt>-h <i>--help</i> </dt> 
<dd>Show short parameter description</dd>
</dl> <h2>Security</h2>
<p>When mounting on the default mount point, the mount points' owner is set to the current user, and the access flags according to the user's umask. For a specified mountpoint, owner and permissions are left unchanged. Default mount points are called /fd0, /fd1, ... , /fd7.</p>
<p>The user running fdmount must have read access to the floppy device for read only mounts, and read/write access for read/write mounts.</p>
<p>Fdmount can be run suid root, allowing users to mount floppy disks. The following restrictions are placed upon non-root users:</p>
<dl> 
<dt>*   </dt> 
<dd>If a mountpoint is specified explicitly, it must be owned by the user.</dd> 
<dt>*   </dt> 
<dd>A user may only unmount a disk if the mount point is owned by the user, or if it the disk has been mounted by the same user.</dd> 
<dt>*   </dt> 
<dd>Non-msdos disks are automatically mounted with the nodev and nosuid flags set.</dd>
</dl>
<p>However, <b>do not rely on fdmount being secure at the moment</b>.</p> <h2>Daemon mode</h2>
<p>In daemon mode, the specified drive is periodically checked and if a disk is inserted, it is automatically mounted.</p>
<p>When the disk is removed, it is automatically unmounted. However, it is recommended to unmount the disk manually <i>before</i> removing it. In order to limit corruption, disks are mounted with the SYNC option when running in daemon mode, unless the --nosync flag is given.</p>
<p>Note that this mode has some potential drawbacks:</p>
<dl> 
<dt>*   </dt> 
<dd>Some floppy drives have to move the drive head physically in order to reset the disk change signal. It is strongly recommended not to use daemon mode with these drives. See section floppycontrol, for details.</dd> 
<dt>*   </dt> 
<dd>If a disk does not contain a filesystem (e.g. a tar archive), the mount attempt may slow down initial access.</dd> 
<dt>*   </dt> 
<dd>As fdmount cannot identify the user trying to use the disk drive, there is no way to protect privacy. Disks are always mounted with public access permissions set.</dd>
</dl> <h2>Diagnostics</h2>
<dl> 
<dt>error opening device <i>name</i> </dt> 
 
<dt>error reading boot/super block </dt> 
<dd>fdmount failed to read the first 1K of the disk. The disk might be damaged, unformatted, or it may have a format which is unsupported by the FDC or the Linux kernel.</dd> 
<dt>unknown filesystem type </dt> 
<dd>No magic number of any of the supported filesystems (see above) could be identified.</dd> 
<dt>sorry, can′t figure out format (<i>fs</i> filesystem) </dt> 
<dd>The size of the filesystem on the disk is incompatible with the track layout detected by the kernel and an integer number of tracks. This may occur if the filesystem uses only part of the disk, or the track layout was detected incorrectly by the kernel.</dd> 
<dt>failed to mount <i>fs&gt; &lt;size</i>K-disk </dt> 
<dd>The actual mount system call failed.</dd> 
<dt>failed to unmount </dt> 
<dd>The actual unmount system call failed.</dd> 
<dt>cannot create lock file /etc/mtab~ </dt> 
<dd>If `/etc/mtab~' exists, you should probably delete it. Otherwise, check permissions.</dd> 
<dt>Can′t access <i>mountpoint</i> </dt> 
<dd>Most probably, the default or specified mount point does not exist. Use mkdir.</dd> 
<dt><i>mountpoint</i> is not a directory </dt> 
<dd>The mountpoint is not a directory.</dd> 
<dt>not owner of <i>mountpoint</i> </dt> 
<dd>Non-root users must own the directory specified as mount point. (This does not apply for the default mount points, /fd[0-3].)</dd> 
<dt>No write permission to <i>mountpoint</i> </dt> 
<dd>Non-root users must have write permission on the mount point directory.</dd> 
<dt>Not owner of mounted directory: UID=<i>uid</i> </dt> 
<dd>Non-root users cannot unmount if the mount point is owned (i.e. the disk was mounted) by another user.</dd> 
<dt>invalid drive name </dt> 
<dd>Valid drive names are `fd0', `fd1', etc.</dd> 
<dt>drive <i>name</i> does not exist </dt> 
<dd>The drive does not exist physically, is unknown to the Linux kernel, or is an unknown type.</dd> 
<dt>Drive <i>name</i> is mounted already </dt> 
<dd>Trying to mount a drive which appears to be mounted already. Use the --force option if you think this is wrong.</dd> 
<dt>Drive <i>name</i> is not mounted </dt> 
<dd>Trying to unmount a drive which does not appear to be mounted. Use the --force option if you think this is wrong.</dd> 
<dt>ioctl(...) failed </dt> 
<dd>If this occurs with the FDGETDRVTYP or FDGETDRVSTAT, ioctl's you should probably update your Linux kernel.</dd> 
<dt>mounted <i>fs</i> <i>size</i>-disk (<i>options</i>) </dt> 
<dd>Success message.</dd>
</dl> <h2>Bugs</h2>
<dl> 
<dt>*   </dt> 
<dd>Fdmount should be more flexible about drive names and default mount points (currently hard coded).</dd> 
<dt>*   </dt> 
<dd>Probably not very secure yet (when running suid root). Untested with ext and xia filesystems.</dd> 
<dt>*   </dt> 
<dd>Can't specify filesystem type and disk layout explicitly.</dd> 
<dt>*   </dt> 
<dd>In daemon mode, the drive light stays on all the time.</dd> 
<dt>*   </dt> 
<dd>Some newer filesystem types, such as vfat are not yet supported.</dd>
</dl> <h2>See Also</h2>
<p>Fdutils' texinfo doc</p>
