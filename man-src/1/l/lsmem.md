---

title: "lsmem(1)"
name: "lsmem"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lsmem/"
description: "lsmem – list the ranges of available memory with their online status"
---

<p>lsmem – list the ranges of available memory with their online status</p> <h2>SYNOPSIS</h2>
<pre><code>lsmem [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lsmem</b> command lists the ranges of available memory with their online status. The listed memory blocks correspond to the memory block representation in sysfs. The command also shows the size of a single memory block and the total amounts of memory in online and offline state.</p>
<p>The default output is compatible with the original implementation from s390-tools, but it’s strongly recommended to avoid using default outputs in your scripts. Always explicitly define expected columns by using the <b>--output</b> option together with a columns list in environments where a stable output is required.</p>
<p>The <b>lsmem</b> command always lists a new memory range when the current memory block differs from the previous block by some output column. This default behavior can be overridden with the <b>--split</b> option (for example: <b>lsmem --split=ZONES</b>). The special word <b>none</b> may be used with <b>--split</b> to ignore all differences between memory blocks and to create contiguous ranges that are as large as possible. The opposite semantics has <b>--all</b>, which lists all individual memory blocks.</p>
<p>Note that some output columns may provide inaccurate information if a splitting policy forces <b>lsmem</b> to ignore differences in some attributes. For example, if you merge removable and non-removable memory blocks into a single range, then the whole range will be marked as non-removable in <b>lsmem</b> output.</p>
<p>The supported columns are <b>RANGE</b>, <b>SIZE</b>, <b>STATE</b>, <b>REMOVABLE</b>, <b>BLOCK</b>, <b>NODE</b>, <b>ZONES</b>, <b>CONFIGURED</b>, and <b>MEMMAP-ON-MEMORY</b>.</p> <p><b>RANGE</b></p>
<p>The start and end physical addresses of the memory range.</p>
<p><b>SIZE</b></p>
<p>The size of the memory range, representing the total amount of memory in that range.</p>
<p><b>STATE</b></p>
<p>The current online status of the memory range. Common states include online, offline, and transitional states.</p>
<p><b>REMOVABLE</b></p>
<p>Whether the memory is removable.</p>
<p><b>BLOCK</b></p>
<p>The specific memory block number or range.</p>
<p><b>NODE</b></p>
<p>The NUMA (Non-Uniform Memory Access) node to which the memory block belongs.</p>
<p><b>ZONES</b></p>
<p>The memory zones to which the blocks belongs, such as DMA, Normal, Movable.</p>
<p><b>CONFIGURED</b></p>
<p>The configuration state of a memory block. Refer to <b><a href="/docs/linux/man/8-chmem/">chmem</a></b>(8) for details on configuring or deconfiguring memory blocks.</p>
<p><b>MEMMAP-ON-MEMORY</b></p>
<p>The memmap-on-memory state of the memory block at configuration time. This setting indicates where memory hotplug stores its internal metadata (the struct pages array or memmap). If MEMMAP-ON-MEMORY is set to 1, the metadata is allocated directly from the newly added hotplugged memory, enabling hot-add operations even when the system is under high memory pressure. If set to 0, the memmap metadata is allocated from existing system memory.</p>
<p>Not all columns are supported on all systems. If an unsupported column is specified, <b>lsmem</b> prints the column but does not provide any data for it. Additionally, <b>lsmem</b> may skip columns like <b>CONFIGURED</b> or <b>MEMMAP-ON-MEMORY</b> if these states are not relevant to the system’s architecture.</p>
<p>On systems that can configure/deconfigure memory, memory needs to be configured before it can come online.</p>
<p>The &quot;Memmap on memory parameter&quot; summary line shows the global memmap-on-memory setting for memory_hotplug. This is typically set on the kernel command line via memory_hotplug.memmap_on_memory.</p> <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--all</b></p>
<p>List each individual memory block, instead of combining memory blocks with similar attributes.</p>
<p><b>-b</b>, <b>--bytes</b></p>
<p>Print sizes in bytes rather than in human-readable form.</p><p>By default, sizes are shown in units that are powers of 1024 bytes. The formal abbreviations for these units (KiB, MiB, GiB, ...) are further shortened to just their first letter: K, M, G, ....</p> <p><b>-J</b>, <b>--json</b></p>
<p>Use JSON output format.</p>
<p><b>-n</b>, <b>--noheadings</b></p>
<p>Do not print a header line.</p>
<p><b>-o</b>, <b>--output</b> <i>list</i></p>
<p>Specify which output columns to print. Use <b>--help</b> to obtain a list of all supported columns. To extend the default list of columns specify <i>list</i> in the format <b>+</b><i>list</i>. For example, <b>lsmem -o +NODE</b>.</p>
<p><b>--output-all</b></p>
<p>Output all available columns.</p>
<p><b>-P</b>, <b>--pairs</b></p>
<p>Produce output in the form of key=&quot;value&quot; pairs. All potentially unsafe value characters are hex-escaped (\x&lt;code&gt;).</p>
<p><b>-r</b>, <b>--raw</b></p>
<p>Produce output in raw format. All potentially unsafe characters are hex-escaped (\x&lt;code&gt;).</p>
<p><b>-S</b>, <b>--split</b> <i>list</i></p>
<p>Specify which columns are used to split memory blocks into ranges. The supported columns are <b>STATE</b>, <b>REMOVABLE</b>, <b>NODE</b>, <b>ZONES</b>, <b>CONFIGURED</b>, <b>MEMMAP-ON-MEMORY</b>, and <b>none</b>. Other column names are silently ignored. For more details see <b>DESCRIPTION</b> above.</p>
<p><b>-s</b>, <b>--sysroot</b> <i>directory</i></p>
<p>Gather memory data for a Linux instance other than the instance from which the <b>lsmem</b> command is issued. The specified <i>directory</i> is the system root of the Linux instance to be inspected.</p>
<p><b>--summary</b>[<b>=</b><i>when</i>]</p>
<p>This option controls summary lines output. The optional argument <i>when</i> can be <b>never</b>, <b>always</b> or <b>only</b>. If the <i>when</i> argument is omitted, it defaults to <b>only</b>. The summary output is suppressed for <b>--raw</b>, <b>--pairs</b>, and <b>--json</b>.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>ENVIRONMENT</h2>
<p><b>LSMEM_COLUMNS</b></p>
<p>Specifies a comma-separated list of output columns to print. All columns listed in <b>--help</b> can be used.</p>
<p><b>LIBSMARTCOLS_DEBUG</b>=all</p>
<p>enables libsmartcols debug output.</p>
<p><b>LIBSMARTCOLS_DEBUG_PADDING</b>=on</p>
<p>use visible padding characters.</p>
<p><b>LIBSMARTCOLS_JSON</b>=compact|lines</p>
<p>Controls JSON output format when using <b>--json</b>. Supported values are <b>compact</b> for JSON output with minimal whitespace, and <b>lines</b> for JSON Lines format (one JSON object per line). If unset or set to any other value, pretty-printed JSON is used.</p> <h2>AUTHORS</h2>
<p><b>lsmem</b> was originally written by Gerald Schaefer for s390-tools in Perl. The C version for util-linux was written by Clemens von Mann, Heiko Carstens and Karel Zak.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-chmem/">chmem</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>lsmem</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
