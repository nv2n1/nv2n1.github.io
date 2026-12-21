---
title: "swapoff(8)"
name: "swapoff"
section: "8"
letter: "s"
url: "/docs/linux/man/8-swapoff/"
description: "swapon, swapoff – enable/disable devices and files for paging and swapping"
---

<p>swapon, swapoff – enable/disable devices and files for paging and swapping</p> <h2>SYNOPSIS</h2>
<p>swapon [options] [specialfile...]</p><p>swapoff [-va] [specialfile...]</p><h2>DESCRIPTION</h2>
<p><b>swapon</b> is used to specify devices on which paging and swapping are to take place.</p>
<p>The device or file used is given by the <i>specialfile</i> parameter. It may be of the form <b>-L</b> <i>label</i> or <b>-U</b> <i>uuid</i> to indicate a device by label or uuid.</p>
<p>Calls to <b>swapon</b> normally occur in the system boot scripts making all swap devices available, so that the paging and swapping activity is interleaved across several devices and files.</p>
<p><b>swapoff</b> disables swapping on the specified devices and files. When the <b>-a</b> flag is given, swapping is disabled on all known swap devices and files (as found in <i>/proc/swaps</i> or <i>/etc/fstab</i>).</p> <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--all</b></p>
<p>All devices marked as &quot;swap&quot; in <i>/etc/fstab</i> are made available, except for those with the &quot;noauto&quot; option. Devices that are already being used as swap are silently skipped. See the <b>FSTAB CONFIGURATION</b> section for more details.</p>
<p><b>-T</b>, <b>--fstab</b> <i>path</i></p>
<p>Specifies an alternative fstab file for compatibility with <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8). If <i>path</i> is a directory, then the files in the directory are sorted by <b><a href="/docs/linux/man/3-strverscmp/">strverscmp</a></b>(3); files that start with &quot;.&quot; or without an .fstab extension are ignored. The option can be specified more than once. This option is mostly designed for initramfs or chroot scripts where additional configuration is specified beyond standard system configuration.</p>
<p><b>-d</b>, <b>--discard</b>[<b>=</b><i>policy</i>]</p>
<p>Enable swap discards, if the swap backing device supports the discard or trim operation. This may improve performance on some Solid State Devices, but often it does not. The option allows one to select between two available swap discard policies:</p><p><b>--discard=once</b></p>
<p>to perform a single-time discard operation for the whole swap area at swapon; or</p>
<p><b>--discard=pages</b></p>
<p>to asynchronously discard freed swap pages before they are available for reuse.</p>
<p>If no policy is selected, the default behavior is to enable both discard types. The <i>/etc/fstab</i> mount options <b>discard</b>, <b>discard=once</b>, or <b>discard=pages</b> may also be used to enable discard flags.</p> <p><b>-e</b>, <b>--ifexists</b></p>
<p>Silently skip devices that do not exist. The <i>/etc/fstab</i> mount option <b>nofail</b> may also be used to skip non-existing device.</p>
<p><b>-f</b>, <b>--fixpgsz</b></p>
<p>Reinitialize (exec mkswap) the swap space if its page size does not match that of the current running kernel. <b><a href="/docs/linux/man/8-mkswap/">mkswap</a></b>(8) initializes the whole device and does not check for bad blocks.</p>
<p><b>-L</b> <i>label</i></p>
<p>Use the partition that has the specified <i>label</i>. (For this, access to <i>/proc/partitions</i> is needed.)</p>
<p><b>-o</b>, <b>--options</b> <i>opts</i></p>
<p>Specify swap options by an <i>fstab</i>-compatible comma-separated string. For example:</p><p><b>swapon -o pri=1,discard=pages,nofail /dev/sda2</b></p>
<p>The <i>opts</i> string is evaluated last and overrides all other command line options.</p> <p><b>-p</b>, <b>--priority</b> <i>priority</i></p>
<p>Specify the priority of the swap device. <i>priority</i> is a value between 0 and 32767. Higher numbers indicate higher priority. See <b><a href="/docs/linux/man/2-swapon/">swapon</a></b>(2) for a full description of swap priorities. Add <b>pri=</b><i>value</i> to the option field of <i>/etc/fstab</i> for use with <b>swapon -a</b>. When no priority is defined, Linux kernel defaults to negative numbers.</p>
<p><b>-s</b>, <b>--summary</b></p>
<p>Display swap usage summary by device. Equivalent to <b>cat /proc/swaps</b>. This output format is DEPRECATED in favour of <b>--show</b> that provides better control on output data.</p>
<p><b>--show</b>[<b>=</b><i>column</i>...]</p>
<p>Display a definable table of swap areas. See the <b>--help</b> output for a list of available columns.</p>
<p><b>--output-all</b></p>
<p>Output all available columns.</p>
<p><b>--annotate</b>[<b>=</b><i>when</i>]</p>
<p>Adds an annotation to each column header name. Such an annotation can be shown as a tooltip by terminals that support this feature. The optional <i>when</i> argument can be <b>always</b>, <b>never</b>, or <b>auto</b>. If the argument is omitted, it defaults to <b>auto</b>, which means that annotations will only be used when the output goes to a terminal.</p>
<p><b>--noheadings</b></p>
<p>Do not print headings when displaying <b>--show</b> output.</p>
<p><b>--raw</b></p>
<p>Display <b>--show</b> output without aligning table columns.</p>
<p><b>--bytes</b></p>
<p>Display swap size in bytes in <b>--show</b> output instead of in user-friendly units.</p>
<p><b>-U</b> <i>uuid</i></p>
<p>Use the partition that has the specified <i>uuid</i>.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Be verbose.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>FSTAB CONFIGURATION</h2>
<p>The command <b>swapon --all</b> reads configuration from <i>/etc/fstab</i> (or from a file specified by the <b>--fstab</b> command line option). Only fstab entries with the filesystem type (3rd field) set to &quot;swap&quot; are relevant.</p>
<p>The option <b>--options</b> accepts values in the same form as can be specified in the fourth field in fstab.</p> <h3>The first field (source)</h3>
<p>Specify the swap source. If the source is a regular file, it is addressed by an absolute path.</p>
<p>If the swap is a block device, it can be addressed by device path, swap area tags <b>LABEL=</b> or <b>UUID=</b> (see <b><a href="/docs/linux/man/8-mkswap/">mkswap</a></b>(8) for more details), or by partition tags like <b>PARTLABEL=</b> or <b>PARTUUID=</b>.</p> <h3>The second field (target)</h3>
<p>Unused by <b>swapon</b>, the recommended convention is to use &quot;none&quot;.</p> <h3>The third field (type)</h3>
<p>Requires &quot;swap&quot; as the filesystem type.</p> <h3>The fourth field (options)</h3>
<p>It is formatted as a comma-separated list of options. All unknown options are silently ignored. If options are unnecessary, the recommended convention is to use &quot;defaults&quot;. The options specified in <i>fstab</i> extend or overwrite settings specified on the <b>swapon</b> command line.</p>
<p>Supported swap options:</p>
<p><b>noauto</b></p>
<p>Ignore entry when <b>swapon --all</b> is given.</p>
<p><b>nofail</b></p>
<p>Do not report errors for this device if it does not exist.</p>
<p><b>discard</b>[<b>=</b><i>policy</i>]</p>
<p>Enable swap discard. The supported settings are <b>discard</b>, <b>discard=once</b>, or <b>discard=pages</b>. For more details, see the <b>--discard</b> command line option.</p>
<p><b>pri=</b><i>priority</i></p>
<p>Specify the priority of the swap device. For more details, see the <b>--priority</b> command line option.</p> <h3>The fifth field</h3>
<p>Unused by <b>swapon</b>, the recommended convention is to keep it empty.</p> <h3>The sixth field</h3>
<p>Unused by <b>swapon</b>, the recommended convention is to keep it empty.</p> <h2>EXIT STATUS</h2>
<p><b>swapoff</b> has the following exit status values since v2.36:</p>
<p><b>0</b></p>
<p>success</p>
<p><b>2</b></p>
<p>system has insufficient memory to stop swapping (OOM)</p>
<p><b>4</b></p>
<p><b><a href="/docs/linux/man/2-swapoff/">swapoff</a></b>(2) syscall failed for another reason</p>
<p><b>8</b></p>
<p>non-<b><a href="/docs/linux/man/2-swapoff/">swapoff</a></b>(2) syscall system error (out of memory, ...)</p>
<p><b>16</b></p>
<p>usage or syntax error</p>
<p><b>32</b></p>
<p>all swapoff failed on <b>--all</b></p>
<p><b>64</b></p>
<p>some swapoff succeeded on <b>--all</b></p>
<p>The command <b>swapoff --all</b> returns 0 (all succeeded), 32 (all failed), or 64 (some failed, some succeeded).</p>
<p>+ The old versions before v2.36 has no documented exit status, 0 means success in all versions.</p> <h2>ENVIRONMENT</h2>
<p><b>LIBMOUNT_DEBUG</b>=all</p>
<p>enables <b>libmount</b> debug output.</p>
<p><b>LIBBLKID_DEBUG</b>=all</p>
<p>enables <b>libblkid</b> debug output.</p> <h2>FILES</h2>
<p><i>/dev/sd??</i></p>
<p>standard paging devices</p>
<p><i>/etc/fstab</i></p>
<p>ascii filesystem description table</p> <h2>NOTES</h2> <h3>Files with holes</h3>
<p>The swap file implementation in the kernel expects to be able to write to the file directly, without the assistance of the filesystem. This is a problem on files with holes or on copy-on-write files on filesystems like Btrfs.</p>
<p>Commands like <b><a href="/docs/linux/man/1-cp/">cp</a></b>(1) or <b><a href="/docs/linux/man/1-truncate/">truncate</a></b>(1) create files with holes. These files will be rejected by <b>swapon</b>.</p>
<p>Preallocated files created by <b><a href="/docs/linux/man/1-fallocate/">fallocate</a></b>(1) may be interpreted as files with holes too depending of the filesystem. Preallocated swap files are supported on XFS since Linux 4.18.</p>
<p>The most portable solution to create a swap file is to use <b><a href="/docs/linux/man/1-dd/">dd</a></b>(1) and <i>/dev/zero</i>.</p> <h3>Btrfs</h3>
<p>Swap files on Btrfs are supported since Linux 5.0 on files with <b>nocow</b> attribute. See the <b><a href="/docs/linux/man/5-btrfs/">btrfs</a></b>(5) manual page for more details.</p>
<p>Since version 2.41, the command <b>mkswap --file</b> can create a new swap file with the <b>nocow</b> attribute.</p> <h3>NFS</h3>
<p>Swap over <b>NFS</b> may not work.</p> <h3>Suspend</h3>
<p><b>swapon</b> automatically detects and rewrites a swap space signature with old software suspend data (e.g., <b>S1SUSPEND</b>, <b>S2SUSPEND</b>, ...). The problem is that if we don’t do it, then we get data corruption the next time an attempt at unsuspending is made.</p> <h2>HISTORY</h2>
<p>The <b>swapon</b> command appeared in 4.0BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-swapoff/">swapoff</a></b>(2), <b><a href="/docs/linux/man/2-swapon/">swapon</a></b>(2), <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5), <b><a href="/docs/linux/man/8-init/">init</a></b>(8), <b><a href="/docs/linux/man/1-fallocate/">fallocate</a></b>(1), <b><a href="/docs/linux/man/8-mkswap/">mkswap</a></b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), <b><a href="/docs/linux/man/8-rc/">rc</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>swapon</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
