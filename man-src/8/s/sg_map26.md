---
title: "sg_map26(8)"
name: "sg_map26"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_map26/"
description: "sg_map26 – map SCSI generic (sg) device to corresponding device names"
---

<p>sg_map26 – map SCSI generic (sg) device to corresponding device names</p> <h2>SYNOPSIS</h2>
<pre><code>sg_map26 [--dev_dir=DIR] [--given_is=0|1]
    [--help] [--result=0|1|2|3] [--symlink]
    [--verbose] [--version] DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>Maps a special file (block or char) associated with a SCSI device to the corresponding SCSI generic (sg) device, or vice versa. Can also be given a sysfs file, for example '/sys/block/sda' or '/sys/block/sda/dev'.</p>
<p>Rather than map to or from a sg device, the sysfs file name matching a given device special file (or vice versa) can be requested. This is done with '--result=2' and '--result=3'. This feature works on ATA devices (e.g. 'dev/hdc') as well as SCSI devices.</p>
<p>In this utility, &quot;mapped&quot; refers to finding the relationship between a SCSI generic (sg) node and the higher level SCSI device name; or vice versa. For example '/dev/sg0' may &quot;map&quot; to '/dev/sda'. Mappings may not exist, if a relevant module is not loaded, for example. Also there are SCSI devices that can only be accessed via a sg node (e.g. SAF-TE and some SES devices).</p>
<p>In this utility, &quot;matching&quot; refers to different representations of the same device accessed via the same driver. For example, '/dev/hdc' and '/sys/block/hdc' usually refer to the same device and thus would be considered matching. A related example is that '/dev/cdrom' and '/dev/hdc' are also considered matching if '/dev/cdrom' is a symlink to '/dev/hdc'.</p>
<p>Note that this utility requires root permissions to access the storage device nodes in the /dev directory. The lsscsi utility may be used instead in many cases, and lsscsi does not require root permission as it &quot;data-mines&quot; the sysfs pseudo file system for the information it needs.</p>
<p>For notes on bsg and nvme device nodes see the section on BSG and NVME DEVICES below.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-d</b>, <b>--dev_dir</b>=<i>DIR</i></dt> 
<dd>where <i>DIR</i> is the directory to search for resultant device special files in (or symlinks to same). Only active when '--result=0' (the default) or '--result=2'. If this option is not given and <i>DEVICE</i> is a device special file then the directory part of <i>DEVICE</i> is assumed. If this option is not given and <i>DEVICE</i> is a sysfs name, then if necessary '/dev' is assumed as the directory.</dd> 
<dt><b>-g</b>, <b>--given_is</b>=0 | 1</dt> 
<dd>specifies the <i>DEVICE</i> is either a device special file (when the argument is 0), or a sysfs 'dev' file (when the argument is 1). The parent directory of a sysfs 'dev' file is also accepted (e.g. either '/sys/block/sda/dev' or '/sys/block/sda' are accepted). Usually there is no need to give this option since this utility first checks for special files (or symlinks to special files) and if not, assumes it has been given a sysfs 'dev' file (or its parent). Generates an error if given and disagrees with variety of <i>DEVICE</i>.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-r</b>, <b>--result</b>=0 | 1 | 2 | 3</dt> 
<dd>specifies what variety of file (or files) that this utility tries to find. The default is a &quot;mapped&quot; device special file, when the argument is 0. When the argument is 1, this utility tries to find the &quot;mapped&quot; sysfs node name. When the argument is 2, this utility tries to find the &quot;matching&quot; device special file. When the argument is 3, this utility tries to find the &quot;matching&quot; sysfs node name.</dd> 
<dt><b>-s</b>, <b>--symlink</b></dt> 
<dd>when a device special file is being sought (i.e. when '--result=0' (the default) or '--result=2') then also look for symlinks to that device special file in the same directory.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the level of verbosity, (i.e. debug output).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd>
</dl> <h2>BSG and NVME DEVICES</h2>
<p>The bsg driver (Block Scsi Generic) presents alternate Unix character devices of the form: /dev/bsg/&lt;h:c:t:l&gt;. &lt;h:c:t:l&gt; is a 4 element tuple where 'h' is the host number, 'c' is the controller number, 't' is the target identifier and 'l' is the LUN (Logical Unit Number). Other than the bsg device names, each device, once open()-ed, operates in a similar fashion to a sg device: a generic interface at the SCSI command level.</p>
<p>If a bsg device is given to this utility, it will first try to map it to a SCSI block device. This will either be of the form /dev/sd&lt;letter_s&gt; for a disk or /dev/sr&lt;number&gt; for a BD/DVD or CD drive. If no match is found, then a check is made for a SCSI tape drive with a name of the form /dev/st&lt;number&gt;. If that fails, the mapping to the corresponding sg device is made. If the <i>--result=2</i> option is given, the block device and tape davice checks are bypassed and the mapping to the corresponding sg device is made.</p>
<p>Note that this utility makes no mapping to a bsg device. That is pretty easy to establish using the lsscsi utility as the 4 element &lt;h:c:t:l&gt; tuple is shown at the beginning of each line (by default) and it uniquely identifies each SCSI device. Each line will also show the primary device name and, if the --generic option is given, the sg device node.</p>
<p>Currently NVMe device nodes come in several varieties, block devices of the form: /dev/nvme&lt;c&gt;n&lt;n&gt;[p&lt;pn&gt;] where &lt;c&gt; is the controller number (starting at 0), &lt;n&gt; is the namespace identifier (starting at 1), and &lt;pn&gt; is the partition number (starting at 1). There are two forms of NVMe character device nodes: one of the form /dev/nvme&lt;c&gt; and the other of the form /dev/ng&lt;c&gt;n&lt;n&gt; where &quot;ng&quot; is newer and termed as 'nvme-generic' in the /proc/devices output. This utility identifies but does not map NVMe devices. Their naming is more consistent so a utility like this is less needed. Udev might be used to remap the kernel's naming scheme for NVMe, removing its inherent naming consistency.</p> <h2>NOTES</h2>
<p>This utility is designed for the Linux 2.6 (and later) kernel series. It uses special file major and minor numbers (and whether the special is block or character) together with sysfs to do its mapping or matching. In the absence of any other information, device special files are assumed to be in the '/dev' directory while sysfs is assumed to be mounted at '/sys'. Device names in sysfs are predictable, given the corresponding major and minor number of the device. However, due to udev rules, the name of device special files can be anything the user desires (e.g. '/dev/sda' could be named '/dev/my_boot_disk'). When trying to find a resultant device special file, this utility uses the major and minor numbers (and whether a block or char device is sought) to search the device directory.</p>
<p>This utility only shows one relationship at a time. To get an overview of all SCSI devices, with special file names and optionally the &quot;mapped&quot; sg device name, see the lsscsi utility.</p>
<p>Even though lsscsi is a functional replacement for this utility, it has been reported that this utility runs faster in systems that have a lot of disks connected. Theoretically a Linux system may have up to 16383 SCSI disks connected to it.</p> <h2>EXAMPLES</h2>
<p>Assume sg2 maps to sdb while dvd, cdrom and hdc are all matching.</p>
<p> <br/> # sg_map26 /dev/sg2 <br/> /dev/sdb</p>
<p> <br/> # sg_map26 /dev/sdb <br/> /dev/sg2</p>
<p> <br/> # sg_map26 --result=0 /dev/sdb <br/> /dev/sg2</p>
<p> <br/> # sg_map26 --result=3 /dev/sdb <br/> /sys/block/sda</p>
<p> <br/> # sg_map26 --result=1 /dev/sdb <br/> /sys/class/scsi_generic/sg0</p>
<p>Now look at '/dev/hdc' and friends</p>
<p> <br/> # sg_map26 /dev/hdc <br/> &lt;error: a hd device does not map to a sg device&gt;</p>
<p> <br/> # sg_map26 --result=3 /dev/hdc <br/> /sys/block/hdc</p>
<p> <br/> # sg_map26 --result=2 /dev/hdc <br/> /dev/hdc</p>
<p> <br/> # sg_map26 --result=2 --symlink /dev/hdc <br/> /dev/cdrom <br/> /dev/dvd <br/> /dev/hdc</p>
<p> <br/> # sg_map26 --result=2 --symlink /sys/block/hdc <br/> /dev/cdrom <br/> /dev/dvd <br/> /dev/hdc</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_map26 is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005-2023 Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-udev/">udev</a>(7), lsscsi(lsscsi)</b></p>
