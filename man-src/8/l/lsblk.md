---

title: "lsblk(8)"
name: "lsblk"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lsblk/"
description: "lsblk – list block devices"
---

<p>lsblk – list block devices</p> <h2>SYNOPSIS</h2>
<pre><code>lsblk [options] [device...]</code></pre><h2>DESCRIPTION</h2>
<p><b>lsblk</b> lists information about all available or the specified block devices. The <b>lsblk</b> command reads the <b>sysfs</b> filesystem and <b>udev db</b> to gather information. If the udev db is not available or <b>lsblk</b> is compiled without udev support, then it tries to read LABELs, UUIDs and filesystem types from the block device. In this case root permissions are necessary.</p>
<p>By default, the command prints all block devices (except RAM disks) in a tree-like format. The same device can be repeated in the tree if it relates to other devices. The <b>--merge</b> option is recommended for more complicated setups to gather groups of devices and describe complex N:M relationships.</p>
<p>The tree-like output (or <b>children[]</b> array in the JSON output) is enabled only if NAME column it present in the output or when <b>--tree</b> command line option is used. See also <b>--nodeps</b> and <b>--list</b> to control the tree formatting.</p>
<p>The default output, as well as the default output from options like <b>--fs</b> and <b>--topology</b>, is subject to change. So whenever possible, you should avoid using default outputs in your scripts. Always explicitly define expected columns by using <b>--output</b> <i>columns-list</i> and <b>--list</b> in environments where a stable output is required.</p>
<p>Use <b>lsblk --list-columns</b> to get a list of all available columns.</p>
<p>Note that <b>lsblk</b> might be executed in time when <b>udev</b> does not have all information about recently added or modified devices yet. In this case it is recommended to use <b>udevadm settle</b> before <b>lsblk</b> to synchronize with udev.</p>
<p>The relationship between block devices and filesystems is not always one-to-one. The filesystem may use more block devices, or the same filesystem may be accessible by more paths. This is the reason why <b>lsblk</b> provides MOUNTPOINT and MOUNTPOINTS (pl.) columns. The column MOUNTPOINT displays only one mount point (usually the last mounted instance of the filesystem), and the column MOUNTPOINTS displays by multi-line cell all mount points associated with the device.</p> <h2>OPTIONS</h2>
<p><b>-A</b>, <b>--noempty</b></p>
<p>Don’t print empty devices.</p>
<p><b>-a</b>, <b>--all</b></p>
<p>Disable all built-in filters and list all empty devices and RAM disk devices too.</p>
<p><b>-b</b>, <b>--bytes</b></p>
<p>Print sizes in bytes rather than in human-readable form.</p><p>By default, sizes are shown in units that are powers of 1024 bytes. The formal abbreviations for these units (KiB, MiB, GiB, ...) are further shortened to just their first letter: K, M, G, ....</p> <p><b>-H</b>, <b>--list-columns</b></p>
<p>List the columns that can be specified with the <b>--output</b> option. Can be used with <b>--json</b> or <b>--raw</b> to get the list in a machine-readable format.</p>
<p><b>-D</b>, <b>--discard</b></p>
<p>Print information about the discarding capabilities (TRIM, UNMAP) for each device.</p>
<p><b>-d</b>, <b>--nodeps</b></p>
<p>Do not print holder devices or slaves. For example, <b>lsblk --nodeps /dev/sda</b> prints information about the sda device only.</p>
<p><b>-E</b>, <b>--dedup</b> <i>column</i></p>
<p>Use <i>column</i> as a de-duplication key to de-duplicate output tree. If the key is not available for the device, or the device is a partition and parental whole-disk device provides the same key than the device is always printed.</p><p>The usual use case is to de-duplicate output on system multi-path devices, for example by <b>-E WWN</b>.</p> <p><b>-e</b>, <b>--exclude</b> <i>list</i></p>
<p>Exclude the devices specified by the comma-separated <i>list</i> of major device numbers. Note that RAM disks (major=1) are excluded by default if <b>--all</b> is not specified. The filter is applied to the top-level devices only. This may be confusing for <b>--list</b> output format where hierarchy of the devices is not obvious.</p>
<p><b>-f</b>, <b>--fs</b></p>
<p>Output info about filesystems. This option is equivalent to <b>-o NAME,FSTYPE,FSVER,LABEL,UUID,FSAVAIL,FSUSE%,MOUNTPOINTS</b>. The authoritative information about filesystems and raids is provided by the <b><a href="/docs/linux/man/8-blkid/">blkid</a></b>(8) command.</p>
<p><b>--hyperlink</b>[<b>=</b><i>when</i>]</p>
<p>Print paths as terminal hyperlinks. The optional <i>when</i> argument can be <b>always</b>, <b>never</b>, or <b>auto</b>. If the argument is omitted, it defaults to <b>auto</b>, which means that hyperlinks will only be used when the output goes to a terminal.</p>
<p><b>-I</b>, <b>--include</b> <i>list</i></p>
<p>Include devices specified by the comma-separated <i>list</i> of major device numbers. The filter is applied to the top-level devices only. This may be confusing for <b>--list</b> output format where hierarchy of the devices is not obvious.</p>
<p><b>-i</b>, <b>--ascii</b></p>
<p>Use ASCII characters for tree formatting.</p>
<p><b>-J</b>, <b>--json</b></p>
<p>Use JSON output format. It’s strongly recommended to use <b>--output</b> and also <b>--tree</b> if necessary. Note that <b>children[]</b> is used only if NAME column or <b>--tree</b> is used.</p>
<p><b>-l</b>, <b>--list</b></p>
<p>Produce output in the form of a list. The output does not provide information about relationships between devices and since version 2.34 every device is printed only once if <b>--pairs</b> or <b>--raw</b> not specified (the parsable outputs are maintained in backwardly compatible way).</p>
<p><b>-M</b>, <b>--merge</b></p>
<p>Group parents of sub-trees to provide more readable output for RAIDs and Multi-path devices. The tree-like output is required.</p>
<p><b>-m</b>, <b>--perms</b></p>
<p>Output info about device owner, group and mode. This option is equivalent to <b>-o NAME,SIZE,OWNER,GROUP,MODE</b>.</p>
<p><b>-N</b>, <b>--nvme</b></p>
<p>Output info about NVMe devices only.</p>
<p><b>-v</b>, <b>--virtio</b></p>
<p>Output info about virtio devices only.</p>
<p><b>-n</b>, <b>--noheadings</b></p>
<p>Do not print a header line.</p>
<p><b>-o</b>, <b>--output</b> <i>list</i></p>
<p>Specify which output columns to print. Use <b>--list-columns</b> to get a list of all supported columns. The columns may affect tree-like output. The default is to use tree for the column 'NAME' (see also <b>--tree</b>).</p><p>The default list of columns may be extended if <i>list</i> is specified in the format <i>+list</i> (e.g., <b>lsblk -o +UUID</b>).</p> <p><b>-O</b>, <b>--output-all</b></p>
<p>Output all available columns.</p>
<p><b>-P</b>, <b>--pairs</b></p>
<p>Produce output in the form of key=&quot;value&quot; pairs. The output lines are still ordered by dependencies. All potentially unsafe value characters are hex-escaped (\x&lt;code&gt;). See also option <b>--shell</b>.</p>
<p><b>-p</b>, <b>--paths</b></p>
<p>Print full device paths.</p>
<p><b>-Q</b>, <b>--filter</b> <i>expression</i></p>
<p>Print only the devices that meet the conditions specified by <i>expression</i>. The filter is assessed prior to <b>lsblk</b> collecting data for all output columns. Only the necessary data for the lazy evaluation of the expression is retrieved from the system. This approach can enhance performance when compared to post-filtering, as commonly done by tools such as <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1).</p><p>This feature is EXPERIMENTAL. See also <b>scols-filter</b>(5).</p>
<p>For example, to exclude sda and sdb, but print everything else ('!~' is a negative regular-expression matching operator):</p>  <pre>lsblk --filter 'NAME !~ &quot;sd[ab]&quot;'</pre>

