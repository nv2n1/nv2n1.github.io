---

title: "findmnt(8)"
name: "findmnt"
section: "8"
letter: "f"
url: "/docs/linux/man/8-findmnt/"
description: "findmnt – find a filesystem"
---

<p>findmnt – find a filesystem</p> <h2>SYNOPSIS</h2>
<p>findmnt [options]</p><p>findmnt [options] device|mountpoint</p><p>findmnt [options] [--source] device [--target path|--mountpoint mountpoint]</p><h2>DESCRIPTION</h2>
<p><b>findmnt</b> will list all mounted filesystems or search for a filesystem. The <b>findmnt</b> command is able to search in <i>/etc/fstab</i>, <i>/etc/mtab</i> or <i>/proc/self/mountinfo</i>. If <i>device</i> or <i>mountpoint</i> is not given, all filesystems are shown.</p>
<p>The device may be specified by device name, major:minor numbers, filesystem label or UUID, or partition label or UUID. Note that <b>findmnt</b> follows <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) behavior where a device name may be interpreted as a mountpoint (and vice versa) if the <b>--target</b>, <b>--mountpoint</b> or <b>--source</b> options are not specified.</p>
<p>The command-line option <b>--target</b> accepts any file or directory and then <b>findmnt</b> displays the filesystem for the given path.</p>
<p>The command prints all mounted filesystems in the tree-like format by default. The default output, is subject to change. So whenever possible, you should avoid using default output in your scripts. Always explicitly define expected columns by using <b>--output columns-list</b> in environments where a stable output is required.</p>
<p>The relationship between block devices and filesystems is not always one-to-one. The filesystem may use more block devices. This is why <b>findmnt</b> provides SOURCE and SOURCES (pl.) columns. The column SOURCES displays all devices where it is possible to find the same filesystem UUID (or another tag specified in <i>fstab</i> when executed with <b>--fstab</b> and <b>--evaluate</b>).</p> <h2>OPTIONS</h2>
<p><b>-A</b>, <b>--all</b></p>
<p>Disable all built-in filters and print all filesystems.</p>
<p><b>-a</b>, <b>--ascii</b></p>
<p>Use ascii characters for tree formatting.</p>
<p><b>-b</b>, <b>--bytes</b></p>
<p>Print sizes in bytes rather than in human-readable form.</p><p>By default, sizes are shown in units that are powers of 1024 bytes. The formal abbreviations for these units (KiB, MiB, GiB, ...) are further shortened to just their first letter: K, M, G, ....</p> <p><b>-C</b>, <b>--nocanonicalize</b></p>
<p>Do not canonicalize paths at all. This option affects the comparing of paths and the evaluation of tags (LABEL, UUID, etc.).</p>
<p><b>-c</b>, <b>--canonicalize</b></p>
<p>Canonicalize all printed paths.</p>
<p><b>-D</b>, <b>--df</b></p>
<p>Imitate the output of <b><a href="/docs/linux/man/1-df/">df</a></b>(1). This option is equivalent to <b>-o SOURCE,FSTYPE,SIZE,USED,AVAIL,USE%,TARGET</b> but excludes all pseudo filesystems. Use <b>--all</b> to print all filesystems. See also <b>-I</b>, <b>--dfi</b> options.</p>
<p><b>-d</b>, <b>--direction</b> <i>word</i></p>
<p>The search direction, either <b>forward</b> or <b>backward</b>.</p>
<p><b>-e</b>, <b>--evaluate</b></p>
<p>Convert all tags (LABEL, UUID, PARTUUID, or PARTLABEL) to the corresponding device names for the SOURCE column. It’s an unusual situation, but the same tag may be duplicated (used for more devices). For this purpose, there is SOURCES (pl.) column. This column displays by multi-line cell all devices where the tag is detected by libblkid. This option makes sense for <i>fstab</i> only.</p>
<p><b>-F</b>, <b>--tab-file</b> <i>path</i></p>
<p>Search in an alternative file. If used with <b>--fstab</b>, <b>--mtab</b> or <b>--kernel</b>, then it overrides the default paths. If specified more than once, then tree-like output is disabled (see the <b>--list</b> option).</p>
<p><b>-f</b>, <b>--first-only</b></p>
<p>Print the first matching filesystem only.</p>
<p><b>-H</b>, <b>--list-columns</b></p>
<p>List the columns that can be specified with the <b>--output</b> option. Can be used with <b>--json</b> or <b>--raw</b> to get the list in a machine-readable format.</p>
<p><b>--hyperlink</b>[<b>=</b><i>when</i>]</p>
<p>Print paths as terminal hyperlinks. The optional <i>when</i> argument can be <b>always</b>, <b>never</b>, or <b>auto</b>. If the argument is omitted, it defaults to <b>auto</b>, which means that hyperlinks will only be used when the output goes to a terminal.</p>
<p><b>-I</b>, <b>--dfi</b></p>
<p>Imitate the output of <b><a href="/docs/linux/man/1-df/">df</a></b>(1) with its <b>-i</b> option. This option is equivalent to <b>-o SOURCE,FSTYPE,INO.TOTAL,INO.USED,INO.AVAIL,INO.USE%,TARGET</b> but excludes all pseudo filesystems. Use <b>--all</b> to print all filesystems.</p>
<p><b>-i</b>, <b>--invert</b></p>
<p>Invert the sense of matching.</p>
<p><b>--id</b> <i>number</i></p>
<p>Select a filesystem using the mount node ID.</p>
<p><b>--uniq-id</b> <i>number</i></p>
<p>Select a filesystem using the mount node 64-bit ID, use with <b>--kernel=listmount</b> option.</p>
<p><b>-J</b>, <b>--json</b></p>
<p>Use JSON output format.</p>
<p><b>-k</b>, <b>--kernel</b>[<b>=</b><i>method</i>]</p>
<p>Reads information about filesystems from the kernel. This is the default output. The format is tree-like and only includes mount options managed by the kernel (see also <b>--mtab</b>).</p><p>The optional argument <i>method</i> is supported only for the long variant (<b>--kernel</b>). The short variant (<b>-k</b>) defaults to the <b>mountinfo</b> method for backward compatibility. The supported methods can be either:</p>

