---

title: "pcp-numastat(1)"
name: "pcp-numastat"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp-numastat/"
description: "pcp-numastat – report on NUMA memory allocation"
---

<p><b>pcp-numastat</b> - report on NUMA memory allocation</p> <h2>SYNOPSIS</h2>
<pre><code>pcp [pcp options] numastat [-mnV?] [-w width] [-p [process ...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp-numastat</b> displays NUMA allocation statistics from the kernel memory allocator. Each process has NUMA policies that specify on which node pages are allocated. The performance counters in the kernel track on which nodes memory is allocated and these values are sampled and reported by <b>pcp-numastat</b>.</p>
<p>Counters are maintained individually for each NUMA node. Details of the semantics of each reported metric can be retrieved using the following command:</p>

<pre># pminfo ‐dt mem.numa.alloc
</pre> <h2>OPTIONS</h2>
<p>When invoked via the <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1) command, the <b>-h</b>/<b>--host</b>, <b>-a</b>/<b>--archive</b>, <b>-O</b>/<b>--origin</b>, <b>-Z</b>/<b>--timezone</b> and several other <i>pcp options</i> become indirectly available; refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of these options.</p>
<p>The additional command line options available for <b>pcp-numastat</b> are:</p>
<dl> 
<dt><b>-m</b>, <b>--meminfo</b></dt> 
<dd>Display meminfo-like system-wide memory usage.</dd> 
<dt><b>-n</b>, <b>--numastat</b></dt> 
<dd>Display the numastat statistics info.</dd> 
<dt><b>-p</b>, <b>--process</b></dt> 
<dd>Display per-process NUMA memory usage from <b>proc.numa_maps</b> metrics. Any trailing <i>process</i> operands are treated as process IDs (when the operand is all digits) or regular expressions for command name matching. Matching for command names is performed against the full command line (as reported by <b>proc.psinfo.psargs</b>). When a single process ID operand is provided and it matches exactly one process, a detailed table of Hugepage, Heap, Stack and Private mappings is shown (as in <b>numastat -p</b>). When multiple process ID operands are provided, a per-process summary table is shown (also like <b>numastat -p</b>) and may be split into multiple node column blocks based on the available display width.</dd>
</dl>
<p>In the per-process view, node columns are always shown for all NUMA nodes present on the system (as reported by PCP NUMA inventory metrics), even if individual <b>proc.numa_maps</b> metric instances omit some nodes. Missing per-process metrics are reported as zero.</p>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display the current version of the command.</dd> 
<dt><b>-w</b> <i>width</i>, <b>--width</b>=<i>width</i></dt> 
<dd>Limit display to <i>width</i>.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>NOTES</h2>
<p><b>pcp-numastat</b> is inspired by the <b>numastat</b>(1) command and produces the same output for the system-wide views. The per-process view (<b>-p</b>) follows the <b>numastat -p</b> layout.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1) and <b>numastat</b>(1).</p>
