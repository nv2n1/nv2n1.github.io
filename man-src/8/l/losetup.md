---
title: "losetup(8)"
name: "losetup"
section: "8"
letter: "l"
url: "/docs/linux/man/8-losetup/"
description: "losetup – set up and control loop devices"
---

<p>losetup – set up and control loop devices</p> <h2>SYNOPSIS</h2>
<p>Set up a loop device:</p><p>losetup [options] -f|loopdev file</p><p>Get info:</p><p>losetup [-l] [-a|loopdev]</p><p>losetup -j file [-o offset]</p><p>Recalibrate the size of a loop device:</p><p>losetup -c loopdev</p><p>Detach loop devices:</p><p>losetup -d loopdev ...</p><p>losetup -D</p><p>Prevent loop devices from getting listed:</p><p>losetup --remove loopdev ...</p><h2>DESCRIPTION</h2>
<p><b>losetup</b> is used to associate loop devices with regular files or block devices, to detach loop devices, and to query the status of a loop device. If only the <i>loopdev</i> argument is given, the status of the corresponding loop device is shown. If no option is given, all loop devices are shown.</p>
<p>Note that the old output format (i.e., <b>losetup -a</b>) with comma-delimited strings is deprecated in favour of the <b>--list</b> output format.</p>
<p>It is possible to create multiple independent loop devices for the same backing file. <b>This setup may be dangerous, can cause data loss, corruption, and overwrites.</b> Use <b>--nooverlap</b> with <b>--find</b> during setup to avoid this problem.</p>
<p>The loop device setup is not an atomic operation when used with <b>--find</b>, and <b>losetup</b> does not protect this operation by any lock. The number of attempts is internally restricted to a maximum of 16. It is recommended to use for example <b><a href="/docs/linux/man/1-flock/">flock</a></b>(1) to avoid a collision in heavily parallel use cases.</p> <h2>OPTIONS</h2>
<p>The <i>size</i> and <i>offset</i> arguments may be followed by the multiplicative suffixes KiB (=1024), MiB (=1024*1024), and so on for GiB, TiB, PiB, EiB, ZiB and YiB (the &quot;iB&quot; is optional, e.g., &quot;K&quot; has the same meaning as &quot;KiB&quot;) or the suffixes KB (=1000), MB (=1000*1000), and so on for GB, TB, PB, EB, ZB and YB.</p>
<p><b>-a</b>, <b>--all</b></p>
<p>Show the status of all loop devices. Note that not all information is accessible for non-root users. See also <b>--list</b>. The old output format (as printed without <b>--list</b>) is deprecated.</p>
<p><b>-d</b>, <b>--detach</b> <i>loopdev</i>...</p>
<p>Detach the file or device associated with the specified loop device(s). Note that since Linux v3.7 kernel uses &quot;lazy device destruction&quot;. The detach operation does not return <b>EBUSY</b> error anymore if device is actively used by system, but it is marked by autoclear flag and destroyed later. Even if the device is not used, the loop device can be destroyed later. If you need to wait for a complete removal of the loop device, call <b>udevadm settle</b> after <b>losetup</b>.</p>
<p><b>-D</b>, <b>--detach-all</b></p>
<p>Detach all associated loop devices.</p>
<p><b>-f</b>, <b>--find</b> [<i>file</i>]</p>
<p>Find the first unused loop device. If a <i>file</i> argument is present, use the found device as loop device. Otherwise, just print its name.</p>
<p><b>--show</b></p>
<p>Display the name of the assigned loop device if the <b>-f</b> option and a <i>file</i> argument are present.</p>
<p><b>-L</b>, <b>--nooverlap</b></p>
<p>Check for conflicts between loop devices to avoid situation when the same backing file is shared between more loop devices. If the file is already used by another device then re-use the device rather than a new one. The option makes sense only with <b>--find</b>.</p>
<p><b>-j</b>, <b>--associated</b> <i>file</i> [<b>-o</b> <i>offset</i>]</p>
<p>Show the status of all loop devices associated with the given <i>file</i>.</p>
<p><b>-o</b>, <b>--offset</b> <i>offset</i></p>
<p>The data start is moved <i>offset</i> bytes into the specified file or device. The <i>offset</i> may be followed by the multiplicative suffixes; see above.</p>
<p><b>--loop-ref</b> <i>string</i></p>
<p>Set the reference string. The backwardly compatible default is to use the backing filename as a reference in the loop setup ioctl (aka lo_file_name). This option overrides this default behavior and sets the reference to the <i>string</i>. The reference may be used by udevd in /dev/loop/by-ref. The Linux kernel does not use the reference at all, but it could be used by some old utils that cannot read the backing file from sysfs. The reference is readable only for the root user (see <b>--output</b> +REF) and it is restricted to 64 bytes.</p>
<p><b>--sizelimit</b> <i>size</i></p>
<p>The data end is set to no more than <i>size</i> bytes after the data start. The <i>size</i> may be followed by the multiplicative suffixes; see above.</p>
<p><b>-b</b>, <b>--sector-size</b> <i>size</i></p>
<p>Set the logical sector size of the loop device in bytes (since Linux 4.14). The option may be used when creating a new loop device as well as a stand-alone command to modify sector size of the already existing loop device.</p>
<p><b>-c</b>, <b>--set-capacity</b> <i>loopdev</i></p>
<p>Force the loop driver to reread the size of the file associated with the specified loop device.</p>
<p><b>-P</b>, <b>--partscan</b></p>
<p>Force the kernel to scan the partition table on a newly created loop device. Note that the partition table parsing depends on sector sizes. The default is sector size is 512 bytes, otherwise you need to use the option <b>--sector-size</b> together with <b>--partscan</b>.</p>
<p><b>-r</b>, <b>--read-only</b></p>
<p>Set up a read-only loop device.</p>
<p><b>--direct-io</b>[<b>=on</b>|<b>off</b>]</p>
<p>Enable or disable direct I/O for the backing file. The default is <b>off</b>. Specifying either <b>--direct-io</b> or <b>--direct-io=on</b> will enable it. But, <b>--direct-io=off</b> can be provided to explicitly turn it off.</p>
<p><b>-l</b>, <b>--list</b></p>
<p>If a loop device or the <b>-a</b> option is specified, print the default columns for either the specified loop device or all loop devices; the default is to print info about all devices. See also <b>--output</b>, <b>--noheadings</b>, <b>--raw</b>, and <b>--json</b>.</p>
<p><b>-O</b>, <b>--output</b> <i>column</i>[,<i>column</i>]...</p>
<p>Specify the columns that are to be printed for the <b>--list</b> output. Use <b>--help</b> to get a list of all supported columns.</p>
<p><b>--output-all</b></p>
<p>Output all available columns.</p>
<p><b>-n</b>, <b>--noheadings</b></p>
<p>Don’t print headings for <b>--list</b> output format.</p>
<p><b>--raw</b></p>
<p>Use the raw <b>--list</b> output format.</p>
<p><b>-J</b>, <b>--json</b></p>
<p>Use JSON format for <b>--list</b> output.</p>
<p><b>--remove</b> <i>loopdev</i>...</p>
<p>Remove the specified loop device(s). The loop device must be unused (not associated with any backing file). This option removes the device node from the system. In most cases, <b>--detach</b> is sufficient for normal use. See the <b>LOOP DEVICE LIFECYCLE</b> section below.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>LOOP DEVICE LIFECYCLE</h2>
<p>Loop devices go through several states during their lifecycle:</p>
<p><b>Creation</b></p>
<p>When <b>losetup</b> associates a loop device with a backing file, it automatically creates the device node (e.g., <i>/dev/loop0</i>) if it doesn’t already exist. This happens on-demand when you use options like <b>-f</b> or specify a loop device explicitly. The device is created using the <b>LOOP_CTL_ADD</b> ioctl.</p>
<p><b>Detachment</b></p>
<p>The <b>-d</b> (<b>--detach</b>) option disassociates the backing file from the loop device using the <b>LOOP_CLR_FD</b> ioctl. After detachment, the loop device node remains in <i>/dev</i> and can be reused for another backing file. Use <b>lsblk -a</b> to see all loop device nodes, including unused ones.</p>
<p><b>Removal</b></p>
<p>The <b>--remove</b> option completely removes the loop device node from the system using the <b>LOOP_CTL_REMOVE</b> ioctl. The device must be detached first (not associated with any backing file). After removal, the device node disappears from <i>/dev</i>.</p> <h2>ENCRYPTION</h2>
<p><b>Cryptoloop is no longer supported in favor of dm-crypt.</b> For more details see <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8).</p> <h2>EXIT STATUS</h2>
<p><b>losetup</b> returns 0 on success, nonzero on failure. When <b>losetup</b> displays the status of a loop device, it returns 1 if the device is not configured and 2 if an error occurred which prevented determining the status of the device.</p> <h2>NOTES</h2>
<p>Since version 2.37 <b>losetup</b> uses <b>LOOP_CONFIGURE</b> ioctl to set up a new loop device by one ioctl call. The old versions use <b>LOOP_SET_FD</b> and <b>LOOP_SET_STATUS64</b> ioctls to do the same.</p> <h2>ENVIRONMENT</h2>
<p><b>LOOPDEV_DEBUG</b>=all</p>
<p>enables debug output.</p>
<p><b>LIBSMARTCOLS_DEBUG</b>=all</p>
<p>enables libsmartcols debug output.</p>
<p><b>LIBSMARTCOLS_DEBUG_PADDING</b>=on</p>
<p>use visible padding characters.</p>
<p><b>LIBSMARTCOLS_JSON</b>=compact|lines</p>
<p>Controls JSON output format when using <b>--json</b>. Supported values are <b>compact</b> for JSON output with minimal whitespace, and <b>lines</b> for JSON Lines format (one JSON object per line). If unset or set to any other value, pretty-printed JSON is used.</p> <h2>FILES</h2>
<p><i>/dev/loop[0..N]</i></p>
<p>loop block devices</p>
<p><i>/dev/loop-control</i></p>
<p>loop control device</p> <h2>EXAMPLE</h2>
<p>The following commands can be used as an example of using the loop device.</p>
 <pre># dd if=/dev/zero of=~/file.img bs=1024k count=10
# losetup --find --show ~/file.img
/dev/loop0
# mkfs -t ext2 /dev/loop0
# mount /dev/loop0 /mnt
...
# umount /dev/loop0
# losetup --detach /dev/loop0</pre> <h2>AUTHORS</h2>
<p><i>Karel Zak</i> &lt;kzak@redhat.com&gt;, based on the original version from <i>Theodore Ts’o</i> &lt;tytso@athena.mit.edu&gt;.</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>losetup</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
