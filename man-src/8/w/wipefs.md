---

title: "wipefs(8)"
name: "wipefs"
section: "8"
letter: "w"
url: "/docs/linux/man/8-wipefs/"
description: "wipefs – wipe a signature from a device"
---

<p>wipefs – wipe a signature from a device</p> <h2>SYNOPSIS</h2>
<p>wipefs [options] device...</p><p>wipefs [--backup] -o offset device...</p><p>wipefs [--backup] -a device...</p><h2>DESCRIPTION</h2>
<p><b>wipefs</b> can erase filesystem, raid or partition-table signatures (magic strings) from the specified <i>device</i> to make the signatures invisible for libblkid. <b>wipefs</b> does not erase the filesystem itself nor any other data from the device.</p>
<p>When used without any options, <b>wipefs</b> lists all visible filesystems and the offsets of their basic signatures. The default output is subject to change. So whenever possible, you should avoid using default outputs in your scripts. Always explicitly define expected columns by using <b>--output</b> <i>columns-list</i> in environments where a stable output is required.</p>
<p><b>wipefs</b> calls the <b>BLKRRPART</b> ioctl when it has erased a partition-table signature to inform the kernel about the change. The ioctl is called as the last step and when all specified signatures from all specified devices are already erased. This feature can be used to wipe content on partition devices as well as a partition table on a disk device, for example by <b>wipefs -a /dev/sdc1 /dev/sdc2 /dev/sdc</b>.</p>
<p>Note that some filesystems and some partition tables store more magic strings on the device (e.g., FAT, ZFS, GPT). The <b>wipefs</b> command (since v2.31) lists all the offsets where magic strings have been detected.</p>
<p>When option <b>-a</b> is used, all magic strings that are visible for <b><a href="/docs/linux/man/3-libblkid/">libblkid</a></b>(3) are erased. In this case the <b>wipefs</b> scans the device again after each modification (erase) until no magic string is found.</p>
<p>Note that by default <b>wipefs</b> does not erase nested partition tables on non-whole disk devices. For this the option <b>--force</b> is required.</p> <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--all</b></p>
<p>Erase all available signatures. The set of erased signatures can be restricted with the <b>-t</b> option. When performed on a partitioned whole-disk device like /dev/sdX, it will erase only the partition tables, not the content of the partitions.</p>
<p><b>-b</b>, <b>--backup</b>[<b>=</b><i>dir</i>]</p>
<p>Create a signature backup to the file <i>wipefs-&lt;devname&gt;-&lt;offset&gt;.bak</i> in <i>$HOME</i> or the directory specified as the optional argument. For more details see the <b>EXAMPLE</b> section.</p>
<p><b>-f</b>, <b>--force</b></p>
<p>Force erasure, even if the filesystem is mounted. This is also required in order to erase a nested partition-table signature on a non-whole disk device.</p>
<p><b>-J</b>, <b>--json</b></p>
<p>Use JSON output format.</p>
<p><b>--lock</b>[<b>=</b><i>mode</i>]</p>
<p>Use an exclusive BSD lock for the device or file that is operated upon. The optional argument <i>mode</i> can be <b>yes</b> (<b>1</b>), <b>no</b> (<b>0</b>), or <b>nonblock</b>. If the <i>mode</i> argument is omitted, it defaults to <b>yes</b>. This option overrides the environment variable <b>$LOCK_BLOCK_DEVICE</b>. The default is to not use any lock at all, but using a lock is recommended to avoid collisions with <b><a href="/docs/linux/man/8-systemd-udevd/">systemd-udevd</a></b>(8) or other tools.</p>
<p><b>-i</b>, <b>--noheadings</b></p>
<p>Do not print a header line.</p>
<p><b>-O</b>, <b>--output</b> <i>list</i></p>
<p>Specify which output columns to print. Use <b>--help</b> to get a list of all supported columns.</p>
<p><b>-n</b>, <b>--no-act</b></p>
<p>Causes everything to be done except for the <b><a href="/docs/linux/man/2-write/">write</a></b>(2) call.</p>
<p><b>-o</b>, <b>--offset</b> <i>offset</i></p>
<p>Specify the location (in bytes) of the signature which should be erased from the device. The <i>offset</i> number may include a &quot;0x&quot; prefix; then the number will be interpreted as a hex value. It is possible to specify multiple <b>-o</b> options.</p><p>The <i>offset</i> argument may be followed by the multiplicative suffixes KiB (=1024), MiB (=1024*1024), and so on for GiB, TiB, PiB, EiB, ZiB and YiB (the &quot;iB&quot; is optional, e.g., &quot;K&quot; has the same meaning as &quot;KiB&quot;), or the suffixes KB (=1000), MB (=1000*1000), and so on for GB, TB, PB, EB, ZB and YB.</p> <p><b>-p</b>, <b>--parsable</b></p>
<p>Print out in parsable instead of printable format. Encode all potentially unsafe characters of a string to the corresponding hex value prefixed by '\x'.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Suppress any messages after a successful signature wipe.</p>
<p><b>-t</b>, <b>--types</b> <i>list</i></p>
<p>Limit the set of printed or erased signatures. More than one type may be specified in a comma-separated list. The list or individual types can be prefixed with 'no' to specify the types on which no action should be taken. For more details see <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8).</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>ENVIRONMENT</h2>
<p>LIBBLKID_DEBUG=all</p>
<p>enables <b><a href="/docs/linux/man/3-libblkid/">libblkid</a></b>(3) debug output.</p>
<p>LOCK_BLOCK_DEVICE=&lt;mode&gt;</p>
<p>use exclusive BSD lock. The mode is &quot;1&quot; or &quot;0&quot;. See <b>--lock</b> for more details.</p>
<p><b>LIBSMARTCOLS_DEBUG</b>=all</p>
<p>enables libsmartcols debug output.</p>
<p><b>LIBSMARTCOLS_DEBUG_PADDING</b>=on</p>
<p>use visible padding characters.</p>
<p><b>LIBSMARTCOLS_JSON</b>=compact|lines</p>
<p>Controls JSON output format when using <b>--json</b>. Supported values are <b>compact</b> for JSON output with minimal whitespace, and <b>lines</b> for JSON Lines format (one JSON object per line). If unset or set to any other value, pretty-printed JSON is used.</p> <h2>EXAMPLES</h2>
<p><b>wipefs /dev/sda</b>*</p>
<p>Prints information about sda and all partitions on sda.</p>
<p><b>wipefs --all --backup /dev/sdb</b></p>
<p>Erases all signatures from the device <i>/dev/sdb</i> and creates a signature backup file <i>~/wipefs-sdb-&lt;offset&gt;.bak</i> for each signature.</p>
<p><b>dd if=~/wipefs-sdb-0x00000438.bak of=/dev/sdb seek=$((0x00000438)) bs=1 conv=notrunc</b></p>
<p>Restores an ext2 signature from the backup file <i>~/wipefs-sdb-0x00000438.bak</i>.</p> <h2>AUTHORS</h2>
<p><i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-blkid/">blkid</a></b>(8), <b><a href="/docs/linux/man/8-findfs/">findfs</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>wipefs</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
