---

title: "perf-top(1)"
name: "perf-top"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perf-top/"
description: "perf-top – System profiling tool."
---

<p> perf-top &#8211; System profiling tool. </p>
<h2>SYNOPSIS</h2>
<pre><code>
perf top[-e&lt;EVENT&gt; | --event = EVENT][&lt;options&gt;]
</code></pre>
<h2>DESCRIPTION</h2>
<p> This command generates and displays a performance counter profile in real time.</p>
<h2>OPTIONS</h2>
<p> -a, --all-cpus</p>
<dl>
<dd> System-wide collection. (default)</dd></dl>
<p> -c &lt;count&gt;, --count=&lt;count&gt;</p>
<dl>
<dd> Event period to sample.</dd></dl>
<p> -C &lt;cpu-list&gt;, --cpu=&lt;cpu&gt;</p>
<dl>
<dd> Monitor only on the list of CPUs provided. Multiple CPUs can be provided as a comma-separated list with no space: 0,1. Ranges of CPUs are specified with -: 0-2. Default is to monitor all CPUS.</dd></dl>
<p> -d &lt;seconds&gt;, --delay=&lt;seconds&gt;</p>
<dl>
<dd> Number of seconds to delay between refreshes.</dd></dl>
<p> -e &lt;event&gt;, --event=&lt;event&gt;</p>
<dl>
<dd> Select the PMU event. Selection can be a symbolic event name (use <i>perf list</i> to list all events) or a raw PMU event (eventsel+umask) in the form of rNNN where NNN is a hexadecimal event descriptor.</dd></dl>
<p> -E &lt;entries&gt;, --entries=&lt;entries&gt;</p>
<dl>
<dd> Display this many functions.</dd></dl>
<p> -f &lt;count&gt;, --count-filter=&lt;count&gt;</p>
<dl>
<dd> Only display functions with more events than this.</dd></dl>
<p> --group</p>
<dl>
<dd> Put the counters into a counter group.</dd></dl>
<p> -F &lt;freq&gt;, --freq=&lt;freq&gt;</p>
<dl>
<dd> Profile at this frequency.</dd></dl>
<p> -i, --inherit</p>
<dl>
<dd> Child tasks do not inherit counters.</dd></dl>
<p> -k &lt;path&gt;, --vmlinux=&lt;path&gt;</p>
<dl>
<dd> Path to vmlinux. Required for annotation functionality.</dd></dl>
<p> -m &lt;pages&gt;, --mmap-pages=&lt;pages&gt;</p>
<dl>
<dd> Number of mmap data pages (must be a power of two) or size specification with appended unit character &#8211; B/K/M/G. The size is rounded up to have nearest pages power of two value.</dd></dl>
<p> -p &lt;pid&gt;, --pid=&lt;pid&gt;</p>
<dl>
<dd> Profile events on existing Process ID (comma separated list).</dd></dl>
<p> -t &lt;tid&gt;, --tid=&lt;tid&gt;</p>
<dl>
<dd> Profile events on existing thread ID (comma separated list).</dd></dl>
<p> -u, --uid=</p>
<dl>
<dd> Record events in threads owned by uid. Name or number.</dd></dl>
<p> -r &lt;priority&gt;, --realtime=&lt;priority&gt;</p>
<dl>
<dd> Collect data with this RT SCHED_FIFO priority.</dd></dl>
<p> --sym-annotate=&lt;symbol&gt;</p>
<dl>
<dd> Annotate this symbol.</dd></dl>
<p> -K, --hide_kernel_symbols</p>
<dl>
<dd> Hide kernel symbols.</dd></dl>
<p> -U, --hide_user_symbols</p>
<dl>
<dd> Hide user symbols.</dd></dl>
<p> --demangle-kernel</p>
<dl>
<dd> Demangle kernel symbols.</dd></dl>
<p> -D, --dump-symtab</p>
<dl>
<dd> Dump the symbol table used for profiling.</dd></dl>
<p> -v, --verbose</p>
<dl>
<dd> Be more verbose (show counter open errors, etc).</dd></dl>
<p> -z, --zero</p>
<dl>
<dd> Zero history across display updates.</dd></dl>
<p> -s, --sort</p>
<dl>
<dd> Sort by key(s): pid, comm, dso, symbol, parent, srcline, weight, local_weight, abort, in_tx, transaction, overhead, sample, period. Please see description of --sort in the perf-report man page.</dd></dl>
<p> --fields=</p>
<dl>
<dd> Specify output field &#8211; multiple keys can be specified in CSV format. Following fields are available: overhead, overhead_sys, overhead_us, overhead_children, sample and period. Also it can contain any sort key(s). </dd>
<dl>
<dd>
<pre>
By default, every sort keys not specified in --field will be appended
automatically.
</pre>
</dd></dl>
</dl>
<p> -n, --show-nr-samples</p>
<dl>
<dd> Show a column with the number of samples.</dd></dl>
<p> --show-total-period</p>
<dl>
<dd> Show a column with the sum of periods.</dd></dl>
<p> --dsos</p>
<dl>
<dd> Only consider symbols in these dsos. This option will affect the percentage of the overhead column. See --percentage for more info.</dd></dl>
<p> --comms</p>
<dl>
<dd> Only consider symbols in these comms. This option will affect the percentage of the overhead column. See --percentage for more info.</dd></dl>
<p> --symbols</p>
<dl>
<dd> Only consider these symbols. This option will affect the percentage of the overhead column. See --percentage for more info.</dd></dl>
<p> -M, --disassembler-style=</p>
<dl>
<dd> Set disassembler style for objdump.</dd></dl>
<p> --source</p>
<dl>
<dd> Interleave source code with assembly code. Enabled by default, disable with --no-source.</dd></dl>
<p> --asm-raw</p>
<dl>
<dd> Show raw instruction encoding of assembly instructions.</dd></dl>
<p> -g</p>
<dl>
<dd> Enables call-graph (stack chain/backtrace) recording.</dd></dl>
<p> --call-graph</p>
<dl>
<dd> Setup and enable call-graph (stack chain/backtrace) recording, implies -g.</dd></dl>
<p> --children</p>
<dl>
<dd> Accumulate callchain of children to parent entry so that then can show up in the output. The output will have a new &quot;Children&quot; column and will be sorted on the data. It requires -g/&#8211;call-graph option enabled.</dd></dl>
<p> --max-stack</p>
<dl>
<dd> Set the stack depth limit when parsing the callchain, anything beyond the specified depth will be ignored. This is a trade-off between information loss and faster processing especially for workloads that can have a very long callchain stack. </dd>
<dl>
<dd>
<pre>
Default: 127
</pre>
</dd></dl>
</dl>
<p> --ignore-callees=&lt;regex&gt;</p>
<dl>
<dd> Ignore callees of the function(s) matching the given regex. This has the effect of collecting the callers of each such function into one place in the call-graph tree.</dd></dl>
<p> --percent-limit</p>
<dl>
<dd> Do not show entries which have an overhead under that percent. (Default: 0).</dd></dl>
<p> --percentage</p>
<dl>
<dd> Determine how to display the overhead percentage of filtered entries. Filters can be applied by --comms, --dsos and/or --symbols options and Zoom operations on the TUI (thread, dso, etc). </dd>
<dl>
<dd>
<pre>
&quot;relative&quot; means it's relative to filtered entries only so that the
sum of shown entries will be always 100%. &quot;absolute&quot; means it retains
the original value before and after the filter is applied.
</pre>
</dd></dl>
</dl>
<p> -w, --column-widths=&lt;width[,width&#8230;]&gt;</p>
<dl>
<dd> Force each column width to the provided list, for large terminal readability. 0 means no limit (default behavior).</dd></dl>
<h2>INTERACTIVE PROMPTING KEYS</h2>
<p> [d]</p>
<dl>
<dd> Display refresh delay.</dd></dl>
<p> [e]</p>
<dl>
<dd> Number of entries to display.</dd></dl>
<p> [E]</p>
<dl>
<dd> Event to display when multiple counters are active.</dd></dl>
<p> [f]</p>
<dl>
<dd> Profile display filter (&gt;= hit count).</dd></dl>
<p> [F]</p>
<dl>
<dd> Annotation display filter (&gt;= % of total).</dd></dl>
<p> [s]</p>
<dl>
<dd> Annotate symbol.</dd></dl>
<p> [S]</p>
<dl>
<dd> Stop annotation, return to full profile display.</dd></dl>
<p> [z]</p>
<dl>
<dd> Toggle event count zeroing across display updates.</dd></dl>
<p> [qQ]</p>
<dl>
<dd> Quit.</dd></dl>
<p> Pressing any unmapped key displays a menu, and prompts for input.</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-perf-stat/">perf-stat</a></code>(1), <code><a href="/docs/linux/man/1-perf-list/">perf-list</a></code>(1), <code><a href="/docs/linux/man/1-perf-report/">perf-report</a></code>(1) </p>