<p><b>--highlight</b> <i>expression</i></p>
<p>Colorize lines matching <i>expression</i>.</p><p>This feature is EXPERIMENTAL. See also <b>scols-filter</b>(5).</p> <p><b>--ct</b> <i>name</i>[<b>:</b><i>parameter</i>[<b>:</b><i>function</i>]]</p>
<p>Define a custom counter. Custom counters are printed after the standard output. The <i>name</i> is the custom name of the counter, the optional <i>parameter</i> is the name of the column to be used for the counter, and the optional <i>function</i> specifies the aggregation function. Supported functions are: <b>count</b>, <b>min</b>, <b>max</b>, <b>sum</b>. The default function is <b>count</b>. If <i>parameter</i> is not specified, then the counter counts the number of lines.</p><p>This feature is EXPERIMENTAL. See also <b>--ct-filter</b>.</p>
<p>For example, <b>--ct MyCounter:SIZE:sum</b> reports the total of the SIZE values. To report the number of SATA disks, one can use:</p>  <pre>lsblk --ct-filter 'TYPE==&quot;disk&quot; &amp;&amp; TRAN==&quot;sata&quot;' \
      --ct &quot;Number of SATA devices&quot;</pre>

<p><b>--ct-filter</b> <i>expression</i></p>
<p>Define a restriction for the next counter.</p><p>This feature is EXPERIMENTAL. See also <b>--ct</b> and <b>scols-filter</b>(5).</p>
<p>For example, to aggregate sizes by device type:</p>  <pre>lsblk --ct-filter 'TYPE==&quot;part&quot;' --ct Partitions:SIZE:sum \
      --ct-filter 'TYPE==&quot;disk&quot;' --ct WholeDisks:SIZE:sum</pre>

