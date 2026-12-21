---
title: "fstrim(8)"
name: "fstrim"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fstrim/"
description: "fstrim – discard unused blocks on a mounted filesystem"
---

<p>fstrim – discard unused blocks on a mounted filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>fstrim [-v] [-o offset] [-l
    length] [-m minimum-size]
    -A|-a|mountpoint</code></pre><h2>DESCRIPTION</h2>
<p><b>fstrim</b> is used on a mounted filesystem to discard (or &quot;trim&quot;) blocks which are not in use by the filesystem. This is useful for solid-state drives (SSDs) and thinly-provisioned storage.</p>
<p>By default, <b>fstrim</b> will discard all unused blocks in the filesystem. Options may be used to modify this behavior based on range or size, as explained below.</p>
<p>The <i>mountpoint</i> argument is the pathname of the directory where the filesystem is mounted and is required when <b></b><i>-A</i><b></b><i>, </i><b></b><i>-a</i><b></b><i>, </i><b></b><i>--fstab</i><b></b><i>, or </i><b></b><i>--all</i><b></b><i> are unspecified.</i></p>
<p>Running <b>fstrim</b> frequently, or even using <b>mount -o discard</b>, might negatively affect the lifetime of poor-quality SSD devices. For most desktop and server systems a sufficient trimming frequency is once a week. Note that not all devices support a queued trim, so each trim command incurs a performance penalty on whatever else might be trying to use the disk at the time.</p> <h2>OPTIONS</h2>
<p>The <i>offset</i>, <i>length</i>, and <i>minimum-size</i> arguments may be followed by the multiplicative suffixes KiB (=1024), MiB (=1024*1024), and so on for GiB, TiB, PiB, EiB, ZiB and YiB (the &quot;iB&quot; is optional, e.g., &quot;K&quot; has the same meaning as &quot;KiB&quot;) or the suffixes KB (=1000), MB (=1000*1000), and so on for GB, TB, PB, EB, ZB and YB.</p>
<p><b>-A, --fstab</b></p>
<p>Trim all mounted filesystems mentioned in <i>/etc/fstab</i> on devices that support the discard operation. The root filesystem is determined from kernel command line if missing in the file. The other supplied options, like <b>--offset</b>, <b>--length</b> and <b>--minimum</b>, are applied to all these devices. Errors from filesystems that do not support the discard operation, read-only devices, autofs and read-only filesystems are silently ignored. Filesystems with &quot;X-fstrim.notrim&quot; mount option are skipped.</p>
<p><b>-a, --all</b></p>
<p>Trim all mounted filesystems on devices that support the discard operation. The other supplied options, like <b>--offset</b>, <b>--length</b> and <b>--minimum</b>, are applied to all these devices. Errors from filesystems that do not support the discard operation, read-only devices and read-only filesystems are silently ignored.</p>
<p><b>-n, --dry-run</b></p>
<p>This option does everything apart from actually call <b>FITRIM</b> ioctl.</p>
<p><b>-o, --offset</b> <i>offset</i></p>
<p>Byte offset in the filesystem from which to begin searching for free blocks to discard. The default value is zero, starting at the beginning of the filesystem.</p>
<p><b>-l, --length</b> <i>length</i></p>
<p>The number of bytes (after the starting point) to search for free blocks to discard. If the specified value extends past the end of the filesystem, <b>fstrim</b> will stop at the filesystem size boundary. The default value extends to the end of the filesystem.</p>
<p><b>-I, --listed-in</b> <i>list</i></p>
<p>Specifies a colon-separated list of files in fstab or kernel mountinfo format. All missing or empty files are silently ignored. The evaluation of the <i>list</i> stops after first non-empty file. For example:</p><p><b>--listed-in /etc/fstab:/proc/self/mountinfo</b>.</p>
<p>Filesystems with &quot;X-fstrim.notrim&quot; mount option in fstab are skipped.</p> <p><b>-m, --minimum</b> <i>minimum-size</i></p>
<p>Minimum contiguous free range to discard, in bytes. (This value is internally rounded up to a multiple of the filesystem block size.) Free ranges smaller than this will be ignored and <b>fstrim</b> will adjust the minimum if it’s smaller than the device’s minimum, and report that (fstrim_range.minlen) back to userspace. By increasing this value, the <b>fstrim</b> operation will complete more quickly for filesystems with badly fragmented freespace, although not all blocks will be discarded. The default value is zero, discarding every free block.</p>
<p><b>-t</b>, <b>--types</b> <i>list</i></p>
<p>Specifies allowed or forbidden filesystem types when used with <b>--all</b> or <b>--fstab</b>. The <i>list</i> is a comma-separated list of the filesystem names. The <i>list</i> follows how <b>mount -t</b> evaluates type patterns. Only specified filesystem types are allowed. All specified types are forbidden if the list is prefixed by &quot;no&quot; or each filesystem prefixed by &quot;no&quot; is forbidden. If the option is not used, then all filesystems (except &quot;autofs&quot;) are allowed.</p>
<p><b>-v, --verbose</b></p>
<p>Verbose execution. With this option <b>fstrim</b> will output the number of bytes passed from the filesystem down the block stack to the device for potential discard. This number is a maximum discard amount from the storage device’s perspective, because <i>FITRIM</i> ioctl called repeated will keep sending the same sectors for discard repeatedly.</p><p><b>fstrim</b> will report the same potential discard bytes each time, but only sectors which had been written to between the discards would actually be discarded by the storage device. Further, the kernel block layer reserves the right to adjust the discard ranges to fit raid stripe geometry, non-trim capable devices in a LVM setup, etc. These reductions would not be reflected in fstrim_range.len (the <b>--length</b> option).</p> <p><b>--quiet-unsupported</b></p>
<p>Suppress error messages if trim operation (ioctl) is unsupported. This option is meant to be used in <b>systemd</b> service file or in <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8) scripts to hide warnings that are result of known problems, such as NTFS driver reporting <i>Bad file descriptor</i> when device is mounted read-only, or lack of file system support for ioctl <i>FITRIM</i> call. This option also cleans exit status when unsupported filesystem specified on <b>fstrim</b> command line.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXIT STATUS</h2>
<p>0</p>
<p>success</p>
<p>1</p>
<p>failure</p>
<p>32</p>
<p>all failed</p>
<p>64</p>
<p>some filesystem discards have succeeded, some failed</p>
<p>The command <b>fstrim --all</b> returns 0 (all succeeded), 32 (all failed) or 64 (some failed, some succeeded).</p> <h2>AUTHORS</h2>
<p><i>Lukas Czerner</i> &lt;lczerner@redhat.com&gt;, <i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-blkdiscard/">blkdiscard</a></b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>fstrim</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
