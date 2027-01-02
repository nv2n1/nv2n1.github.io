---
title: "drivemap(1)"
name: "drivemap"
section: "1"
letter: "d"
url: "/docs/linux/man/1-drivemap/"
description: "drivemap – show block devices in a tree of dependencies"
---

<p>drivemap – show block devices in a tree of dependencies</p>
 <h2>SYNOPSIS</h2>
<p>drivemap [-i|--info [-w|--width N]] [-d|--drive] [FILE] drivemap [-i|--info [-w|--width N]] [-p|--mountpoint] [-f|--backing-file] [-n|--dm-name] [-m|--mark] [FILE]</p><p>drivemap -h|--help drivemap [--debug] [-x|--set-x] [OPTIONS] [FILE]</p><h2>DESCRIPTION</h2>
<p><b>drivemap</b> is a shell script using the <i>proc</i>, <i>sysfs</i> and <i>udev</i> databases to display block devices in a tree of dependencies. It is based on <b>bilibop-common</b> shell functions and supports <b>device-mapper</b> (including dm-crypt and LVM) and <b>loop</b> devices, with some limitations. <b>RAID</b> devices and <b>mhddfs</b> filesystems are not supported. See the <b>ENHANCEMENTS AND LIMITATIONS</b> section below.</p>
 <h2>OPTIONS</h2>
<p>When no <i>FILE</i> argument is invoked, the command is applied to all drives. If a <i>FILE</i> is given as argument and exists, then the command applies to the drive hosting it. FILE can be a regular file, a directory or a block device.</p>
<p><b>--debug</b></p>
<p>Display debug information on stderr. When this option is invoked, each called function prints its name. See also '<b>--set-x</b>'.</p>
<p><b>-d</b>, <b>--drive</b></p>
<p>Only show the drive node instead of its tree.</p>
<p><b>-f</b>, <b>--backing-file</b></p>
<p>Try to replace each loop device in the tree by its backing file. This can fail in some cases: for example on DebianLive systems, a loop device is associated to <i>filesystem.squashfs</i> from into the initramfs environment; the path of the backing file in <i>/sys</i> is not updated when the squashfs itself becomes the new root filesystem. And so the filename stored in <i>backing_file</i> is obsolete, and will not be displayed here.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a summary of options on stdout and exit.</p>
<p><b>-i</b>, <b>--info</b></p>
<p>Display additional information about block devices. For drives, this includes the ID (as found in <i>/dev/disk/by-id</i>), and the size (human readable). For other devices (partitions and virtual block devices), this includes the filesystem type ant its size.</p>
<p><b>-m</b>, <b>--mark</b></p>
<p>If a <i>FILE</i> is given as argument, append a mark (a star between parenthesis: <i>(*)</i>) to the name of the device hosting this FILE. Otherwise, append a mark to the name of the device hosting the current working directory.</p>
<p><b>-n</b>, <b>--dm-name</b></p>
<p>Replace device-mapper nodes (<i>/dev/dm-*</i>) by device-mapper names (<i>/dev/mapper/*</i>), which are statically attributed and generally easier to understand.</p>
<p><b>-p</b>, <b>--mountpoint</b></p>
<p>Show the mountpoints of mounted devices, and show swap devices in use.</p>
<p><b>-w</b> <b>N</b>, <b>--width</b>=<b>N</b></p>
<p>Format the output on <b>N</b> columns. Can be used with '<b>--info</b>' and/or '<b>--mountpoint</b>'. If N is not an integer or is greater than the number of columns of the screen, then the output will use the full width of the screen. If this option is not used, then the default is to display the result on 70 columns.</p> <p><b>-x</b>, <b>--set-x</b></p>
<p>Display debug information on stderr. When this option is invoked, the shell script is set as <b>-x</b>, for more debug details. See also '<b>--debug</b>'.</p>
 <h2>ENHANCEMENTS AND LIMITATIONS</h2>
<p><b>drivemap</b> is a part of the <b>bilibop</b>(7) project. It has initially been written to be applied to the external drive hosting the running system. By design, it don't support <b>RAID</b> devices, and will never support them. Another design issue is that <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) Volume Groups should contain only one Physical Volume. We assume that there is no sense to use several Physical Volumes on the same drive for the same Volume Group. Adopting a parent/child mindview, we say that each device can have at most one parent but zero to several children. Since the script has been extended to be applied to all drives connected to the computer, this sounds like a bug.</p>
<p>Unlike the <b>lsblk</b>(1) command, <b>drivemap</b> integrates loopback devices in the tree of dependencies. In fact, the question that can be asked is the following: <br/> &quot; What will happen to the content of other physical or virtual block devices if I <b><a href="/docs/linux/man/1-dd/">dd</a></b>(1), <b><a href="/docs/linux/man/1-shred/">shred</a></b>(1) or <b>wipe</b>(1) this one or this one ? &quot; <br/> And then it appears that <i>slaves</i> and <i>holders</i> information in sysfs are not sufficient to organize block devices in a tree, or should be extended. For the same reason, logical partitions are shown as subdevices of primary extended partitions.</p>
<p>Only block devices whose contents is hosted by a physical disk are shown: this means if a loop device is associated to a file residing on a temporary filesystem (tmpfs, i.e. the RAM), this device will not be shown. This is <b>NOT</b> a bug: as said by its name, <b>drivemap</b> builts and displays a '<b>map</b> <b>of</b> <b>drive</b>(s)'.</p>
 <h2>EXAMPLES</h2>
<p>List the physical drives actually known by the kernel:</p>
<dl> 
 
<dd><b>drivemap -d</b></dd>
</dl>
<p>Find the drive hosting the running system, and display its ID and size:</p>
<dl> 
 
<dd><b>drivemap -id /</b></dd>
</dl>
<p>Show where is my current working directory on a disk with a complex partition scheme (LVM + LUKS + LVM):</p>
<dl> 
 
<dd><b>drivemap -min .</b>  </dd>
</dl> <h2>BUGS</h2>
<p>See the <b>ENHANCEMENTS AND LIMITATIONS</b> section above.</p>
 <h2>FILES</h2>
<p>/sys/class/block/*/holders <br/> /sys/class/block/*/slaves <br/> /sys/class/block/loop?*/loop/backing_file</p>
 <h2>SEE ALSO</h2>
<p><b>bilibop</b>(7), <b>lsbilibop</b>(8), <b>lsblk</b>(1), <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8), <b><a href="/docs/linux/man/7-udev/">udev</a></b>(7), <b><a href="/docs/linux/man/8-udevadm/">udevadm</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>This manual page has been written by Bilibop Project &lt;quidame@poivron.org&gt;.</p>