<p>•<b>mountinfo</b> - this is the default method and it reads data from the <i>/proc/self/mountinfo</i> file.</p>

<p>•<b>listmount</b> - This is an EXPERIMENTAL method that uses the <b>listmount</b>(2) and <b>statmount</b>(2) syscalls to generate the mount table. The output may not contain all details about mount nodes (for example, SOURCE is currently missing).</p> <p><b>-l</b>, <b>--list</b></p>
<p>Use the list output format. This output format is automatically enabled if the output is restricted by the <b>-t</b>, <b>-O</b>, <b>-S</b> or <b>-T</b> option and the option <b>--submounts</b> is not used or if more that one source file (the option <b>-F</b>) is specified.</p>
<p><b>-M</b>, <b>--mountpoint</b> <i>path</i></p>
<p>Explicitly define the mountpoint file or directory. See also <b>--target</b>.</p>
<p><b>-m</b>, <b>--mtab</b></p>
<p>Search in <i>/etc/mtab</i>. The output is in the list format by default (see <b>--tree</b>). The output may include user space mount options.</p>
<p><b>-N</b>, <b>--task</b> <i>tid</i></p>
<p>Use alternative namespace <i>/proc/&lt;tid&gt;/mountinfo</i> rather than the default <i>/proc/self/mountinfo</i>. If the option is specified more than once, then tree-like output is disabled (see the <b>--list</b> option). See also the <b><a href="/docs/linux/man/1-unshare/">unshare</a></b>(1) command.</p>
<p><b>-n</b>, <b>--noheadings</b></p>
<p>Do not print a header line.</p>
<p><b>-O</b>, <b>--options</b> <i>list</i></p>
<p>Limit the set of printed filesystems. More than one option may be specified in a comma-separated list. The <b>-t</b> and <b>-O</b> options are cumulative in effect. It is different from <b>-t</b> in that each option is matched exactly; a leading <i>no</i> at the beginning does not have global meaning. The &quot;no&quot; can used for individual items in the list. The &quot;no&quot; prefix interpretation can be disabled by &quot;+&quot; prefix.</p>
<p><b>-o</b>, <b>--output</b> <i>list</i></p>
<p>Define output columns. See the <b>--help</b> output to get a list of the currently supported columns. The <b>TARGET</b> column contains tree formatting if the <b>--list</b> or <b>--raw</b> options are not specified.</p><p>The default list of columns may be extended if <i>list</i> is specified in the format <i>+list</i> (e.g., <b>findmnt -o +PROPAGATION</b>).</p> <p><b>--output-all</b></p>
<p>Output almost all available columns. The columns that require <b>--poll</b> are not included.</p>
<p><b>-P</b>, <b>--pairs</b></p>
<p>Produce output in the form of key=&quot;value&quot; pairs. All potentially unsafe value characters are hex-escaped (\x&lt;code&gt;). See also option <b>--shell</b>.</p><p>Note that SOURCES column, use multi-line cells. In these cases, the column use an array-like formatting in the output, for example <b>name=(&quot;aaa&quot; &quot;bbb&quot; &quot;ccc&quot;)</b>.</p> <p><b>-p</b>, <b>--poll</b>[<b>=</b><i>list</i>]</p>
<p>Monitor changes in the <i>/proc/self/mountinfo</i> file. Supported actions are: mount, umount, remount and move. More than one action may be specified in a comma-separated list. All actions are monitored by default.</p><p>The time for which <b>--poll</b> will block can be restricted with the <b>--timeout</b> or <b>--first-only</b> options.</p>
<p>The standard columns always use the new version of the information from the mountinfo file, except the umount action which is based on the original information cached by <b>findmnt</b>. The poll mode allows using extra columns:</p>
<p><b>ACTION</b></p>
<p>mount, umount, move or remount action name; this column is enabled by default</p>
<p><b>OLD-TARGET</b></p>
<p>available for umount and move actions</p>
<p><b>OLD-OPTIONS</b></p>
<p>available for umount and remount actions</p> <p><b>--pseudo</b></p>
<p>Print only pseudo filesystems.</p>
<p><b>-Q</b>, <b>--filter</b> <i>expr</i></p>
<p>Print only the filesystems that meet the conditions specified by the expr.</p><p>This feature is EXPERIMENTAL. See also <b>scols-filter</b>(5). For example, include xfs having more than 50% free space:</p>  <pre>findmnt -Q 'INO.USED &lt; INO.AVAIL &amp;&amp; FSTYPE == &quot;xfs&quot;'</pre>

