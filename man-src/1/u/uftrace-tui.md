---
title: "uftrace-tui(1)"
name: "uftrace-tui"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uftrace-tui/"
description: "uftrace-tui – (Interactive) Text-based User Interface"
---

<p>uftrace-tui – (Interactive) Text-based User Interface</p> <h2>SYNOPSIS</h2>
<pre><code>uftrace tui [options]</code></pre><h2>DESCRIPTION</h2>
<p>This command starts an interactive window on a terminal which can show same output of other commands like graph, report and info. Users can navigate the result easily with key presses. The command line options are used to limit the initial data loading.</p> <h2>TUI OPTIONS</h2>
<dl> 
<dt>-f <i>FIELD</i>, --output-fields=<i>FIELD</i></dt> 
<dd>Customize fields in the output. This option basically indicates graph fields. Possible values are total, self, addr, total-avg, total-max, total-min, self-avg, self-max and self-min. The default value is `total'. But if this option is used with –report option, this option indicates report fields. Possible values are total, total-avg, total-min, total-max, total-stdv, self, self-avg, self-min, self-max, self-stdv, call and size. The default value is `total,self,call'. Multiple fields can be set by using comma. If given field name starts with “+”, then it’ll be appended to the default fields. The special field `none' can be used (solely) to hide all fields. See uftrace-graph(1) or uftrace-report(1) for an explanation of fields. The stdv in total-stdv and self-stdv stands for relative standard deviation (RSD), it would only contain value if the function is invoked multiple times.</dd> 
<dt>-s <i>KEYS</i>[,<i>KEYS</i>,...], --sort=<i>KEYS</i>[,<i>KEYS</i>,...]</dt> 
<dd>Sort functions by given KEYS. Multiple KEYS can be given, separated by comma (,). Possible keys are total (time), total-avg, total-min, total-max, self (time), self-avg, self-min, self-max, call, func and size. This option must be used with –report option.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<dl> 
<dt>-F <i>FUNC</i>, --filter=<i>FUNC</i></dt> 
<dd>Set filter to trace selected functions and their children functions. This option can be used more than once. See uftrace-replay(1) for an explanation of filters.</dd> 
<dt>-N <i>FUNC</i>, --notrace=<i>FUNC</i></dt> 
<dd>Set filter not to trace selected functions and their children functions. This option can be used more than once. See uftrace-replay(1) for an explanation of filters.</dd> 
<dt>-C <i>FUNC</i>, --caller-filter=<i>FUNC</i></dt> 
<dd>Set filter to trace callers of selected functions only. This option can be used more than once. See uftrace-replay(1) for an explanation of filters.</dd> 
<dt>-T <i>TRG</i>, --trigger=<i>TRG</i></dt> 
<dd>Set trigger on selected functions. This option can be used more than once. See uftrace-replay(1) for an explanation of triggers.</dd> 
<dt>-D <i>DEPTH</i>, --depth <i>DEPTH</i></dt> 
<dd>Set trace limit in nesting level.</dd> 
<dt>-t <i>TIME</i>, --time-filter=<i>TIME</i></dt> 
<dd>Do not show functions which run under the time threshold. If some functions explicitly have the `trace' trigger applied, those are always traced regardless of execution time.</dd> 
<dt>-Z <i>SIZE</i>, --size-filter=<i>SIZE</i></dt> 
<dd>Do not show functions smaller than SIZE bytes.</dd> 
<dt>-L <i>LOCATION</i>, --loc-filter=<i>LOCATION</i></dt> 
<dd>Set filter to trace selected source locations. This option can be used more than once. See <i>FILTERS</i>.</dd> 
<dt>--no-libcall</dt> 
<dd>Do not show library calls.</dd> 
<dt>--no-event</dt> 
<dd>Do not show any events. Implies --no-sched.</dd> 
<dt>--no-sched</dt> 
<dd>Do not show schedule events.</dd> 
<dt>--no-sched-preempt</dt> 
<dd>Do not show preempt schedule events but show regular(sleeping) schedule events.</dd> 
<dt>--match=<i>TYPE</i></dt> 
<dd>Use pattern match using TYPE. Possible types are regex and glob. Default is regex.</dd> 
<dt>--with-syms=<i>DIR</i></dt> 
<dd>Read symbol data from the .sym files in <i>DIR</i> directory instead of the binary. This can be useful to deal with stripped binaries. The file name of the main binary should be the same when saved and used.</dd>
</dl> <h2>COMMON ANALYSIS OPTIONS</h2>
<dl> 
<dt>-H <i>FUNC</i>, --hide=<i>FUNC</i></dt> 
<dd>Set filter not to trace selected functions. It doesn’t affect their subtrees, but hides only the given functions. This option can be used more than once. See uftrace-replay(1) for an explanation of filters.</dd> 
<dt>--kernel-full</dt> 
<dd>Show all kernel functions called outside of user functions.</dd> 
<dt>--kernel-only</dt> 
<dd>Show kernel functions only without user functions.</dd> 
<dt>--event-full</dt> 
<dd>Show all (user) events outside of user functions.</dd> 
<dt>--tid=<i>TID</i>[,<i>TID</i>,...]</dt> 
<dd>Only print functions called by the given tasks. To see the list of tasks in the data file, you can use uftrace report --task or uftrace info. This option can also be used more than once.</dd> 
<dt>--demangle=<i>TYPE</i></dt> 
<dd>Use demangled C++ symbol names for filters, triggers, arguments and/or return values. Possible values are “full”, “simple” and “no”. Default is “simple” which ignores function arguments and template parameters.</dd> 
<dt>-r <i>RANGE</i>, --time-range=<i>RANGE</i></dt> 
<dd>Only show functions executed within the time RANGE. The RANGE can be &lt;start&gt;~&lt;stop&gt; (separated by “~”) and one of &lt;start&gt; and &lt;stop&gt; can be omitted. The &lt;start&gt; and &lt;stop&gt; are timestamp or elapsed time if they have &lt;time_unit&gt; postfix, for example `100us'. The timestamp or elapsed time can be shown with -f time or -f elapsed option respectively in uftrace replay(1).</dd>
</dl> <h2>OUTLINE</h2>
<p>If there’s only one session (the usual case) it’ll start with the graph mode to show a full (function) call graph of the session. Users can change to different mode by pressing some keys. The h key always is available for help.</p>
<p>The current line (marked with `&gt;' below) is displayed with inverted color and arrow keys are used to move the cursor to a different location.</p>
<dl> 
 
<dd> <pre> TOTAL TIME : FUNCTION
&gt;  7.548 us : (1) t-abc
   1.811 us :  ├─(1) __monstartup
            :  │
   1.266 us :  ├─(1) __cxa_atexit
            :  │
   4.471 us :  └─(1) main
   3.743 us :    (1) a
   3.194 us :    (1) b
   2.454 us :    (1) c
   1.000 us :    (1) getpid
 uftrace graph: session 2a22812ebbd06f40 (/tmp/uftrace/tests/t-abc)
    </pre> </dd>
</dl>
<p>If there’re more than one session, it’ll start with session selection mode. The graph mode is separated for each session but report mode is merged for the whole sessions.</p>
<dl> 
 
<dd> <pre> Key uftrace command
&gt; G  call Graph for session #1: t-forkexec
     call Graph for session #2: t-abc
  R  Report functions
  I  uftrace Info
  h  Help message
  q  quit
 session a27acff69aec5c9c:  exe image: /tmp/uftrace/tests/t-forkexec
    </pre> </dd>
</dl> <h2>KEYS</h2>
<p>Following keys can be used in the TUI window:</p>
<ul> <li>Up, Down: Move cursor up/down</li> <li>PageUp, PageDown: Move page up/down</li> <li>Home, End: Move to the first/last entry</li> <li>Enter: Fold/unfold graph or Select session</li> <li>G: Show full graph of the current session</li> <li>g: Show backtrace and call graph of the current function</li> <li>R: Show uftrace report</li> <li>r: Show uftrace report of the current function</li> <li>s: Sort by the next column (in report mode)</li> <li>I: Show uftrace info</li> <li>S: Show session list</li> <li>O: Open editor for current function</li> <li>c/e: Collapse/Expand direct children graph node</li> <li>C/E: Collapse/Expand all descendant graph node</li> <li>n/p: Move to next/prev sibling (in graph mode)</li> <li>u: Move up to parent (in graph mode)</li> <li>l: Move to the longest executed child (in graph mode)</li> <li>j/k: Move cursor up/down (like vi)</li> <li>z: Set current line to the center of screen</li> <li>/: Start search</li> <li>&lt;/P: Search previous match</li> <li>&gt;/N: Search next match</li> <li>v: Show debug message</li> <li>f: Customize fields in graph or report mode</li> <li>h/?: Show help window</li> <li>q: Quit</li>
</ul> <h2>SEE ALSO</h2>
<p>uftrace(1), uftrace-graph(1), uftrace-report(1), uftrace-info(1), uftrace-replay(1)</p> <h2>AUTHORS</h2>
<p>Namhyung Kim <a href="mailto:namhyung@gmail.com">namhyung@gmail.com</a>.</p>
