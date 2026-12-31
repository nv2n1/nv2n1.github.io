---

title: "eject(1)"
name: "eject"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eject/"
description: "eject – eject removable media"
---

<p>eject – eject removable media</p> <h2>SYNOPSIS</h2>
<pre><code>eject [options] device|mountpoint</code></pre><h2>DESCRIPTION</h2>
<p><b>eject</b> allows removable media (typically a CD-ROM, floppy disk, tape, JAZ, ZIP or USB disk) to be ejected under software control. The command can also control some multi-disc CD-ROM changers, the auto-eject feature supported by some devices, and close the disc tray of some CD-ROM drives.</p>
<p>The device corresponding to <i>device</i> or <i>mountpoint</i> is ejected. If no name is specified, the default name <b>/dev/cdrom</b> is used. The device may be addressed by device name (e.g., 'sda'), device path (e.g., '/dev/sda'), UUID=<i>uuid</i> or LABEL=<i>label</i> tags.</p>
<p>There are four different methods of ejecting, depending on whether the device is a CD-ROM, SCSI device, removable floppy, or tape. By default <b>eject</b> tries all four methods in order until it succeeds.</p>
<p>If a device partition is specified, the whole-disk device is used.</p>
<p>If the device or a device partition is currently mounted, it is unmounted before ejecting. The eject is processed on exclusive open block device file descriptor if <b>--no-unmount</b> or <b>--force</b> are not specified.</p> <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--auto on</b>|<b>off</b></p>
<p>This option controls the auto-eject mode, supported by some devices. When enabled, the drive automatically ejects when the device is closed.</p>
<p><b>-c</b>, <b>--changerslot</b> <i>slot</i></p>
<p>With this option a CD slot can be selected from an ATAPI/IDE CD-ROM changer. The CD-ROM drive cannot be in use (mounted data CD or playing a music CD) for a change request to work. Please also note that the first slot of the changer is referred to as 0, not 1.</p>
<p><b>-d</b>, <b>--default</b></p>
<p>List the default device name.</p>
<p><b>-F</b>, <b>--force</b></p>
<p>Force eject, don’t check device type, don’t open device with exclusive lock. The successful result may be false positive on non hot-pluggable devices.</p>
<p><b>-f</b>, <b>--floppy</b></p>
<p>This option specifies that the drive should be ejected using a removable floppy disk eject command.</p>
<p><b>-i</b>, <b>--manualeject on</b>|<b>off</b></p>
<p>This option controls locking of the hardware eject button. When enabled, the drive will not be ejected when the button is pressed. This is useful when you are carrying a laptop in a bag or case and don’t want it to eject if the button is inadvertently pressed.</p>
<p><b>-M</b>, <b>--no-partitions-unmount</b></p>
<p>The option tells <b>eject</b> to not try to unmount other partitions on partitioned devices. If another partition is still mounted, the program will not attempt to eject the media. It will attempt to unmount only the device or mountpoint given on the command line.</p>
<p><b>-m</b>, <b>--no-unmount</b></p>
<p>The option tells <b>eject</b> to not try to unmount at all. If this option is not specified then <b>eject</b> opens the device with <b>O_EXCL</b> flag to be sure that the device is not used (since v2.35).</p>
<p><b>-n</b>, <b>--noop</b></p>
<p>With this option the selected device is displayed but no action is performed.</p>
<p><b>-p</b>, <b>--proc</b></p>
<p>This option allows you to use <i>/proc/mounts</i> instead <i>/etc/mtab</i>. It also passes the <b>-n</b> option to <b><a href="/docs/linux/man/8-umount/">umount</a></b>(8).</p>
<p><b>-q</b>, <b>--tape</b></p>
<p>This option specifies that the drive should be ejected using a tape drive offline command.</p>
<p><b>-r</b>, <b>--cdrom</b></p>
<p>This option specifies that the drive should be ejected using a CDROM eject command.</p>
<p><b>-s</b>, <b>--scsi</b></p>
<p>This option specifies that the drive should be ejected using SCSI commands.</p>
<p><b>-T</b>, <b>--traytoggle</b></p>
<p>With this option the drive is given a CD-ROM tray close command if it’s opened, and a CD-ROM tray eject command if it’s closed. Not all devices support this command, because it uses the above CD-ROM tray close command.</p>
<p><b>-t</b>, <b>--trayclose</b></p>
<p>With this option the drive is given a CD-ROM tray close command. Not all devices support this command.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Run in verbose mode; more information is displayed about what the command is doing.</p>
<p><b>-X</b>, <b>--listspeed</b></p>
<p>With this option the CD-ROM drive will be probed to detect the available speeds. The output is a list of speeds which can be used as an argument of the <b>-x</b> option. This only works with Linux 2.6.13 or higher, on previous versions solely the maximum speed will be reported. Also note that some drives may not correctly report the speed and therefore this option does not work with them.</p>
<p><b>-x</b>, <b>--cdspeed</b> <i>speed</i></p>
<p>With this option the drive is given a CD-ROM select speed command. The <i>speed</i> argument is a number indicating the desired speed (e.g., 8 for 8X speed), or 0 for maximum data rate. Not all devices support this command and you can only specify speeds that the drive is capable of. Every time the media is changed this option is cleared. This option can be used alone, or with the <b>-t</b> and <b>-c</b> options.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXIT STATUS</h2>
<p>Returns 0 if operation was successful, 1 if operation failed or command syntax was not valid.</p> <h2>NOTES</h2>
<p><b>eject</b> only works with devices that support one or more of the four methods of ejecting. This includes most CD-ROM drives (IDE, SCSI, and proprietary), some SCSI tape drives, JAZ drives, ZIP drives (parallel port, SCSI, and IDE versions), and LS120 removable floppies. Users have also reported success with floppy drives on Sun SPARC and Apple Macintosh systems. If <b>eject</b> does not work, it is most likely a limitation of the kernel driver for the device and not the <b>eject</b> program itself.</p>
<p>The <b>-r</b>, <b>-s</b>, <b>-f</b>, and <b>-q</b> options allow controlling which methods are used to eject. More than one method can be specified. If none of these options are specified, it tries all four (this works fine in most cases).</p>
<p><b>eject</b> may not always be able to determine if the device is mounted (e.g., if it has several names). If the device name is a symbolic link, <b>eject</b> will follow the link and use the device that it points to.</p>
<p>If <b>eject</b> determines that the device can have multiple partitions, it will attempt to unmount all mounted partitions of the device before ejecting (see also <b>--no-partitions-unmount</b>). If an unmount fails, the program will not attempt to eject the media.</p>
<p>You can eject an audio CD. Some CD-ROM drives will refuse to open the tray if the drive is empty. Some devices do not support the tray close command.</p>
<p>If the auto-eject feature is enabled, then the drive will always be ejected after running this command. Not all Linux kernel CD-ROM drivers support the auto-eject mode. There is no way to find out the state of the auto-eject mode.</p>
<p>You need appropriate privileges to access the device files. Running as root is required to eject some devices (e.g., SCSI devices).</p> <h2>AUTHORS</h2>
<p><i>Jeff Tranter</i> &lt;tranter@pobox.com&gt; - original author, <i>Karel Zak</i> &lt;kzak@redhat.com&gt; and <i>Michal Luscon</i> &lt;mluscon@redhat.com&gt; - util-linux version.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-findmnt/">findmnt</a></b>(8), <b><a href="/docs/linux/man/8-lsblk/">lsblk</a></b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), <b><a href="/docs/linux/man/8-umount/">umount</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>eject</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
