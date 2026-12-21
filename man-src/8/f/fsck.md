---
title: "fsck(8)"
name: "fsck"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fsck/"
description: "fsck – check and repair a Linux filesystem"
---

<p>fsck – check and repair a Linux filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>fsck [-lsAVRTMNP] [-r [fd]] [-C
    [fd]] [-t fstype] [filesystem...] [--]
    [fs-specific-options]</code></pre><h2>DESCRIPTION</h2>
<p><b>fsck</b> is used to check and optionally repair one or more Linux filesystems. <i>filesystem</i> can be a device name (e.g., <i>/dev/hdc1</i>, <i>/dev/sdb2</i>), a mount point (e.g., <i>/</i>, <i>/usr</i>, <i>/home</i>), or a filesystem label or UUID specifier (e.g., UUID=8868abf6-88c5-4a83-98b8-bfc24057f7bd or LABEL=root). Normally, the <b>fsck</b> program will try to handle filesystems on different physical disk drives in parallel to reduce the total amount of time needed to check all of them.</p>
<p>If no filesystems are specified on the command line, and the <b>-A</b> option is not specified, <b>fsck</b> will default to checking filesystems in <i>/etc/fstab</i> serially. This is equivalent to the <b>-As</b> options.</p>
<p>The exit status returned by <b>fsck</b> is the sum of the following conditions:</p>
<p><b>0</b></p>
<p>No errors</p>
<p><b>1</b></p>
<p>Filesystem errors corrected</p>
<p><b>2</b></p>
<p>System should be rebooted</p>
<p><b>4</b></p>
<p>Filesystem errors left uncorrected</p>
<p><b>8</b></p>
<p>Operational error</p>
<p><b>16</b></p>
<p>Usage or syntax error</p>
<p><b>32</b></p>
<p>Checking canceled by user request</p>
<p><b>128</b></p>
<p>Shared-library error</p>
<p>The exit status returned when multiple filesystems are checked is the bit-wise OR of the exit statuses for each filesystem that is checked.</p>
<p>In actuality, <b>fsck</b> is simply a front-end for the various filesystem checkers (<b>fsck</b>.<i>fstype</i>) available under Linux. The filesystem-specific checker is searched for in the <b>PATH</b> environment variable. If the <b>PATH</b> is undefined then fallback to <i>/sbin</i>.</p>
<p>Please see the filesystem-specific checker manual pages for further details.</p> <h2>OPTIONS</h2>
<p><b>-l</b></p>
<p>Create an exclusive <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) lock file (<i>/run/fsck/&lt;diskname&gt;.lock</i>) for whole-disk device. This option can be used with one device only (this means that <b>-A</b> and <b>-l</b> are mutually exclusive). This option is recommended when more <b>fsck</b> instances are executed in the same time. The option is ignored when used for multiple devices or for non-rotating disks. <b>fsck</b> does not lock underlying devices when executed to check stacked devices (e.g. MD or DM) - this feature is not implemented yet.</p>
<p><b>-r</b> [<i>fd</i>]</p>
<p>Report certain statistics for each fsck when it completes. These statistics include the exit status, the maximum run set size (in kilobytes), the elapsed all-clock time and the user and system CPU time used by the fsck run. For example:</p><p><b>/dev/sda1: status 0, rss 92828, real 4.002804, user 2.677592, sys 0.86186</b></p>
<p>GUI front-ends may specify a file descriptor <i>fd</i>, in which case the progress bar information will be sent to that file descriptor in a machine parsable format. For example:</p>
<p><b>/dev/sda1 0 92828 4.002804 2.677592 0.86186</b></p> <p><b>-s</b></p>
<p>Serialize <b>fsck</b> operations. This is a good idea if you are checking multiple filesystems and the checkers are in an interactive mode. (Note: <b><a href="/docs/linux/man/8-e2fsck/">e2fsck</a></b>(8) runs in an interactive mode by default. To make <b><a href="/docs/linux/man/8-e2fsck/">e2fsck</a></b>(8) run in a non-interactive mode, you must either specify the <b>-p</b> or <b>-a</b> option, if you wish for errors to be corrected automatically, or the <b>-n</b> option if you do not.)</p>
<p><b>-t</b> <i>fslist</i></p>
<p>Specifies the type(s) of filesystem to be checked. When the <b>-A</b> flag is specified, only filesystems that match <i>fslist</i> are checked. The <i>fslist</i> parameter is a comma-separated list of filesystems and options specifiers. All of the filesystems in this comma-separated list may be prefixed by a negation operator '<b>no</b>' or '<b>!</b>', which requests that only those filesystems not listed in <i>fslist</i> will be checked. If none of the filesystems in <i>fslist</i> is prefixed by a negation operator, then only those listed filesystems will be checked.</p><p>Options specifiers may be included in the comma-separated <i>fslist</i>. They must have the format <b>opts=</b><i>fs-option</i>. If an options specifier is present, then only filesystems which contain <i>fs-option</i> in their mount options field of <i>/etc/fstab</i> will be checked. If the options specifier is prefixed by a negation operator, then only those filesystems that do not have <i>fs-option</i> in their mount options field of <i>/etc/fstab</i> will be checked.</p>
<p>For example, if <b>opts=ro</b> appears in <i>fslist</i>, then only filesystems listed in <i>/etc/fstab</i> with the <b>ro</b> option will be checked.</p>
<p>For compatibility with Mandrake distributions whose boot scripts depend upon an unauthorized UI change to the <b>fsck</b> program, if a filesystem type of <b>loop</b> is found in <i>fslist</i>, it is treated as if <b>opts=loop</b> were specified as an argument to the <b>-t</b> option.</p>
<p>Normally, the filesystem type is deduced by searching for <i>filesys</i> in the <i>/etc/fstab</i> file and using the corresponding entry. If the type cannot be deduced, and there is only a single filesystem given as an argument to the <b>-t</b> option, <b>fsck</b> will use the specified filesystem type. If this type is not available, then the default filesystem type (currently ext2) is used.</p> <p><b>-A</b></p>
<p>Walk through the <i>/etc/fstab</i> file and try to check all filesystems in one run. This option is typically used from the <i>/etc/rc</i> system initialization file, instead of multiple commands for checking a single filesystem.</p><p>The root filesystem will be checked first unless the <b>-P</b> option is specified (see below). After that, filesystems will be checked in the order specified by the <i>fs_passno</i> (the sixth) field in the <i>/etc/fstab</i> file. Filesystems with a <i>fs_passno</i> value of 0 are skipped and are not checked at all. Filesystems with a <i>fs_passno</i> value of greater than zero will be checked in order, with filesystems with the lowest <i>fs_passno</i> number being checked first. If there are multiple filesystems with the same pass number, <b>fsck</b> will attempt to check them in parallel, although it will avoid running multiple filesystem checks on the same physical disk.</p>
<p><b>fsck</b> does not check stacked devices (RAIDs, dm-crypt, ...) in parallel with any other device. See below for <b>FSCK_FORCE_ALL_PARALLEL</b> setting. The <i>/sys</i> filesystem is used to determine dependencies between devices.</p>
<p>Hence, a very common configuration in <i>/etc/fstab</i> files is to set the root filesystem to have a <i>fs_passno</i> value of 1 and to set all other filesystems to have a <i>fs_passno</i> value of 2. This will allow <b>fsck</b> to automatically run filesystem checkers in parallel if it is advantageous to do so. System administrators might choose not to use this configuration if they need to avoid multiple filesystem checks running in parallel for some reason - for example, if the machine in question is short on memory so that excessive paging is a concern.</p>
<p><b>fsck</b> normally does not check whether the device actually exists before calling a filesystem specific checker. Therefore non-existing devices may cause the system to enter filesystem repair mode during boot if the filesystem specific checker returns a fatal error. The <i>/etc/fstab</i> mount option <b>nofail</b> may be used to have <b>fsck</b> skip non-existing devices. <b>fsck</b> also skips non-existing devices that have the special filesystem type <b>auto</b>.</p> <p><b>-C</b> [<i>fd</i>]</p>
<p>Display completion/progress bars for those filesystem checkers (currently only for ext[234]) which support them. <b>fsck</b> will manage the filesystem checkers so that only one of them will display a progress bar at a time. GUI front-ends may specify a file descriptor <i>fd</i>, in which case the progress bar information will be sent to that file descriptor.</p>
<p><b>-M</b></p>
<p>Do not check mounted filesystems and return an exit status of 0 for mounted filesystems.</p>
<p><b>-N</b></p>
<p>Don’t execute, just show what would be done.</p>
<p><b>-P</b></p>
<p>When the <b>-A</b> flag is set, check the root filesystem in parallel with the other filesystems. This is not the safest thing in the world to do, since if the root filesystem is in doubt things like the <b><a href="/docs/linux/man/8-e2fsck/">e2fsck</a></b>(8) executable might be corrupted! This option is mainly provided for those sysadmins who don’t want to repartition the root filesystem to be small and compact (which is really the right solution).</p>
<p><b>-R</b></p>
<p>When checking all filesystems with the <b>-A</b> flag, skip the root filesystem. (This is useful in case the root filesystem has already been mounted read-write.)</p>
<p><b>-T</b></p>
<p>Don’t show the title on startup.</p>
<p><b>-V</b></p>
<p>Produce verbose output, including all filesystem-specific commands that are executed.</p>
<p><b>-?</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>--version</b></p>
<p>Display version and exit.</p> <h2>FILESYSTEM SPECIFIC OPTIONS</h2>
<p><b>Options which are not understood by fsck are passed to the filesystem-specific checker!</b></p>
<p>These options <b>must</b> not take arguments, as there is no way for <b>fsck</b> to be able to properly guess which options take arguments and which don’t.</p>
<p>Options and arguments which follow the <b>--</b> are treated as filesystem-specific options to be passed to the filesystem-specific checker.</p>
<p>Please note that <b>fsck</b> is not designed to pass arbitrarily complicated options to filesystem-specific checkers. If you’re doing something complicated, please just execute the filesystem-specific checker directly. If you pass <b>fsck</b> some horribly complicated options and arguments, and it doesn’t do what you expect, <b>don’t bother reporting it as a bug.</b> You’re almost certainly doing something that you shouldn’t be doing with <b>fsck</b>. Options to different filesystem-specific fsck’s are not standardized.</p> <h2>ENVIRONMENT</h2>
<p>The <b>fsck</b> program’s behavior is affected by the following environment variables:</p>
<p><b>FSCK_FORCE_ALL_PARALLEL</b></p>
<p>If this environment variable is set, <b>fsck</b> will attempt to check all of the specified filesystems in parallel, regardless of whether the filesystems appear to be on the same device. (This is useful for RAID systems or high-end storage systems such as those sold by companies such as IBM or EMC.) Note that the <i>fs_passno</i> value is still used.</p>
<p><b>FSCK_MAX_INST</b></p>
<p>This environment variable will limit the maximum number of filesystem checkers that can be running at one time. This allows configurations which have a large number of disks to avoid <b>fsck</b> starting too many filesystem checkers at once, which might overload CPU and memory resources available on the system. If this value is zero, then an unlimited number of processes can be spawned. This is currently the default, but future versions of <b>fsck</b> may attempt to automatically determine how many filesystem checks can be run based on gathering accounting data from the operating system.</p>
<p><b>PATH</b></p>
<p>The <b>PATH</b> environment variable is used to find filesystem checkers.</p>
<p><b>FSTAB_FILE</b></p>
<p>This environment variable allows the system administrator to override the standard location of the <i>/etc/fstab</i> file. It is also useful for developers who are testing <b>fsck</b>.</p>
<p><b>LIBBLKID_DEBUG=all</b></p>
<p>enables libblkid debug output.</p>
<p><b>LIBMOUNT_DEBUG=all</b></p>
<p>enables libmount debug output.</p> <h2>FILES</h2>
<p><i>/etc/fstab</i></p> <h2>NOTES</h2>
<p>During boot, <b>systemd</b> does not invoke <b>fsck -A</b>. Instead, it schedules the activation of mounts individually, taking into account dependencies on backing devices, networking, and other factors. Consequently, <b>fsck</b> is called individually for each device.</p> <h2>AUTHORS</h2>
<p><i>Theodore Ts’o</i> &lt;tytso@mit.edu&gt;, <i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5), <b><a href="/docs/linux/man/8-mkfs/">mkfs</a></b>(8), <b>fsck.ext2</b>(8) or <b>fsck.ext3</b>(8) or <b><a href="/docs/linux/man/8-e2fsck/">e2fsck</a></b>(8), <b>fsck.cramfs</b>(8), <b>fsck.jfs</b>(8), <b>fsck.nfs</b>(8), <b>fsck.minix</b>(8), <b>fsck.msdos</b>(8), <b>fsck.vfat</b>(8), <b>fsck.xfs</b>(8), <b><a href="/docs/linux/man/8-reiserfsck/">reiserfsck</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>fsck</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
