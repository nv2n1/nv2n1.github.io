---
title: "mkswap(8)"
name: "mkswap"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mkswap/"
description: "mkswap – set up a Linux swap area"
---

<p>mkswap – set up a Linux swap area</p> <h2>SYNOPSIS</h2>
<p>mkswap [options] device [blocks]</p><p>mkswap [options] --size size --file file</p><h2>DESCRIPTION</h2>
<p><b>mkswap</b> sets up a Linux swap area on a device or in a file.</p>
<p>The <i>device</i> argument will usually be a disk partition (something like <i>/dev/sdb7</i>) but can also be a file. The Linux kernel does not look at partition IDs, but many installation scripts will assume that partitions of hex type 82 (LINUX_SWAP) are meant to be swap partitions. (<b>Warning: Solaris also uses this type. Be careful not to kill your Solaris partitions.</b>)</p>
<p>The <i>blocks</i> parameter is superfluous but retained for backwards compatibility. (It specifies the desired size of the swap area in 1024-byte blocks. <b>mkswap</b> will use the entire partition or file if it is omitted. Specifying it is unwise - a typo may destroy your disk.)</p>
<p>After creating the swap area, you need the <b><a href="/docs/linux/man/8-swapon/">swapon</a></b>(8) command to start using it. Usually swap areas are listed in <i>/etc/fstab</i> so that they can be taken into use at boot time by a <b>swapon -a</b> command in some boot script.</p> <h2>WARNING</h2>
<p>The swap header does not touch the first block. A boot loader or disk label can be there, but it is not a recommended setup. The recommended setup is to use a separate partition for a Linux swap area.</p>
<p><b>mkswap</b>, like many others mkfs-like utils, <b>erases the first partition block to make any previous filesystem invisible.</b></p>
<p>However, <b>mkswap</b> refuses to erase the first block on a device with a disk label (SUN, BSD, ...).</p> <h2>OPTIONS</h2>
<p><b>-c</b>, <b>--check</b></p>
<p>Check the device (if it is a block device) for bad blocks before creating the swap area. If any bad blocks are found, the count is printed.</p>
<p><b>-F</b>, <b>--file</b></p>
<p>Create a swap file with the appropriate file permissions and populated blocks on disk.</p>
<p><b>-f</b>, <b>--force</b></p>
<p>Go ahead even if the command is stupid. This allows the creation of a swap area larger than the file or partition it resides on.</p><p>Also, without this option, <b>mkswap</b> will refuse to erase the first block on a device with a partition table.</p> <p><b>-q</b>, <b>--quiet</b></p>
<p>Suppress output and warning messages.</p>
<p><b>-L</b>, <b>--label</b> <i>label</i></p>
<p>Specify a <i>label</i> for the device, to allow <b><a href="/docs/linux/man/8-swapon/">swapon</a></b>(8) by label.</p>
<p><b>--lock</b>[<b>=</b><i>mode</i>]</p>
<p>Use an exclusive BSD lock for the device or file that is operated upon. The optional argument <i>mode</i> can be <b>yes</b> (<b>1</b>), <b>no</b> (<b>0</b>), or <b>nonblock</b>. If the <i>mode</i> argument is omitted, it defaults to <b>yes</b>. This option overrides the environment variable <b>$LOCK_BLOCK_DEVICE</b>. The default is to not use any lock at all, but using a lock is recommended to avoid collisions with <b><a href="/docs/linux/man/8-systemd-udevd/">systemd-udevd</a></b>(8) or other tools.</p>
<p><b>-p</b>, <b>--pagesize</b> <i>size</i></p>
<p>Specify the page <i>size</i> (in bytes) to use. This option is usually unnecessary; <b>mkswap</b> reads the size from the kernel.</p>
<p><b>-U</b>, <b>--uuid</b> <i>UUID</i></p>
<p>Specify the <i>UUID</i> to use. The default is to generate a UUID. The format of the UUID is a series of hex digits separated by hyphens, like this: &quot;c1b9d5a2-f162-11cf-9ece-0020afc76f16&quot;. The UUID parameter may also be one of the following:</p><p><b>clear</b></p>
<p>clear the filesystem UUID</p>
<p><b>random</b></p>
<p>generate a new randomly-generated UUID</p>
<p><b>time</b></p>
<p>generate a new time-based UUID</p> <p><b>-e</b>, <b>--endianness</b> <i>ENDIANNESS</i></p>
<p>Specify the <i>ENDIANNESS</i> to use, valid arguments are <b>native</b>, <b>little</b> or <b>big</b>. The default is <b>native</b>.</p>
<p><b>-o</b>, <b>--offset</b> <i>offset</i></p>
<p>Specify the <i>offset</i> to write the swap area to.</p>
<p><b>-s</b>, <b>--size</b> <i>size</i></p>
<p>Specify the size of the created swap file in bytes and may be followed by a multiplicative suffix: KiB (=1024), MiB (=1024*1024), and so on for GiB, TiB, PiB, EiB, ZiB and YiB (the &quot;iB&quot; is optional, e.g., &quot;K&quot; has the same meaning as &quot;KiB&quot;). If the file exists and is larger than <i>size</i>, it will be truncated to this size. This option only makes sense when used with <b>--file</b>.</p>
<p><b>-v</b>, <b>--swapversion 1</b></p>
<p>Specify the swap-space version. (This option is currently pointless, as the old <b>-v 0</b> option has become obsolete and now only <b>-v 1</b> is supported. The kernel has not supported v0 swap-space format since 2.5.22 (June 2002). The new version v1 is supported since 2.1.117 (August 1998).)</p>
<p><b>--verbose</b></p>
<p>Verbose execution. With this option <b>mkswap</b> will output more details about detected problems during swap area set up.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>ENVIRONMENT</h2>
<p>LIBBLKID_DEBUG=all</p>
<p>enables libblkid debug output.</p>
<p>LOCK_BLOCK_DEVICE=&lt;mode&gt;</p>
<p>use exclusive BSD lock. The mode is &quot;1&quot; or &quot;0&quot;. See <b>--lock</b> for more details.</p> <h2>NOTES</h2>
<p>The maximum useful size of a swap area depends on the architecture and the kernel version.</p>
<p>The maximum number of the pages that is possible to address by swap area header is 4294967295 (32-bit unsigned int). The remaining space on the swap device is ignored.</p>
<p>Presently, Linux allows 32 swap areas. The areas in use can be seen in the file <i>/proc/swaps</i>.</p>
<p><b>mkswap</b> refuses areas smaller than 10 pages.</p>
<p>If you don’t know the page size that your machine uses, you can look it up with <b>getconf PAGESIZE</b>.</p>
<p>Aside from <b>mkswap --file</b>, it is also possible to create the swapfile manually before initializing it with <b>mkswap</b>, e.g. using a command like</p>
<p>Since version 2.41, <b>mkswap --file</b> sets the nocow attribute for newly created files to support swapfiles on Btrfs.</p>
 <pre># dd if=/dev/zero of=swapfile bs=1MiB count=$((8*1024))</pre> <p>to create 8GiB swapfile.</p>
<p>In such a case, please read notes from <b><a href="/docs/linux/man/8-swapon/">swapon</a></b>(8) about <b>the swap file use restrictions</b> (holes, preallocation and copy-on-write issues).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8), <b><a href="/docs/linux/man/8-swapon/">swapon</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>mkswap</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
