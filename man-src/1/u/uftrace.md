---
title: "uftrace(1)"
name: "uftrace"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uftrace/"
description: "uftrace – Function graph tracer for userspace"
---

<p>uftrace – Function graph tracer for userspace</p> <h2>SYNOPSIS</h2>
<pre><code>uftrace [record|replay|live|report|info|dump|recv|graph|script|tui] [options] COMMAND [command-options]</code></pre><h2>DESCRIPTION</h2>
<p>The uftrace tool is a function tracer that traces the execution of given COMMAND at the function level. COMMAND should be a C or C++ executable built with compiler instrumentation (-pg or -finstrument-functions). COMMAND needs to have an ELF symbol table (i.e. not be <a href="/docs/linux/man/1-strip/">strip</a>(1)-ed) in order for the names of traced functions to be available.</p>
<p>The uftrace command consists of a number of sub-commands, in the manner of <a href="/docs/linux/man/1-git/">git</a>(1) or <a href="/docs/linux/man/1-perf/">perf</a>(1). Below is a short description of each sub-command. For more detailed information, see the respective manual pages. The options in this page can be given to any sub-command also.</p>
<p>For convenience, if no sub-command is given, uftrace acts as though the live sub-command was specified, which runs the record and replay sub-commands in turn. See uftrace-live(1) for options belonging to the live sub-command. For more detailed analysis, it is better to use uftrace-record(1) to save trace data, and then analyze it with other uftrace commands like uftrace-replay(1), uftrace-report(1), uftrace-info(1), uftrace-dump(1), uftrace-script(1) or uftrace-tui(1).</p> <h2>SUB-COMMANDS</h2>
<dl> 
<dt>record</dt> 
<dd>Run a given command and save trace data in a data file or directory.</dd> 
<dt>replay</dt> 
<dd>Print recorded function trace data with time durations.</dd> 
<dt>live</dt> 
<dd>Do live tracing. Print function trace of the given command.</dd> 
<dt>report</dt> 
<dd>Print various statistics and summary of the recorded trace data.</dd> 
<dt>info</dt> 
<dd>Print side-band information like OS version, CPU info, command line and so on.</dd> 
<dt>dump</dt> 
<dd>Print raw tracing data in the data files.</dd> 
<dt>recv</dt> 
<dd>Save tracing data sent to network</dd> 
<dt>graph</dt> 
<dd>Print function call graph</dd> 
<dt>script</dt> 
<dd>Run a script for recorded function trace</dd> 
<dt>tui</dt> 
<dd>Show text user interface for graph and report</dd>
</dl> <h2>COMMON OPTIONS</h2>
<p>These are the common options supported by all uftrace subcommands:</p>
<dl> 
<dt>-h, --help</dt> 
<dd>Print help message and list of options with description</dd> 
<dt>--usage</dt> 
<dd>Print usage string</dd> 
<dt>-V, --version</dt> 
<dd>Print program version</dd> 
<dt>-v, --verbose</dt> 
<dd>Print verbose messages. This option increases a debug level and can be used at most 3 times.</dd> 
<dt>--debug</dt> 
<dd>Print debug messages. This option is same as -v/--verbose and is provided only for backward compatibility.</dd> 
<dt>--debug-domain=<i>DOMAIN</i>[,<i>DOMAIN</i>, ...]</dt> 
<dd>Limit the printing of debug messages to those belonging to one of the DOMAINs specified. Available domains are: uftrace, symbol, demangle, filter, fstack, session, kernel, mcount, dynamic, event, script and dwarf. The domains can have an their own debug level optionally (preceded by a colon). For example, -v --debug-domain=filter:2 will apply debug level of 2 to the “filter” domain and apply debug level of 1 to others.</dd> 
<dt>-d <i>DATA</i>, --data=<i>DATA</i></dt> 
<dd>Specify name of trace data (directory). Default is uftrace.data.</dd> 
<dt>--logfile=<i>FILE</i></dt> 
<dd>Save warning and debug messages into this file instead of stderr.</dd> 
<dt>--color=<i>VAL</i></dt> 
<dd>Enable or disable color on the output. Possible values are “yes”(= “true” | “1” | “on” ), “no”(= “false” | “0” | “off” ) and “auto”. The “auto” value is default and turns on coloring if stdout is a terminal.</dd> 
<dt>--no-pager</dt> 
<dd>Do not use a pager.</dd> 
<dt>--opt-file=<i>FILE</i></dt> 
<dd>Read command-line options from the FILE.</dd>
</dl> <h2>SUBCOMMAND-SPECIFIC OPTIONS</h2>
<p>These options are listed here for completeness, but are only effective with specific subcommands.</p>
<p>Please see the uftrace-&lt;<i>subcommand</i>&gt; manual pages for more information: The manual for <i>uftrace-live</i>(1) is special: The subcommand live does record and replay internally. Thus, it describes most regular option in detail.</p>
<dl> 
<dt>--avg-self</dt> 
<dd>Show average/min/max of self function time</dd> 
<dt>--avg-total</dt> 
<dd>Show average/min/max of total function time</dd> 
<dt>-a, --auto-args</dt> 
<dd>Show arguments and return value of known functions</dd> 
<dt>-A, --argument=<i>FUNC</i>@arg[,arg,...]</dt> 
<dd>Show function arguments</dd> 
<dt>-b, --buffer=<i>SIZE</i></dt> 
<dd>Size of tracing buffer (default: 128K)</dd> 
<dt>--chrome</dt> 
<dd>Dump recorded data in chrome trace format</dd> 
<dt>--clock</dt> 
<dd>Set clock source for timestamp (default: mono)</dd> 
<dt>--column-offset=<i>DEPTH</i></dt> 
<dd>Offset of each column (default: 8)</dd> 
<dt>--column-view</dt> 
<dd>Print tasks in separate columns</dd> 
<dt>-C, --caller-filter=<i>FUNC</i></dt> 
<dd>Only trace callers of those FUNCs</dd> 
<dt>--demangle=<i>TYPE</i></dt> 
<dd>C++ symbol demangling: full, simple, no (default: simple)</dd> 
<dt>--diff=<i>DATA</i></dt> 
<dd>Report differences</dd> 
<dt>--diff-policy=<i>POLICY</i></dt> 
<dd>Control diff report policy (default: `abs,compact,no-percent')</dd> 
<dt>--disable</dt> 
<dd>Start with tracing disabled</dd> 
<dt>-D, --depth=<i>DEPTH</i></dt> 
<dd>Trace functions within <i>DEPTH</i></dd> 
<dt>-e, --estimate-return</dt> 
<dd>Use only entry record type for safety</dd> 
<dt>--event-full</dt> 
<dd>Show all events outside of function</dd> 
<dt>-E, --Event=<i>EVENT</i></dt> 
<dd>Enable <i>EVENT</i> to save more information</dd> 
<dt>--flame-graph</dt> 
<dd>Dump recorded data in FlameGraph format</dd> 
<dt>--flat</dt> 
<dd>Use flat output format</dd> 
<dt>--force</dt> 
<dd>Trace even if executable is not instrumented</dd> 
<dt>--format=<i>FORMAT</i></dt> 
<dd>Use <i>FORMAT</i> for output: normal, html (default: normal)</dd> 
<dt>-f, --output-fields=<i>FIELD</i></dt> 
<dd>Show FIELDs in the replay or graph output</dd> 
<dt>-F, --filter=<i>FUNC</i></dt> 
<dd>Only trace those FUNCs</dd> 
<dt>-g, --agent</dt> 
<dd>Start an agent in mcount to listen to commands</dd> 
<dt>--graphviz</dt> 
<dd>Dump recorded data in <i>DOT</i> format</dd> 
<dt>-H, --hide=<i>FUNC</i></dt> 
<dd>Hide FUNCs from trace</dd> 
<dt>--host=<i>HOST</i></dt> 
<dd>Send trace data to <i>HOST</i> instead of write to file</dd> 
<dt>-k, --kernel</dt> 
<dd>Trace kernel functions also (if supported)</dd> 
<dt>--keep-pid</dt> 
<dd>Keep same pid during execution of traced program</dd> 
<dt>--kernel-buffer=<i>SIZE</i></dt> 
<dd>Size of kernel tracing buffer (default: 1408K)</dd> 
<dt>--kernel-full</dt> 
<dd>Show kernel functions outside of user</dd> 
<dt>--kernel-only</dt> 
<dd>Dump kernel data only</dd> 
<dt>--kernel-skip-out</dt> 
<dd>Skip kernel functions outside of user (deprecated)</dd> 
<dt>-K, --kernel-depth=<i>DEPTH</i></dt> 
<dd>Trace kernel functions within <i>DEPTH</i></dd> 
<dt>--libmcount-single</dt> 
<dd>Use single thread version of libmcount</dd> 
<dt>--list-event</dt> 
<dd>List available events</dd> 
<dt>--logfile=<i>FILE</i></dt> 
<dd>Save warning and debug messages into this file instead of stderr.</dd> 
<dt>-l, --nest-libcall</dt> 
<dd>Show nested library calls</dd> 
<dt>--libname</dt> 
<dd>Show libname name with symbol name</dd> 
<dt>--libmcount-path=<i>PATH</i></dt> 
<dd>Load libmcount libraries from this <i>PATH</i></dd> 
<dt>--match=<i>TYPE</i></dt> 
<dd>Support pattern match: regex, glob (default: regex)</dd> 
<dt>--max-stack=<i>DEPTH</i></dt> 
<dd>Set max stack depth to <i>DEPTH</i> (default: 65535)</dd> 
<dt>--no-args</dt> 
<dd>Do not show arguments and return value</dd> 
<dt>--no-comment</dt> 
<dd>Don’t show comments of returned functions</dd> 
<dt>--no-event</dt> 
<dd>Disable (default) events</dd> 
<dt>--no-sched</dt> 
<dd>Disable schedule events</dd> 
<dt>--no-sched-preempt</dt> 
<dd>Hide pre-emptive schedule event but show regular(sleeping) schedule event</dd> 
<dt>--no-libcall</dt> 
<dd>Don’t trace library function calls</dd> 
<dt>--no-merge</dt> 
<dd>Don’t merge leaf functions</dd> 
<dt>--no-pltbind</dt> 
<dd>Do not bind dynamic symbols (<i>LD_BIND_NOT</i>)</dd> 
<dt>--no-randomize-addr</dt> 
<dd>Disable <i>ASLR</i> (Address Space Layout Randomization)</dd> 
<dt>--nop</dt> 
<dd>No operation (for performance test)</dd> 
<dt>--num-thread=<i>NUM</i></dt> 
<dd>Create <i>NUM</i> recorder threads</dd> 
<dt>-N, --notrace=<i>FUNC</i></dt> 
<dd>Don’t trace those FUNCs</dd> 
<dt>-p, --pid=<i>PID</i></dt> 
<dd>Connect to the <i>PID</i> of an interactive mcount instance</dd> 
<dt>--port=<i>PORT</i></dt> 
<dd>Use <i>PORT</i> for network connection (default: 8090)</dd> 
<dt>-P, --patch=<i>FUNC</i></dt> 
<dd>Apply dynamic patching for FUNCs</dd> 
<dt>--record</dt> 
<dd>Record a new trace before running given script</dd> 
<dt>--report</dt> 
<dd>Show a live report before replay</dd> 
<dt>--rt-prio=<i>PRIO</i></dt> 
<dd>Record with real-time (<i>FIFO</i>) priority</dd> 
<dt>-r, --time-range=<i>TIME</i>~<i>TIME</i></dt> 
<dd>Show output within the <i>TIME</i> (timestamp or elapsed time) range only</dd> 
<dt>--run-cmd=<i>CMDLINE</i></dt> 
<dd>Command line that want to execute after tracing data received</dd> 
<dt>-R, --retval=<i>FUNC</i>[@retspec]</dt> 
<dd>Show function return values for <i>FUNC</i>, optionally with given uftrace retspec</dd> 
<dt>--sample-time=<i>TIME</i></dt> 
<dd>Show flame graph with this sampling time</dd> 
<dt>--signal=<i>SIGNAL</i>@act[,act,...]</dt> 
<dd>Trigger the given actions when the given <i>SIGNAL</i> is received</dd> 
<dt>--sort-column=<i>INDEX</i></dt> 
<dd>Sort diff report on column <i>INDEX</i> (default: 2)</dd> 
<dt>--srcline</dt> 
<dd>Enable recording source line info</dd> 
<dt>--symbols</dt> 
<dd>Print symbol table instead of the recorded tracing info</dd> 
<dt>-s, --sort=<i>KEY</i>[,<i>KEY</i>,...]</dt> 
<dd>Sort reported functions by KEYs (default: 2)</dd> 
<dt>-S, --script=<i>SCRIPT</i></dt> 
<dd>Run a given <i>SCRIPT</i> in function entry and exit</dd> 
<dt>-t, --time-filter=<i>TIME</i></dt> 
<dd>Hide small functions run less than the <i>TIME</i></dd> 
<dt>--task</dt> 
<dd>Print task relationship in a tree form instead of the tracing info.</dd> 
<dt>--task-newline</dt> 
<dd>Interleave a newline when task is changed</dd> 
<dt>--tid=<i>TID</i>[,<i>TID</i>,...]</dt> 
<dd>Only replay those tasks</dd> 
<dt>--time</dt> 
<dd>Print time information</dd> 
<dt>-T, --trigger=<i>FUNC</i>@act[,act,...]</dt> 
<dd>Trigger action on those FUNCs</dd> 
<dt>-U, --unpatch=<i>FUNC</i></dt> 
<dd>Don’t apply dynamic patching for FUNCs</dd> 
<dt>--with-syms=<i>DIR</i></dt> 
<dd>Use symbol files in the <i>DIR</i></dd> 
<dt>-W, --watch=<i>POINT</i></dt> 
<dd>Watch and report <i>POINT</i> if it’s changed</dd> 
<dt>-Z, --size-filter=<i>SIZE</i></dt> 
<dd>Apply dynamic patching for functions bigger than <i>SIZE</i></dd>
</dl>
<p>For more detail about these command-specific options, please see the more specific manual pages listed below.</p> <h2>SEE ALSO</h2>
<p>uftrace-live(1), uftrace-record(1), uftrace-replay(1), uftrace-report(1), uftrace-info(1), uftrace-dump(1), uftrace-recv(1), uftrace-graph(1), uftrace-script(1), uftrace-tui(1)</p> <h2>AUTHORS</h2>
<p>Namhyung Kim <a href="mailto:namhyung@gmail.com">namhyung@gmail.com</a>.</p>
