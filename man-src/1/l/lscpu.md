---

title: "lscpu(1)"
name: "lscpu"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lscpu/"
description: "lscpu – display information about the CPU architecture"
---

<p>lscpu – display information about the CPU architecture</p> <h2>SYNOPSIS</h2>
<pre><code>lscpu [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>lscpu</b> gathers CPU architecture information from <i>sysfs</i>, <i>/proc/cpuinfo</i> and any applicable architecture-specific libraries (e.g. <b>librtas</b> on Powerpc). The command output can be optimized for parsing or for easy readability by humans. The information includes, for example, the number of CPUs, threads, cores, sockets, and Non-Uniform Memory Access (NUMA) nodes. There is also information about the CPU caches and cache sharing, family, model, bogoMIPS, byte order, stepping and microcode version.</p>
<p>The default output formatting on a terminal is subject to change and may be optimized for better readability. The output for non-terminals (e.g., pipes) is never affected by this optimization and it is always in &quot;Field: data\n&quot; format. Use for example &quot;<b>lscpu | less</b>&quot; to see the default output without optimizations.</p>
<p>In virtualized environments, the CPU architecture information displayed reflects the configuration of the guest operating system which is typically different from the physical (host) system. On architectures that support retrieving physical topology information, <b>lscpu</b> also displays the number of physical sockets, chips, cores in the host system.</p>
<p>Options that produce an output table accept an optional <i>list</i> argument. This <i>list</i> is a comma-separated series of column labels to limit the table to only the specified columns, arranged in the specified order. Use <b>--help</b> to see a list of valid column labels. The labels are case insensitive. Not all columns are supported on all architectures. If an unsupported column is specified, <b>lscpu</b> prints the column but does not provide any data for it.</p>
<p>The cache sizes are reported as summary from all CPUs. The versions before v2.34 reported per-core sizes, but this output was confusing due to complicated CPUs topology and the way how caches are shared between CPUs. For more details about caches see <b>--cache</b>. Since version v2.37 <b>lscpu</b> follows cache IDs as provided by Linux kernel and it does not always start from zero.</p> <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--all</b></p>
<p>Include lines for online and offline CPUs in the output (default for <b>-e</b>). This option may only be specified together with option <b>-e</b> or <b>-p</b>.</p>
<p><b>-B</b>, <b>--bytes</b></p>
<p>Print sizes in bytes rather than in human-readable form.</p><p>By default, sizes are shown in units that are powers of 1024 bytes. The formal abbreviations for these units (KiB, MiB, GiB, ...) are further shortened to just their first letter: K, M, G, ....</p> <p><b>-b</b>, <b>--online</b></p>
<p>Limit the output to online CPUs (default for <b>-p</b>). This option may only be specified together with option <b>-e</b> or <b>-p</b>.</p>
<p><b>-C</b>, <b>--caches</b>[<b>=</b><i>list</i>]</p>
<p>Display details about CPU caches. For details about available information see <b>--list-columns</b> output.</p><p>If the <i>list</i> argument is omitted, all columns for which data is available are included in the command output.</p>
<p>When specifying the <i>list</i> argument, the option string plus the equal sign (=) plus the <i>list</i> may not contain any whitespace. Examples: <b>-C=NAME,ONE-SIZE</b> or <b>--caches=NAME,ONE-SIZE</b>.</p>
<p>The default list of columns may be extended if list is specified in the format +list (e.g., <b>lscpu -C=+ALLOC-POLICY</b>).</p> <p><b>-c</b>, <b>--offline</b></p>
<p>Limit the output to offline CPUs. This option may only be specified together with option <b>-e</b> or <b>-p</b>.</p>
<p><b>-e</b>, <b>--extended</b>[<b>=</b><i>list</i>]</p>
<p>Display the CPU information in human-readable format.</p><p>If the <i>list</i> argument is omitted, the default columns are included in the command output. The default output is subject to change.</p>
<p>When specifying the <i>list</i> argument, the option string plus the equal sign (=) plus the <i>list</i> may not contain any whitespace. Examples: <b>-e=cpu,node</b> or <b>--extended=cpu,node</b>.</p>
<p>The default list of columns may be extended if list is specified in the format +list (e.g., lscpu -e=+MHZ).</p> <p><b>-H</b>, <b>--list-columns</b></p>
<p>List the columns that can be specified with the <b>--extended</b>, <b>--parse</b> and <b>--caches</b> options. Can be used with <b>--json</b> or <b>--raw</b> to get the list in a machine-readable format.</p>
<p><b>--hierarchic</b>[<b>=</b><i>when</i>]</p>
<p>Use subsections in summary output. For backward compatibility, the default is to use subsections only when output on a terminal, and to use flattened output on a non-terminal. The optional argument <i>when</i> can be <b>never</b>, <b>always</b>, or <b>auto</b>. If the <i>when</i> argument is omitted, it defaults to <b>always</b>.</p>
<p><b>-J</b>, <b>--json</b></p>
<p>Use JSON output format for the default summary or extended output (see <b>--extended</b>). For backward compatibility, JSON output follows the default summary behavior for non-terminals (e.g., pipes) where subsections are missing. See also <b>--hierarchic</b>.</p>
<p><b>--output-all</b></p>
<p>Output all available columns. This option must be combined with either <b>--extended</b>, <b>--parse</b>, or <b>--caches</b>.</p>
<p><b>-p</b>, <b>--parse</b>[<b>=</b><i>list</i>]</p>
<p>Optimize the command output for easy parsing.</p><p>If the <i>list</i> argument is omitted, the command output is compatible with earlier versions of <b>lscpu</b>. In this compatible format, two commas are used to separate CPU cache columns. If no CPU caches are identified the cache column is omitted. If the <i>list</i> argument is used, cache columns are separated with a colon (:).</p>
<p>When specifying the <i>list</i> argument, the option string plus the equal sign (=) plus the <i>list</i> may not contain any whitespace. Examples: <b>-p=cpu,online,mhz</b> or <b>--parse=cpu,online,mhz</b>.</p>
<p>The default list of columns may be extended if list is specified in the format +list (e.g., lscpu -p=+MHZ).</p> <p><b>-r</b>, <b>--raw</b></p>
<p>Produce output in its raw format. This option is only applicable for the <b>--extended</b>, <b>--parse</b>, and <b>--caches</b> outputs.</p>
<p><b>-s</b>, <b>--sysroot</b> <i>directory</i></p>
<p>Gather CPU data for a Linux instance other than the instance from which the <b>lscpu</b> command is issued. The specified <i>directory</i> is the system root of the Linux instance to be inspected.</p>
<p><b>-x</b>, <b>--hex</b></p>
<p>Use hexadecimal masks for CPU sets (for example &quot;ff&quot;). The default is to print the sets in list format (for example 0,1). Note that before version 2.30 the mask has been printed with 0x prefix.</p>
<p><b>-y</b>, <b>--physical</b></p>
<p>Display physical IDs for all columns with topology elements (core, socket, etc.). Other than logical IDs, which are assigned by <b>lscpu</b>, physical IDs are platform-specific values that are provided by the kernel. Physical IDs are not necessarily unique and they might not be arranged sequentially. If the kernel could not retrieve a physical ID for an element <b>lscpu</b> prints the dash (-) character.</p><p>The CPU logical numbers are not affected by this option.</p> <p><b>--arm-id</b>[<b>=</b><i>list</i>]</p>
<p>Print a list of the known ARM core implementers and their human readable names.</p><p>If an argument is given, print a list of the individual core IDs and their names, for the given implementer.</p> <p><b>--arm-model</b> <i>id</i></p>
<p>Print the name for this specific core model. This requires passing <b>--arm-id=</b><i>id</i><b></b><i> to indicate the implementer id as well.</i></p>
<p><b>--annotate</b>[<b>=</b><i>when</i>]</p>
<p>Adds an annotation to each column header name. Such an annotation can be shown as a tooltip by terminals that support this feature. The optional <i>when</i> argument can be <b>always</b>, <b>never</b>, or <b>auto</b>. If the argument is omitted, it defaults to <b>auto</b>, which means that annotations will only be used when the output goes to a terminal.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>ENVIRONMENT</h2>
<p>LSCPU_COLUMNS=</p>
<p>Specifies a comma-separated list of output columns to print. All columns listed by <b>--list-columns</b> for the options <b>-e</b> and <b>-p</b> can be used.</p>
<p>LSCPU_CACHES_COLUMNS=</p>
<p>Same as <b>LSCPU_COLUMNS</b> with the difference that columns only listed for the <b>-C</b> option can be used.</p>
<p><b>LIBSMARTCOLS_DEBUG</b>=all</p>
<p>enables libsmartcols debug output.</p>
<p><b>LIBSMARTCOLS_DEBUG_PADDING</b>=on</p>
<p>use visible padding characters.</p>
<p><b>LIBSMARTCOLS_JSON</b>=compact|lines</p>
<p>Controls JSON output format when using <b>--json</b>. Supported values are <b>compact</b> for JSON output with minimal whitespace, and <b>lines</b> for JSON Lines format (one JSON object per line). If unset or set to any other value, pretty-printed JSON is used.</p> <h2>COLUMNS</h2>
<p>A list of valid column labels can be viewed with the <b>--list-columns</b> option.</p> <h2>NOTES</h2>
<p>The default output is subject to change. So whenever possible, you should avoid using default output in your scripts.</p> <h2>BUGS</h2>
<p>The basic overview of CPU models is based on heuristics, taking into account differences such as CPU model names and implementer IDs. In some (unusual) cases, CPUs may differentiate in flags or BogoMIPS, but these differences are ignored in the lscpu overview.</p>
<p>Sometimes in Xen Dom0 the kernel reports wrong data.</p>
<p>On virtual hardware the number of cores per socket, etc. can be wrong.</p> <h2>AUTHORS</h2>
<p><i>Cai Qian</i> &lt;qcai@redhat.com&gt;, <i>Karel Zak</i> &lt;kzak@redhat.com&gt;, <i>Heiko Carstens</i> &lt;heiko.carstens@de.ibm.com&gt;, <i>Christian Goeschel Ndjomouo</i> &lt;cgoesc2@wgu.edu&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-chcpu/">chcpu</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>lscpu</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