<p><b>-R</b>, <b>--submounts</b></p>
<p>Print recursively all submounts for the selected filesystems. The restrictions defined by options <b>-t</b>, <b>-O</b>, <b>-S</b>, <b>-T</b> and <b>--direction</b> are not applied to submounts. All submounts are always printed in tree-like order. The option enables the tree-like output format by default. This option has no effect for <b>--mtab</b> or <b>--fstab</b>.</p>
<p><b>-r</b>, <b>--raw</b></p>
<p>Use raw output format. All potentially unsafe characters are hex-escaped (\x&lt;code&gt;).</p><p>Note that column SOURCES, use multi-line cells. In these cases, the column may produce more strings on the same line.</p> <p><b>--real</b></p>
<p>Print only real filesystems.</p>
<p><b>-S</b>, <b>--source</b> <i>spec</i></p>
<p>Explicitly define the mount source. Supported specifications are <i>device</i>, <i>maj</i><b>:</b><i>min</i>, <b>LABEL=</b><i>label</i>, <b>UUID=</b><i>uuid</i>, <b>PARTLABEL=</b><i>label</i> and <b>PARTUUID=</b><i>uuid</i>.</p>
<p><b>-s</b>, <b>--fstab</b></p>
<p>Search in <i>/etc/fstab</i>. The output is in the list format (see <b>--list</b>).</p>
<p><b>--shadowed</b></p>
<p>Print only filesystems that are over-mounted by another filesystem.</p>
<p><b>-T</b>, <b>--target</b> <i>path</i></p>
<p>Define the mount target. If <i>path</i> is not a mountpoint file or directory, then <b>findmnt</b> checks the <i>path</i> elements in reverse order to get the mountpoint (this feature is supported only when searching in kernel files and unsupported for <b>--fstab</b>). It’s recommended to use the option <b>--mountpoint</b> when checks of <i>path</i> elements are unwanted and <i>path</i> is a strictly specified mountpoint.</p>
<p><b>-t</b>, <b>--types</b> <i>list</i></p>
<p>Limit the set of printed filesystems. More than one type may be specified in a comma-separated list. The list of filesystem types can be prefixed with <b>no</b> to specify the filesystem types on which no action should be taken. For more details see <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8).</p>
<p><b>--tree</b></p>
<p>Enable tree-like output if possible. The options is silently ignored for tables where is missing child-parent relation (e.g., <i>fstab</i>).</p>
<p><b>-U</b>, <b>--uniq</b></p>
<p>Ignore filesystems with duplicate mount targets, thus effectively skipping over-mounted mount points.</p>
<p><b>-u</b>, <b>--notruncate</b></p>
<p>Do not truncate text in columns. The default is to not truncate the <b>TARGET</b>, <b>SOURCE</b>, <b>UUID</b>, <b>LABEL</b>, <b>PARTUUID</b>, <b>PARTLABEL</b> columns. This option disables text truncation also in all other columns.</p>
<p><b>-v</b>, <b>--nofsroot</b></p>
<p>Do not print a [/dir] in the SOURCE column for bind mounts or btrfs subvolumes.</p>
<p><b>--verbose</b></p>
<p>Force <b>findmnt</b> to print more information (<b>--verify</b> only for now).</p>
<p><b>--vfs-all</b></p>
<p>When used with <b>VFS-OPTIONS</b> column, print all VFS (fs-independent) flags. This option is designed for auditing purposes to list also default VFS kernel mount options which are normally not listed.</p>
<p><b>-w</b>, <b>--timeout</b> <i>milliseconds</i></p>
<p>Specify an upper limit on the time for which <b>--poll</b> will block, in milliseconds.</p>
<p><b>-x</b>, <b>--verify</b></p>
<p>Check mount table content. The default is to verify <i>/etc/fstab</i> parsability and usability. It’s possible to use this option also with <b>--tab-file</b>. It’s possible to specify source (device) or target (mountpoint) to filter mount table. The option <b>--verbose</b> forces <b>findmnt</b> to print more details.</p>
<p><b>-y</b>, <b>--shell</b></p>
<p>The column name will be modified to contain only characters allowed for shell variable identifiers. This is usable, for example, with <b>--pairs</b>. Note that this feature has been automatically enabled for <b>--pairs</b> in version 2.37, but due to compatibility issues, now it’s necessary to request this behavior by <b>--shell</b>.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXIT STATUS</h2>
<p>The exit value is 0 if there is something to display, or 1 on any error (for example if no filesystem is found based on the user’s filter specification, or the device path or mountpoint does not exist).</p> <h2>ENVIRONMENT</h2>
<p><b>LIBMOUNT_FSTAB</b>=&lt;path&gt;</p>
<p>overrides the default location of the <i>fstab</i> file</p>
<p><b>LIBMOUNT_MTAB</b>=&lt;path&gt;</p>
<p>overrides the default location of the <i>mtab</i> file</p>
<p><b>LIBMOUNT_DEBUG</b>=all</p>
<p>enables libmount debug output</p>
<p><b>LIBSMARTCOLS_DEBUG</b>=all</p>
<p>enables libsmartcols debug output.</p>
<p><b>LIBSMARTCOLS_DEBUG_PADDING</b>=on</p>
<p>use visible padding characters.</p>
<p><b>LIBSMARTCOLS_JSON</b>=compact|lines</p>
<p>Controls JSON output format when using <b>--json</b>. Supported values are <b>compact</b> for JSON output with minimal whitespace, and <b>lines</b> for JSON Lines format (one JSON object per line). If unset or set to any other value, pretty-printed JSON is used.</p> <h2>EXAMPLES</h2>
<p><b>findmnt --fstab -t nfs</b></p>
<p>Prints all NFS filesystems defined in <i>/etc/fstab</i>.</p>
<p><b>findmnt --fstab /mnt/foo</b></p>
<p>Prints all <i>/etc/fstab</i> filesystems where the mountpoint directory is <i>/mnt/foo</i>. It also prints bind mounts where <i>/mnt/foo</i> is a source.</p>
<p><b>findmnt --fstab --target /mnt/foo</b></p>
<p>Prints all <i>/etc/fstab</i> filesystems where the mountpoint directory is <i>/mnt/foo</i>.</p>
<p><b>findmnt --fstab --evaluate</b></p>
<p>Prints all <i>/etc/fstab</i> filesystems and converts LABEL= and UUID= tags to the real device names.</p>
<p><b>findmnt -n --raw --evaluate --output=target LABEL=/boot</b></p>
<p>Prints only the mountpoint where the filesystem with label &quot;/boot&quot; is mounted.</p>
<p><b>findmnt --poll --mountpoint /mnt/foo</b></p>
<p>Monitors mount, unmount, remount and move on <i>/mnt/foo</i>.</p>
<p><b>findmnt --poll=umount --first-only --mountpoint /mnt/foo</b></p>
<p>Waits for <i>/mnt/foo</i> unmount.</p>
<p><b>findmnt --poll=remount -t ext3 -O ro</b></p>
<p>Monitors remounts to read-only mode on all ext3 filesystems.</p> <h2>AUTHORS</h2>
<p><i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) <b>scols-filter</b>(5)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>findmnt</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