<p><b>-r</b>, <b>--raw</b></p>
<p>Produce output in raw format. The output lines are still ordered by dependencies. All potentially unsafe characters are hex-escaped (\x&lt;code&gt;) in the NAME, KNAME, LABEL, PARTLABEL and MOUNTPOINT columns.</p>
<p><b>-S</b>, <b>--scsi</b></p>
<p>Output info about SCSI devices only. All partitions, slaves and holder devices are ignored.</p>
<p><b>-s</b>, <b>--inverse</b></p>
<p>Print dependencies in inverse order. If the <b>--list</b> output is requested then the lines are still ordered by dependencies.</p>
<p><b>-T</b>, <b>--tree</b>[<b>=</b><i>column</i>]</p>
<p>Force tree-like output format. If <i>column</i> is specified, then a tree is printed in the column. The default is NAME column.</p>
<p><b>-t</b>, <b>--topology</b></p>
<p>Output info about block-device topology. This option is equivalent to</p><p><b>-o NAME,ALIGNMENT,MIN-IO,OPT-IO,PHY-SEC,LOG-SEC,ROTA,SCHED,RQ-SIZE,RA,WSAME</b>.</p> <p><b>-w</b>, <b>--width</b> <i>number</i></p>
<p>Specifies output width as a number of characters. The default is the number of the terminal columns, and if not executed on a terminal, then output width is not restricted at all by default. This option also forces <b>lsblk</b> to assume that terminal control characters and unsafe characters are not allowed. The expected use-case is for example when <b>lsblk</b> is used by the <b><a href="/docs/linux/man/1-watch/">watch</a></b>(1) command.</p>
<p><b>-x</b>, <b>--sort</b> <i>column</i></p>
<p>Sort output lines by <i>column</i>. This option enables <b>--list</b> output format by default. It is possible to use the option <b>--tree</b> to force tree-like output and than the tree branches are sorted by the <i>column</i>.</p>
<p><b>-y</b>, <b>--shell</b></p>
<p>The column name will be modified to contain only characters allowed for shell variable identifiers, for example, MIN_IO and FSUSE_PCT instead of MIN-IO and FSUSE%. This is usable, for example, with <b>--pairs</b>. Note that this feature has been automatically enabled for <b>--pairs</b> in version 2.37, but due to compatibility issues, now it’s necessary to request this behavior by <b>--shell</b>.</p>
<p><b>-z</b>, <b>--zoned</b></p>
<p>Print the zone related information for each device.</p>
<p><b>--sysroot</b> <i>directory</i></p>
<p>Gather data for a Linux instance other than the instance from which the <b>lsblk</b> command is issued. The specified directory is the system root of the Linux instance to be inspected. The real device nodes in the target directory can be replaced by text files with udev attributes.</p>
<p><b>--properties-by</b> <i>list</i></p>
<p>This option specifies the methods used by <b>lsblk</b> to gather information about filesystems and partition tables. The list is a comma-separated list of method names. The default setting is &quot;file,udev,blkid&quot;. The supported methods are:</p><p><b>udev</b></p>
<p>Reads data from udev DB. If unsuccessful, it continues to the next probing method.</p>
<p><b>blkid</b></p>
<p>Reads data directly from the device using libblkid. If unsuccessful, it continues to the next probing method.</p>
<p><b>file</b></p>
<p>Reads data from a file. This method is only used if the --sysroot option is specified. This method always stops probing if used.</p>
<p><b>none</b></p>
<p>Does not probe. This method always stops probing.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXIT STATUS</h2>
<p>0</p>
<p>success</p>
<p>1</p>
<p>failure</p>
<p>32</p>
<p>none of specified devices found</p>
<p>64</p>
<p>some specified devices found, some not found</p> <h2>COLORS</h2>
<p>The output colorization is implemented by <b>terminal-colors.d</b>(5) functionality. Implicit coloring can be disabled by an empty file</p> <p><i>/etc/terminal-colors.d/lsblk.disable</i> <br/>
</p> <p>for the <b>lsblk</b> command or for all tools by</p> <p><i>/etc/terminal-colors.d/disable</i> <br/>
</p> <p>Since version 2.41, the $NO_COLOR environment variable is also supported to disable output colorization unless explicitly enabled by a command-line option.</p>
<p>The user-specific <i>$XDG_CONFIG_HOME/terminal-colors.d</i> or <i>$HOME/.config/terminal-colors.d</i> overrides the global setting.</p>
<p>Note that the output colorization may be enabled by default, and in this case <i>terminal-colors.d</i> directories do not have to exist yet.</p> <h2>ENVIRONMENT</h2>
<p><b>LSBLK_DEBUG</b>=all</p>
<p>enables <b>lsblk</b> debug output.</p>
<p><b>LIBBLKID_DEBUG</b>=all</p>
<p>enables <b>libblkid</b> debug output.</p>
<p><b>LIBMOUNT_DEBUG</b>=all</p>
<p>enables <b>libmount</b> debug output.</p>
<p><b>LIBSMARTCOLS_DEBUG</b>=all</p>
<p>enables libsmartcols debug output.</p>
<p><b>LIBSMARTCOLS_DEBUG_PADDING</b>=on</p>
<p>use visible padding characters.</p>
<p><b>LIBSMARTCOLS_JSON</b>=compact|lines</p>
<p>Controls JSON output format when using <b>--json</b>. Supported values are <b>compact</b> for JSON output with minimal whitespace, and <b>lines</b> for JSON Lines format (one JSON object per line). If unset or set to any other value, pretty-printed JSON is used.</p>
<p><b>LSBLK_COLUMNS</b>=</p>
<p>specifies a comma-separated list of output columns to print. All columns listed by <b>--list-columns</b> can be used.</p> <h2>NOTES</h2>
<p>For partitions, some information (e.g., queue attributes) is inherited from the parent device.</p>
<p>The <b>lsblk</b> command needs to be able to look up each block device by major:minor numbers, which is done by using <i>/sys/dev/block</i>. This sysfs block directory appeared in kernel 2.6.27 (October 2008). In case of problems with a new enough kernel, check that <b>CONFIG_SYSFS</b> was enabled at the time of the kernel build.</p> <h2>AUTHORS</h2>
<p><i>Milan Broz</i> &lt;gmazyland@gmail.com&gt;, <i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-blkid/">blkid</a></b>(8), <b><a href="/docs/linux/man/8-findmnt/">findmnt</a></b>(8) <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1), <b>scols-filter</b>(5)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>lsblk</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
