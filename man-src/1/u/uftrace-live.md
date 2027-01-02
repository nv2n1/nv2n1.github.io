---
title: "uftrace-live(1)"
name: "uftrace-live"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uftrace-live/"
description: "uftrace-live – Trace functions in a command during live execution"
---

<p>uftrace-live – Trace functions in a command during live execution</p> <h2>SYNOPSIS</h2>
<pre><code>uftrace [live] [options] COMMAND [command-options]</code></pre><h2>DESCRIPTION</h2>
<p>This command runs COMMAND and prints its functions with time and thread info. This is basically the same as running the uftrace record and uftrace replay commands in turn, but it does not save a data file. This command accepts most options that are accepted by the record or replay commands.</p> <h2>COMMON OPTIONS</h2>
<dl> 
<dt>-F <i>FUNC</i>, --filter=<i>FUNC</i></dt> 
<dd>Set filter to trace selected functions and their children functions. This option can be used more than once. See <i>FILTERS</i>.</dd> 
<dt>-N <i>FUNC</i>, --notrace=<i>FUNC</i></dt> 
<dd>Set filter not to trace selected functions and their children functions. This option can be used more than once. See <i>FILTERS</i>.</dd> 
<dt>-C <i>FUNC</i>, --caller-filter=<i>FUNC</i></dt> 
<dd>Set filter to trace callers of selected functions only. This option can be used more than once. See <i>FILTERS</i>.</dd> 
<dt>-T <i>TRG</i>, --trigger=<i>TRG</i></dt> 
<dd>Set trigger on selected functions. This option can be used more than once. See <i>TRIGGERS</i>.</dd> 
<dt>-D <i>DEPTH</i>, --depth=<i>DEPTH</i></dt> 
<dd>Set global trace limit in nesting level. See <i>FILTERS</i>.</dd> 
<dt>-t <i>TIME</i>, --time-filter=<i>TIME</i></dt> 
<dd>Do not show functions which run under the time threshold. If some functions explicitly have the `trace' trigger applied, those are always traced regardless of execution time. See <i>FILTERS</i>.</dd> 
<dt>-Z <i>SIZE</i>, --size-filter=<i>SIZE</i></dt> 
<dd>Do not show functions smaller than SIZE bytes. See <i>FILTERS</i>.</dd> 
<dt>-L <i>LOCATION</i>, --loc-filter=<i>LOCATION</i></dt> 
<dd>Set filter to trace selected source locations. This option can be used more than once. Applies to replay command, not record. See <i>FILTERS</i>.</dd> 
<dt>--no-libcall</dt> 
<dd>Do not record library function invocations. Library calls are normally traced by hooking calls to the resolver function of dynamic linker in the PLT. One can disable it with this option.</dd> 
<dt>--no-event</dt> 
<dd>Disable event recording which is used by default. Note that explicit event tracing by --event option is not affected by this. Implies --no-sched.</dd> 
<dt>--no-sched</dt> 
<dd>Disable schedule event recording which is used by default.</dd> 
<dt>--match=<i>TYPE</i></dt> 
<dd>Use pattern match using TYPE. Possible types are regex and glob. Default is regex.</dd> 
<dt>--disable</dt> 
<dd>DEPRECATED. Use --trace=off instead.</dd> 
<dt>--trace=<i>STATE</i></dt> 
<dd>Set uftrace tracing STATE. Possible states are on and off. Default is on. This is only meaningful when used with a trace_on trigger or with the agent</dd> 
<dt>--with-syms=<i>DIR</i></dt> 
<dd>Read symbol data from the .sym files in <i>DIR</i> directory instead of the binary. This can be useful to deal with stripped binaries. The file name of the main binary should be the same when saved and used.</dd>
</dl> <h2>LIVE OPTIONS</h2>
<dl> 
<dt>--list-event</dt> 
<dd>Show available events in the process.</dd> 
<dt>--report</dt> 
<dd>Show live-report before replay.</dd> 
<dt>--record</dt> 
<dd>Do not discard the recorded data.</dd> 
<dt>-p <i>PID</i>, --pid=<i>PID</i></dt> 
<dd>Switch to client mode. Forward the supported tracing options to a running target with given PID. See <i>AGENT</i>.</dd>
</dl> <h2>RECORD OPTIONS</h2>
<dl> 
<dt>-A <i>SPEC</i>, --argument=<i>SPEC</i></dt> 
<dd>Record function arguments. This option can be used more than once. See <i>ARGUMENTS</i>.</dd> 
<dt>-R <i>SPEC</i>, --retval=<i>SPEC</i></dt> 
<dd>Record function return values. This option can be used more than once. See <i>ARGUMENTS</i>.</dd> 
<dt>-P <i>FUNC</i>, --patch=<i>FUNC</i></dt> 
<dd>Patch FUNC dynamically. This is only applicable binaries built by gcc with -pg -mfentry -mnop-mcount or clang with -fxray-instrument. This option can be used more than once. See <i>DYNAMIC TRACING</i>.</dd> 
<dt>-U <i>FUNC</i>, --unpatch=<i>FUNC</i></dt> 
<dd>Do not apply dynamic patching for FUNC. This option can be used more than once. See <i>DYNAMIC TRACING</i>.</dd> 
<dt>-E <i>EVENT</i>, --event=<i>EVENT</i></dt> 
<dd>Enable event tracing. The event should be available on the system.</dd> 
<dt>-S <i>SCRIPT_PATH</i>, --script=<i>SCRIPT_PATH</i></dt> 
<dd>Run a given script to do additional work at the entry and exit of function during target program execution. The type of script is detected by the postfix such as `.py' for python. See <i>SCRIPT EXECUTION</i>.</dd> 
<dt>-W, --watch=<i>POINT</i></dt> 
<dd>Add watch point to display POINT if the value is changed. See <i>WATCH POINT</i>.</dd> 
<dt>-a, --auto-args</dt> 
<dd>Automatically record arguments and return values of known functions. These are usually functions in standard (C language or system) libraries but if debug info is available it includes functions in the user program.</dd> 
<dt>-l, --nest-libcall</dt> 
<dd>Trace function calls between libraries. By default, uftrace only record library call from the main executable. Implies --force.</dd> 
<dt>-k, --kernel</dt> 
<dd>Trace kernel functions as well as user functions. Only kernel entry/exit functions will be traced by default. Use the --kernel-depth option to override this.</dd> 
<dt>-K <i>DEPTH</i>, --kernel-depth=<i>DEPTH</i></dt> 
<dd>Set kernel max function depth separately. Implies --kernel.</dd> 
<dt>--clock=<i>CLOCK</i></dt> 
<dd>Set clock source for timestamp recording. <i>CLOCK</i> can be one of `mono', `mono_raw', or `boot'. Default is `mono'.</dd> 
<dt>--signal=<i>TRG</i></dt> 
<dd>Set trigger on selected signals rather than functions. But there are restrictions so only a few of trigger actions are support for signals. The available actions are: trace_on, trace_off, finish. This option can be used more than once. See <i>TRIGGERS</i>.</dd> 
<dt>--nop</dt> 
<dd>Do not record and replay any functions. This is a no-op and only meaningful for performance comparisons.</dd> 
<dt>--force</dt> 
<dd>Allow running uftrace even if some problems occur. When uftrace record finds no mcount symbol (which is generated by compiler) in the executable, it quits with an error message since uftrace can not trace the program. However, it is possible that the user is only interested in functions within a dynamically-linked library, in which case this option can be used to cause uftrace to run the program regardless. Also, the -A/--argument and -R/--retval options work only for binaries built with -pg, so uftrace will normally exit when it tries to run binaries built without that option. This option ignores the warning and goes on tracing without the argument and/or return value.</dd> 
<dt>--time</dt> 
<dd>Print running time of children in <a href="/docs/linux/man/1-time/">time</a>(1)-style.</dd> 
<dt>-e, --estimate-return</dt> 
<dd>Record only ENTRY data for each function. This option is useful when the target program deals with stack in some way. Normally uftrace modifies task’s execution stack frame to hook return from the function. However sometimes it makes troubles and it’s hard to handle all the cases properly. This option tells uftrace not to hook return address in order to prevent those problems. The return time is estimated as a half of execution time of two consecutive functions.</dd>
</dl> <h2>RECORD CONFIG OPTIONS</h2>
<dl> 
<dt>--libmcount-path=<i>PATH</i></dt> 
<dd>Load libmcount libraries from this path. This is mostly for testing purposes.</dd> 
<dt>-b <i>SIZE</i>, --buffer=<i>SIZE</i></dt> 
<dd>Size of internal buffer in which trace data will be saved. Default size is 128k.</dd> 
<dt>--kernel-buffer=<i>SIZE</i></dt> 
<dd>Set kernel tracing buffer size. The default value (in the kernel) is 1408k.</dd> 
<dt>--no-pltbind</dt> 
<dd>Do not bind dynamic symbol address. This option uses the LD_BIND_NOT environment variable to trace library function calls which might be missing due to concurrent (first) accesses. It is not meaningful to use this option with the --no-libcall option.</dd> 
<dt>--max-stack=<i>DEPTH</i></dt> 
<dd>Set the max function stack depth for tracing. Default is 1024.</dd> 
<dt>--num-thread=<i>NUM</i></dt> 
<dd>Use NUM threads to record trace data. Default is 1/4 of online CPUs (but when full kernel tracing is enabled, it will use the full number of CPUs).</dd> 
<dt>--libmcount-single</dt> 
<dd>Use single thread version of libmcount for faster recording. This is ignored if the target program links with the pthread library.</dd> 
<dt>--rt-prio=<i>PRIO</i></dt> 
<dd>Boost priority of recording threads to real-time (FIFO) with priority of <i>PRIO</i>. This is particularly useful for high-volume data such as full kernel tracing.</dd> 
<dt>--keep-pid</dt> 
<dd>Retain same pid for traced program. For some daemon processes, it is important to have same pid when forked. Running under uftrace normally changes pid as it calls fork() again internally. Note that it might corrupt terminal setting so it’d be better using it with --no-pager option.</dd> 
<dt>--no-randomize-addr</dt> 
<dd>Disable ASLR (Address Space Layout Randomization). It makes the target process fix its address space layout.</dd> 
<dt>-g, --agent</dt> 
<dd>Spawn an agent thread in the target. At runtime, the agent receives external commands and can change supported tracing options. See <i>AGENT</i>.</dd>
</dl> <h2>REPLAY OPTIONS</h2>
<dl> 
<dt>-f <i>FIELD</i>, --output-fields=<i>FIELD</i></dt> 
<dd>Customize field in the output. Possible values are: duration, tid, addr, time, delta, elapsed, task and module. Multiple fields can be set by using comma. Special field of `none' can be used (solely) to hide all fields. Default is `duration,tid'. See <i>FIELDS</i>.</dd> 
<dt>--flat</dt> 
<dd>Print flat format rather than C-like format. This is usually for debugging and testing purpose.</dd> 
<dt>--column-view</dt> 
<dd>Show each task in separate column. This makes easy to distinguish functions in different tasks.</dd> 
<dt>--column-offset=<i>DEPTH</i></dt> 
<dd>When --column-view option is used, this option specifies the amount of offset between each task. Default is 8.</dd> 
<dt>--task-newline</dt> 
<dd>Interleave a new line when task is changed. This makes easy to distinguish functions in different tasks.</dd> 
<dt>--no-comment</dt> 
<dd>Do not show comments of returned functions.</dd> 
<dt>--libname</dt> 
<dd>Show library name along with function name.</dd> 
<dt>--srcline</dt> 
<dd>Show source location of each function if available.</dd> 
<dt>--format=<i>TYPE</i></dt> 
<dd>Show format style output. Currently, normal and html styles are supported.</dd> 
<dt>--no-args</dt> 
<dd>Do not show function arguments and return value.</dd>
</dl> <h2>COMMON ANALYSIS OPTIONS</h2>
<dl> 
<dt>-H <i>FUNC</i>, --hide=<i>FUNC</i></dt> 
<dd>Set filter not to trace selected functions. It doesn’t affect their subtrees, but hides only the given functions. This option can be used more than once. See <i>FILTERS</i>.</dd> 
<dt>--kernel-full</dt> 
<dd>Show all kernel functions called outside of user functions.</dd> 
<dt>--kernel-only</dt> 
<dd>Show kernel functions only without user functions.</dd> 
<dt>--event-full</dt> 
<dd>Show all (user) events outside of user functions.</dd> 
<dt>--demangle=<i>TYPE</i></dt> 
<dd>Demangle C++ symbol names. Possible values are “full”, “simple” and “no”. Default is “simple” which ignores function arguments and template parameters.</dd> 
<dt>-r <i>RANGE</i>, --time-range=<i>RANGE</i></dt> 
<dd>Only show functions executed within the time RANGE. The RANGE can be &lt;start&gt;~&lt;stop&gt; (separated by “~”) and one of &lt;start&gt; and &lt;stop&gt; can be omitted. The &lt;start&gt; and &lt;stop&gt; are timestamp or elapsed time if they have &lt;time_unit&gt; postfix, for example `100us'. However, it is highly recommended to use only elapsed time because there is no way to know the timestamp before actually running the program. The timestamp or elapsed time can be shown with -f time or -f elapsed option respectively.</dd>
</dl> <h2>FILTERS</h2>
<p>The uftrace tool supports filtering out uninteresting functions. Filtering is highly recommended since it helps users focus on the interesting functions and reduces the data size. When uftrace is called, it receives two types of function filter; an opt-in filter with -F/--filter and an opt-out filter with -N/--notrace.</p>
<p>These filters can be applied either at record time or replay time. For record time, they can be added and removed at runtime from the client, see <i>AGENT</i>. Removing filters is achieved by specifying the @clear suffix for the -F / --filter or -N / --notrace options.</p>
<p>The first type of filter is opt-in. By default, it doesn’t trace anything. But when one of the specified functions is executed, tracing is started. When the function returns, tracing is stopped again.</p>
<p>For example, consider a simple program which calls a(), b() and c() in turn.</p>
<dl> 
 
<dd> <pre>$ cat abc.c
void c(void) {
    /* do nothing */
}
void b(void) {
    c();
}
void a(void) {
    b();
}
int main(void) {
    a();
    return 0;
}
$ gcc -pg -o abc abc.c
    </pre> </dd>
</dl>
<p>Normally uftrace will trace all the functions from main() to c().</p>
<dl> 
 
<dd> <pre>$ uftrace live ./abc
# DURATION    TID     FUNCTION
 138.494 us [ 1234] | __cxa_atexit();
            [ 1234] | main() {
            [ 1234] |   a() {
            [ 1234] |     b() {
   3.880 us [ 1234] |       c();
   5.475 us [ 1234] |     } /* b */
   6.448 us [ 1234] |   } /* a */
   8.631 us [ 1234] | } /* main */
    </pre> </dd>
</dl>
<p>In the above example, the command name live is explicitly used, but it can be omitted because uftrace uses live command by default. So the above command can be reused as uftrace ./abc in short.</p>
<p>But when the -F b filter option is used, it will not trace main() or a() but only b() and c().</p>
<dl> 
 
<dd> <pre>$ uftrace -F b ./abc
# DURATION    TID     FUNCTION
            [ 1234] | b() {
   3.880 us [ 1234] |   c();
   5.475 us [ 1234] | } /* b */
    </pre> </dd>
</dl>
<p>The second type of filter is opt-out. By default, everything is traced, but when one of the specified functions is executed, tracing stops. When the excluded function returns, tracing is started again.</p>
<p>In the above example, you can omit the function b() and all calls it makes with the -N option.</p>
<dl> 
 
<dd> <pre>$ uftrace -N b ./abc
# DURATION    TID     FUNCTION
 138.494 us [ 1234] | __cxa_atexit();
            [ 1234] | main() {
   6.448 us [ 1234] |   a();
   8.631 us [ 1234] | } /* main */
    </pre> </dd>
</dl>
<p>You can set a condition for these filters using the value of argument. Currently it assumes the argument has an integer value and does the comparison for integers. The “@if:” suffix should be added after the function name with the comparison expressions.</p>
<dl> 
 
<dd> <pre>$ uftrace -F main@if:arg1==1  ./abc
# DURATION    TID     FUNCTION
            [ 1234] | main() {
            [ 1234] |   a() {
            [ 1234] |     b() {
   3.880 us [ 1234] |       c();
   5.475 us [ 1234] |     } /* b */
   6.448 us [ 1234] |   } /* a */
   8.631 us [ 1234] | } /* main */
    </pre> </dd>
</dl>
<p>It worked because the value of the first argument of `main' function was 1. If you change the condition, it won’t enable the filter.</p>
<dl> 
 
<dd> <pre>$ uftrace -F main@if:arg1==2  ./abc
WARN: cannot open record data: /tmp/uftrace-live-DEFJzZ: No data available
    </pre> </dd>
</dl>
<p>Of course, it only works the function has arguments.</p>
<p>You can hide the function b() only without affecting the calls it makes in its subtree functions with -H option.</p>
<dl> 
 
<dd> <pre>$ uftrace -H b ./abc
# DURATION    TID     FUNCTION
 138.494 us [ 1234] | __cxa_atexit();
            [ 1234] | main() {
            [ 1234] |   a() {
   3.880 us [ 1234] |     c();
   6.448 us [ 1234] |   } /* a */
   8.631 us [ 1234] | } /* main */
    </pre> </dd>
</dl>
<p>The above -H option is especially useful when hiding std namespace functions in C++ programs by using -H ^std:: option setting.</p>
<p>If users only care about specific functions and want to know how they are called, one can use the caller filter. It makes the function as leaf and records the parent functions to the function.</p>
<dl> 
 
<dd> <pre>$ uftrace -C b ./abc
# DURATION    TID     FUNCTION
            [ 1234] | main() {
            [ 1234] |   a() {
   5.475 us [ 1234] |     b();
   6.448 us [ 1234] |   } /* a */
   8.631 us [ 1234] | } /* main */
    </pre> </dd>
</dl>
<p>In the above example, functions not in the calling path were not shown. Also the function `c' - which is a child of the function `b' - is also hidden.</p>
<p>Caller filters can be added and removed from the client at runtime, using the @clear suffix for the -C / --caller-filter option.</p>
<p>In addition, you can limit the nesting level of functions with the -D option.</p>
<dl> 
 
<dd> <pre>$ uftrace -D 3 ./abc
# DURATION    TID     FUNCTION
 138.494 us [ 1234] | __cxa_atexit();
            [ 1234] | main() {
            [ 1234] |   a() {
   5.475 us [ 1234] |     b();
   6.448 us [ 1234] |   } /* a */
   8.631 us [ 1234] | } /* main */
    </pre> </dd>
</dl>
<p>In the above example, uftrace only prints functions up to a depth of 3, so leaf function c() was omitted. Note that the -D option works with -F.</p>
<p>Sometimes, it’s useful to see long-running functions only. This is good because there are usually many tiny functions that are not interesting. The -t/--time-filter option implements the time-based filter that only records functions which run longer than the given threshold. In the above example, the user might want to see functions running more than 5 micro-seconds like below:</p>
<dl> 
 
<dd> <pre>$ uftrace -t 5us ./abc
# DURATION    TID     FUNCTION
 138.494 us [ 1234] | __cxa_atexit();
            [ 1234] | main() {
            [ 1234] |   a() {
   5.475 us [ 1234] |     b();
   6.448 us [ 1234] |   } /* a */
   8.631 us [ 1234] | } /* main */
    </pre> </dd>
</dl>
<p>In addition, you can set filter to record selected source locations with -L option.</p>
<dl> 
 
<dd> <pre>$ uftrace -L s-libmain.c --srcline  t-lib
# DURATION     TID     FUNCTION [SOURCE]
            [  5043] | main() { /* /home/uftrace/tests/s-libmain.c:16 */
   6.998 us [  5043] |   foo(); /* /home/uftrace/tests/s-libmain.c:11 */
   9.393 us [  5043] | } /* main */
    </pre> </dd>
</dl>
<p>You can set filter with the @hide suffix not to record selected source locations.</p>
<dl> 
 
<dd> <pre>$ uftrace -L s-libmain.c@hide --srcline  t-lib
# DURATION     TID     FUNCTION [SOURCE]
            [ 14688] | lib_a() { /* /home/uftrace/tests/s-lib.c:10 */
            [ 14688] |   lib_b() { /* /home/uftrace/tests/s-lib.c:15 */
   1.505 us [ 14688] |     lib_c(); /* /home/uftrace/tests/s-lib.c:20 */
   2.816 us [ 14688] |   } /* lib_b */
   3.181 us [ 14688] | } /* lib_a */
    </pre> </dd>
</dl>
<p>The -Z/--size-filter option is to filter functions that has small sizes. It reads ELF symbols size and compare it with the given value. The PLT functions may have no symbol size in the ELF format, in that case the PLT entry size will be used as the size of the function.</p>
<dl> 
 
<dd> <pre>$ uftrace -Z 100  t-arg
# DURATION     TID     FUNCTION
            [162500] | main() {
  12.486 us [162500] |   foo();
   0.505 us [162500] |   many();
            [162500] |   pass() {
   0.283 us [162500] |     check();
   1.449 us [162500] |   } /* pass */
  18.478 us [162500] | } /* main */
    </pre> </dd>
</dl>
<p>You can also set triggers on filtered functions. See <i>TRIGGERS</i> section below for details.</p>
<p>When kernel function tracing is enabled, you can also set the filters on kernel functions by marking the symbol with the @kernel modifier. The following example will show all user functions and the (kernel) page fault handler.</p>
<dl> 
 
<dd> <pre>$ sudo uftrace -k -F '.*page_fault@kernel' ./abc
# DURATION    TID     FUNCTION
           [14721] | main() {
  7.713 us [14721] |   __do_page_fault();
  6.600 us [14721] |   __do_page_fault();
  6.544 us [14721] |   __do_page_fault();
           [14721] |   a() {
           [14721] |     b() {
           [14721] |       c() {
  0.860 us [14721] |         getpid();
  2.346 us [14721] |       } /* c */
  2.956 us [14721] |     } /* b */
  3.340 us [14721] |   } /* a */
 79.086 us [14721] | } /* main */
    </pre> </dd>
</dl> <h2>TRIGGERS</h2>
<p>The uftrace tool supports triggering actions on selected function calls (with or without filters) and/or signals. Currently supported triggers are listed below. The BNF for trigger specification is as follows:</p>
<dl> 
 
<dd> <pre>&lt;trigger&gt;    :=  &lt;symbol&gt; &quot;@&quot; &lt;actions&gt;
&lt;actions&gt;    :=  &lt;action&gt;  | &lt;action&gt; &quot;,&quot; &lt;actions&gt;
&lt;action&gt;     :=  &quot;depth=&quot;&lt;num&gt; | &quot;backtrace&quot; | &quot;trace&quot; | &quot;trace_on&quot; | &quot;trace_off&quot; |
                 &quot;recover&quot; | &quot;color=&quot;&lt;color&gt; | &quot;time=&quot;&lt;time_spec&gt; | &quot;read=&quot;&lt;read_spec&gt; |
                 &quot;finish&quot; | &quot;filter&quot; | &quot;notrace&quot; | &quot;hide&quot; | &quot;clear&quot; [ &quot;=&quot;&lt;clear_spec&gt; ] |
         &quot;if:&quot;&lt;cond_spec&gt;
&lt;time_spec&gt;  :=  &lt;num&gt; [ &lt;time_unit&gt; ]
&lt;time_unit&gt;  :=  &quot;ns&quot; | &quot;nsec&quot; | &quot;us&quot; | &quot;usec&quot; | &quot;ms&quot; | &quot;msec&quot; | &quot;s&quot; | &quot;sec&quot; | &quot;m&quot; | &quot;min&quot;
&lt;read_spec&gt;  :=  &quot;proc/statm&quot; | &quot;page-fault&quot; | &quot;pmu-cycle&quot; | &quot;pmu-cache&quot; | &quot;pmu-branch&quot;
&lt;clear_spec&gt; :=  &lt;action&gt; | &lt;action&gt; &quot;+&quot; &lt;action&gt;
&lt;cond_spec&gt;  :=  &quot;arg&quot;&lt;num&gt; &lt;cond_op&gt; &lt;num&gt;
&lt;cond_op&gt;    :=  &quot;==&quot; | &quot;!=&quot; | &quot;&gt;&quot; | &quot;&gt;=&quot; | &quot;&lt;&quot; | &quot;&lt;=&quot;
    </pre> </dd>
</dl>
<p>The depth trigger is to change filter depth during execution of the function. It can be used to apply different filter depths for different functions. And the backtrace trigger is used to print a stack backtrace at replay time.</p>
<p>The color trigger is to change the color of the function in replay output. The supported colors are red, green, blue, yellow, magenta, cyan, bold, and gray.</p>
<p>The following example shows how triggers work. The global filter maximum depth is 5, but when function b() is called, it is changed to 1, so functions below b() will not be shown.</p>
<dl> 
 
<dd> <pre>$ uftrace -D 5 -T 'b@depth=1' ./abc
# DURATION    TID     FUNCTION
 138.494 us [ 1234] | __cxa_atexit();
            [ 1234] | main() {
            [ 1234] |   a() {
   5.475 us [ 1234] |     b();
   6.448 us [ 1234] |   } /* a */
   8.631 us [ 1234] | } /* main */
    </pre> </dd>
</dl>
<p>The backtrace trigger is only meaningful in the replay command.</p>
<p>The trace_on and trace_off actions (the _ can be omitted as traceon and traceoff) control whether uftrace records the specified functions or not.</p>
<p>The recover trigger is for some corner cases in which the process accesses the callstack directly. During tracing of the v8 javascript engine, for example, it kept getting segfaults in the garbage collection stage. It was because v8 incorporates the return address into compiled code objects(?). The recover trigger restores the original return address at the function entry point and resets to the uftrace return hook address again at function exit. This was used to work around segfaults by setting the recover trigger on the related function (specifically ExitFrame::Iterate)</p>
<p>The time trigger is to change time filter setting during execution of the function. It can be used to apply different time filter for different functions.</p>
<p>The read trigger is to read some information at runtime. The result will be recorded as (builtin) events at the beginning and the end of a given function. As of now, the following events are supported:</p>
<ul> <li>“proc/statm”: process memory stat from /proc filesystem</li> <li>“page-fault”: number of page faults using <a href="/docs/linux/man/2-getrusage/">getrusage</a>(2)</li> <li>“pmu-cycle”: cpu cycles and instructions using Linux perf-event syscall</li> <li>“pmu-cache”: (cpu) cache-references and misses using Linux perf-event syscall</li> <li>“pmu-branch”: branch instructions and misses using Linux perf-event syscall</li>
</ul>
<p>The results are printed as events (comments) like below.</p>
<dl> 
 
<dd> <pre>$ uftrace -T a@read=proc/statm ./abc
# DURATION    TID     FUNCTION
            [ 1234] | main() {
            [ 1234] |   a() {
            [ 1234] |     /* read:proc/statm (size=6808KB, rss=776KB, shared=712KB) */
            [ 1234] |     b() {
            [ 1234] |       c() {
   1.448 us [ 1234] |         getpid();
  10.270 us [ 1234] |       } /* c */
  11.250 us [ 1234] |     } /* b */
            [ 1234] |     /* diff:proc/statm (size=+4KB, rss=+0KB, shared=+0KB) */
  18.380 us [ 1234] |   } /* a */
  19.537 us [ 1234] | } /* main */
    </pre> </dd>
</dl>
<p>The finish trigger is to end recording. The process can still run, which can be useful to trace non-terminating processes like daemon.</p>
<p>The filter and notrace triggers have same effect as -F/--filter and -N/--notrace options respectively. And it can have a condition.</p>
<p>The hide trigger has the same effect as -H/--hide option that hides the given functions, but does not affect to the functions in their subtree unlike the notrace trigger.</p>
<p>The clear trigger is to delete existing actions and it’s for agent use case. It can have optional trigger action names connected by “+” (for example, -T myfunc@clear=trace+read). If so it’ll delete the specified actions only otherwise it’ll delete all actions.</p>
<p>Triggers only work for user-level functions for now.</p>
<p>The trigger can be used for signals as well. This is done by signal trigger with --signal option. The syntax is similar to function trigger but only “trace_on”, “trace_off” and “finish” trigger actions are supported.</p>
<dl> 
 
<dd> <pre>$ uftrace --signal 'SIGUSR1@finish' ./some-daemon
    </pre> </dd>
</dl> <h2>ARGUMENTS</h2>
<p>The uftrace tool supports recording function arguments and/or return values using the -A/--argument and -R/--retval options respectively. The syntax is very similar to that of triggers:</p>
<dl> 
 
<dd> <pre>&lt;argument&gt;    :=  &lt;symbol&gt; [ &quot;@&quot; &lt;specs&gt; ]
&lt;specs&gt;       :=  &lt;spec&gt; | &lt;spec&gt; &quot;,&quot; &lt;spec&gt;
&lt;spec&gt;        :=  ( &lt;int_spec&gt; | &lt;float_spec&gt; | &lt;ret_spec&gt; )
&lt;int_spec&gt;    :=  &quot;arg&quot; N [ &quot;/&quot; &lt;format&gt; [ &lt;size&gt; ] ] [ &quot;%&quot; ( &lt;reg&gt; | &lt;stack&gt; ) ]
&lt;float_spec&gt;  :=  &quot;fparg&quot; N [ &quot;/&quot; ( &lt;size&gt; | &quot;80&quot; ) ] [ &quot;%&quot; ( &lt;reg&gt; | &lt;stack&gt; ) ]
&lt;ret_spec&gt;    :=  &quot;retval&quot; [ &quot;/&quot; &lt;format&gt; [ &lt;size&gt; ] ]
&lt;format&gt;      :=  &quot;d&quot; | &quot;i&quot; | &quot;u&quot; | &quot;x&quot; | &quot;o&quot; | &quot;s&quot; | &quot;c&quot; | &quot;f&quot; | &quot;S&quot; | &quot;p&quot;
&lt;size&gt;        :=  &quot;8&quot; | &quot;16&quot; | &quot;32&quot; | &quot;64&quot;
&lt;reg&gt;         :=  &lt;arch-specific register name&gt;  # &quot;rdi&quot;, &quot;xmm0&quot;, &quot;r0&quot;, ...
&lt;stack&gt;       :=  &quot;stack&quot; [ &quot;+&quot; ] &lt;offset&gt;
    </pre> </dd>
</dl>
<p>The -A/--argument option takes a symbol name pattern and its optional specs. The spec is started by argN where N is an index of the arguments. The index starts from 1 and corresponds to the argument passing order of the calling convention on the system. Note that the indexes of arguments are separately counted for integer (or pointer) and floating-point type, and they can interfere depending on the calling convention. The argN is for integer arguments and fpargN is for floating-point arguments.</p>
<p>Users can optionally specify a format and size for the arguments and/or return values. The “d” format or without format field, uftrace treats them as `long int' type for integers and `double' for floating-point numbers. The “i” format makes it signed integer type and “u” format is for unsigned type. Both are printed as decimal while “x” format makes it printed as hexadecimal, and “o” format makes it printed as octal. The “s” format is for null-terminated string type and “c” format is for character type. The “f” format is for floating-point type and is meaningful only for return value (generally). Note that fpargN doesn’t take the format field since it’s always floating-point. The “S” format is for std::string, but it only supports libstdc++ library as of yet. Finally, the “p” format is for function pointer. Once the target address is recorded, it will be displayed as function name.</p>
<p>Please beware when using string type arguments since it can crash the program if the (pointer) value is invalid. Actually uftrace tries to keep track of valid ranges of process address space but it might miss some corner cases.</p>
<p>It is also possible to specify a certain register name or stack offset for arguments (but not for return value). The following register names can be used for argument:</p>
<ul> <li>x86: rdi, rsi, rdx, rcx, r8, r9 (for integer), xmm[0-7] (for floating-point)</li> <li>arm: r[0-3] (for integer), s[0-15] or d[0-7] (for floating-point)</li>
</ul>
<p>Examples are shown below:</p>
<dl> 
 
<dd> <pre>$ uftrace -A main@arg1/x -R main@retval/i32 ./abc
# DURATION    TID     FUNCTION
 138.494 us [ 1234] | __cxa_atexit();
            [ 1234] | main(0x1) {
            [ 1234] |   a() {
            [ 1234] |     b() {
   3.880 us [ 1234] |       c();
   5.475 us [ 1234] |     } /* b */
   6.448 us [ 1234] |   } /* a */
   8.631 us [ 1234] | } = 0; /* main */
$ uftrace -A puts@arg1/s -R puts@retval ./hello
Hello world
# DURATION    TID     FUNCTION
   1.457 us [21534] | __monstartup();
   0.997 us [21534] | __cxa_atexit();
            [21534] | main() {
   7.226 us [21534] |   puts(&quot;Hello world&quot;) = 12;
   8.708 us [21534] | } /* main */
    </pre> </dd>
</dl>
<p>Note that these arguments and return value are recorded only if the executable was built with the -pg option. Executables built with -finstrument-functions will ignore it except for library calls. Recording of arguments and return values only works with user-level functions for now.</p>
<p>If the target program is built with debug info like DWARF, uftrace can identify number of arguments and their types automatically (when built with libdw). Also arguments and return value of some well-known library functions are provided even if the debug info is not available. In these cases user don’t need to specify spec of the arguments and return value manually - just a function name (or pattern) is enough. In fact, manual argspec will suppress the automatic argspec.</p>
<p>For example, the above example can be written like below:</p>
<dl> 
 
<dd> <pre>$ uftrace -A . -R main -F main ./hello
Hello world
# DURATION     TID     FUNCTION
            [ 18948] | main(1, 0x7ffeeb7590b8) {
   7.183 us [ 18948] |   puts(&quot;Hello world&quot;);
   9.832 us [ 18948] | } = 0; /* main */
    </pre> </dd>
</dl>
<p>Note that argument pattern (“.”) matches to any character so it recorded all (supported) functions. It shows two arguments for “main” and a single string argument for “puts”. If you simply want to see all arguments and return values of every functions (if supported), use -a/--auto-args option.</p> <h2>FIELDS</h2>
<p>The uftrace allows for user to customize the replay output with a couple of fields. Here the field means info on the left side of the pipe (|) character. By default it uses duration and tid fields, but you can use other fields in any order like:</p>
<dl> 
 
<dd> <pre>$ uftrace -f time,delta,duration,tid,addr ./abc
#     TIMESTAMP      TIMEDELTA  DURATION    TID      ADDRESS     FUNCTION
    75059.205379813              1.374 us [27804]       4004d0 | __monstartup();
    75059.205384184   4.371 us   0.737 us [27804]       4004f0 | __cxa_atexit();
    75059.205386655   2.471 us            [27804]       4006b1 | main() {
    75059.205386838   0.183 us            [27804]       400656 |   a() {
    75059.205386961   0.123 us            [27804]       400669 |     b() {
    75059.205387078   0.117 us            [27804]       40067c |       c() {
    75059.205387264   0.186 us   0.643 us [27804]       4004b0 |         getpid();
    75059.205388501   1.237 us   1.423 us [27804]       40067c |       } /* c */
    75059.205388724   0.223 us   1.763 us [27804]       400669 |     } /* b */
    75059.205388878   0.154 us   2.040 us [27804]       400656 |   } /* a */
    75059.205389030   0.152 us   2.375 us [27804]       4006b1 | } /* main */
    </pre> </dd>
</dl>
<p>Each field has following meaning:</p>
<ul> <li>tid: task id (obtained by <a href="/docs/linux/man/2-gettid/">gettid</a>(2))</li> <li>duration: function execution time</li> <li>time: timestamp at the execution</li> <li>delta: difference between two timestamp in a task</li> <li>elapsed: elapsed time from the first timestamp</li> <li>addr: address of the function</li> <li>task: task name (comm)</li> <li>module: library or executable name of the function</li>
</ul>
<p>The default value is `duration,tid'. If given field name starts with “+”, then it’ll be appended to the default fields. So “-f +time” is as same as “-f duration,tid,time”. And it also accepts a special field name of `none' which disables the field display and shows function output only.</p> <h2>DYNAMIC TRACING</h2> <h3>FULL DYNAMIC TRACING</h3>
<p>The uftrace tool supports dynamic function tracing which can be enabled at runtime (load-time, to be precise) on x86_64 and AArch64. Before recording functions, normally you need to build the target program with -pg (or -finstrument-functions), incurring some performance impact because all functions call mcount().</p>
<p>With dynamic tracing, you can trace specific functions only given by the -P/--patch option and can also disable specific functions given by the -U/--unpatch option. With capstone disassembly engine, you don’t even need to (re)compile the target with the option above. Now uftrace can analyze the instructions and (if possible) it can copy them to a different place and rewrite it to call mcount() function so that it can be traced by uftrace. After that, the control is passed to the copied instructions and then returned back to the remaining instructions.</p>
<p>The following example shows an error message when normally running uftrace. Because the binary doesn’t call any instrumentation code (i.e. `mcount').</p>
<dl> 
 
<dd> <pre>$ gcc -o abc tests/s-abc.c
$ uftrace abc
uftrace: /home/namhyung/project/uftrace/cmd-record.c:1305:check_binary
  ERROR: Can't find 'mcount' symbol in the 'abc'.
         It seems not to be compiled with -pg or -finstrument-functions flag
         which generates traceable code.  Please check your binary file.
    </pre> </dd>
</dl>
<p>But when the -P a patch option is used, uftrace can dynamically trace a().</p>
<dl> 
 
<dd> <pre>$ uftrace --no-libcall -P a abc
# DURATION    TID     FUNCTION
   0.923 us [19379] | a();
    </pre> </dd>
</dl>
<p>In addition, you can enable all functions using `.' (for glob, ’*’) that matches to any character in a regex pattern with P option.</p>
<dl> 
 
<dd> <pre>$ uftrace --no-libcall -P . abc
# DURATION    TID     FUNCTION
            [19387] | main() {
            [19387] |   a() {
            [19387] |     b() {
   0.940 us [19387] |       c();
   2.030 us [19387] |     } /* b */
   2.451 us [19387] |   } /* a */
   3.289 us [19387] | } /* main */
    </pre> </dd>
</dl>
<p>Note that -U option has the opposite effect of -P option so users can use both for fine-control. The option that comes later will override the formers. For example if you want to trace all functions but `a' in the above:</p>
<dl> 
 
<dd> <pre>$ uftrace --no-libcall -P . -U a  abc
# DURATION    TID     FUNCTION
            [19390] | main() {
            [19390] |   b() {
   0.983 us [19390] |     c();
   2.012 us [19390] |   } /* b */
   3.373 us [19390] | } /* main */
    </pre> </dd>
</dl>
<p>The order of the options is important. If you change it like -U a -P . then it will trace all the functions since -P . will take precedence and match everything.</p> <h3>GCC FENTRY</h3>
<p>If the capstone is not available, you need to add some more compiler (gcc) options when building the target program. The gcc 5.1 or more recent versions provide -mfentry and -mnop-mcount options which add instrumentation code (i.e. calling mcount() function) at the very beginning of a function and convert the instruction to a NOP. Then it has almost zero performance overhead when running in a normal condition. The uftrace can selectively convert it back to call mcount() using -P option.</p>
<dl> 
 
<dd> <pre>$ gcc -pg -mfentry -mnop-mcount -o abc-fentry tests/s-abc.c
$ uftrace -P . --no-libcall abc-fentry
# DURATION     TID     FUNCTION
            [ 18973] | main() {
            [ 18973] |   a() {
            [ 18973] |     b() {
   0.852 us [ 18973] |       c();
   2.378 us [ 18973] |     } /* b */
   2.909 us [ 18973] |   } /* a */
   3.756 us [ 18973] | } /* main */
    </pre> </dd>
</dl> <h3>CLANG XRAY</h3>
<p>Clang/LLVM 4.0 provides a dynamic instrumentation technique called <a href="http://llvm.org/docs/XRay.html">X-ray</a>. It’s similar to a combination of gcc -mfentry -mnop-mcount and -finstrument-functions. The uftrace also supports dynamic tracing on the executables built with the X-ray.</p>
<p>For example, you can build the target program by clang with the below option and equally use -P option for dynamic tracing like below:</p>
<dl> 
 
<dd> <pre>$ clang -fxray-instrument -fxray-instruction-threshold=1 -o abc-xray  tests/s-abc.c
$ uftrace -P main abc-xray
# DURATION    TID     FUNCTION
            [11093] | main() {
   1.659 us [11093] |   getpid();
   5.963 us [11093] | } /* main */
$ uftrace -P . abc-xray
# DURATION    TID     FUNCTION
            [11098] | main() {
            [11098] |   a() {
            [11098] |     b() {
            [11098] |       c() {
   0.753 us [11098] |         getpid();
   1.430 us [11098] |       } /* c */
   1.915 us [11098] |     } /* b */
   2.405 us [11098] |   } /* a */
   3.005 us [11098] | } /* main */
    </pre> </dd>
</dl> <h3>PATCHABLE FUNCTION ENTRY</h3>
<p>Recent compilers in both gcc and clang support another useful option -fpatchable-function-entry=N[,M] that generates M NOPs before the function entry and N-M NOPs after the function entry. We can simply use the case when M is 0 so -fpatchable-function-entry=N is enough. The number of NOPs required for dynamic tracing depends on the architecture but x86_64 requires 5 NOPs and AArch64 requires 2 NOPs to dynamically patch a call instruction for uftrace recording.</p>
<p>For example in x86_64, you can build the target program and trace as follows.</p>
<dl> 
 
<dd> <pre>$ gcc -fpatchable-function-entry=5 -o abc-fpatchable tests/s-abc.c
$ uftrace -P . abc-fpatchable
# DURATION     TID     FUNCTION
            [  6818] | main() {
            [  6818] |   a() {
            [  6818] |     b() {
            [  6818] |       c() {
   0.926 us [  6818] |         getpid();
   4.158 us [  6818] |       } /* c */
   4.590 us [  6818] |     } /* b */
   4.957 us [  6818] |   } /* a */
   5.593 us [  6818] | } /* main */
    </pre> </dd>
</dl>
<p>This feature can also be used by explicitly adding compiler attribute to some specific functions with __attribute__ ((patchable_function_entry (N,M))). For example, the `tests/s-abc.c' program can be modified as follows.</p>
<dl> 
 
<dd> <pre>static int c(void)
{
        return 100000;
}
__attribute__((patchable_function_entry(5)))
static int b(void)
{
        return c() + 1;
}
static int a(void)
{
        return b() - 1;
}
__attribute__((patchable_function_entry(5)))
int main(void)
{
        int ret = 0;
        ret += a();
        return ret ? 0 : 1;
}
    </pre> </dd>
</dl>
<p>The attribute is added to function `main' and `b' only and this program can normally be compiled without any additional compiler options, but the compiler detects the attributes and adds 5 NOPs at the entry of `main' and `b'.</p>
<dl> 
 
<dd> <pre>$ gcc -o abc tests/s-patchable-abc.c
$ uftrace -P . abc
# DURATION     TID     FUNCTION
            [ 20803] | main() {
   0.342 us [ 20803] |   b();
   1.608 us [ 20803] | } /* main */
    </pre> </dd>
</dl>
<p>With this way, uftrace can selectively trace only the functions user wants by explicitly adding the attribute. This approach can collect trace records in a much less intrusive way compared to tracing the entire functions enabled by compiler flags.</p>
<p>-fpatchable-function-entry=N[,M] option and its attribute are supported since gcc-8.1 and clang-10. This dynamic tracing feature can be used in both x86_64 and AArch64 as of now.</p> <h2>SCRIPT EXECUTION</h2>
<p>The uftrace tool supports script execution for each function entry and exit. The supported script types are Python 2.7, Python 3 and Lua 5.1 as of now.</p>
<p>The user can write four functions. `uftrace_entry' and `uftrace_exit' are executed whenever each function is executed at the entry and exit. However `uftrace_begin' and `uftrace_end' are only executed once when the target program begins and ends.</p>
<dl> 
 
<dd> <pre>$ cat scripts/simple.py
def uftrace_begin(ctx):
    print(&quot;program begins...&quot;)
def uftrace_entry(ctx):
    func = ctx[&quot;name&quot;]
    print(&quot;entry : &quot; + func + &quot;()&quot;)
def uftrace_exit(ctx):
    func = ctx[&quot;name&quot;]
    print(&quot;exit  : &quot; + func + &quot;()&quot;)
def uftrace_end():
    print(&quot;program is finished&quot;)
    </pre> </dd>
</dl>
<p>The above script can be executed in record time as follows:</p>
<dl> 
 
<dd> <pre>$ uftrace -S scripts/simple.py -F main tests/t-abc
program begins...
entry : main()
entry : a()
entry : b()
entry : c()
entry : getpid()
exit  : getpid()
exit  : c()
exit  : b()
exit  : a()
exit  : main()
program is finished
# DURATION    TID     FUNCTION
            [10929] | main() {
            [10929] |   a() {
            [10929] |     b() {
            [10929] |       c() {
   4.293 us [10929] |         getpid();
  19.017 us [10929] |       } /* c */
  27.710 us [10929] |     } /* b */
  37.007 us [10929] |   } /* a */
  55.260 us [10929] | } /* main */
    </pre> </dd>
</dl>
<p>The `ctx' variable is a dictionary type that contains the below information.</p>
<dl> 
 
<dd> <pre>/* context information passed to uftrace_entry(ctx) and uftrace_exit(ctx) */
script_context = {
    int       tid;
    int       depth;
    long      timestamp;
    long      duration;    # exit only
    long      address;
    string    name;
    list      args;        # entry only (if available)
    value     retval;      # exit  only (if available)
};
/* context information passed to uftrace_begin(ctx) */
script_context = {
    bool      record;      # True if it runs at record time, otherwise False
    string    version;     # uftrace version info
    list      cmds;        # execution commands
};
    </pre> </dd>
</dl>
<p>Each field in `script_context' can be read inside the script. Please see uftrace-script(1) for details about scripting.</p> <h2>AGENT</h2>
<p>uftrace supports running an agent inside the traced target, which can modify the tracing config at runtime. The agent is disabled by default, and is enabled at start-up using the -g/--agent option. The user can interact with the agent during while the target executes, from uftrace client instance, using the -p/--pid option.</p>
<p>The client currently supports the following features: * toggle tracing * call depth filter * time threshold filter * opt-in and opt-out filters * caller filters</p>
<p>Consider the following program, which calls a() -&gt; b() -&gt; c() twice, and waits for external input in between.</p>
<dl> 
 
<dd> <pre>$ cat abc_abc.c
void c(void) {
    /* do nothing */
}
void b(void) {
    c();
}
void a(void) {
    b();
}
int main(void) {
    a();
    wait_for_sigusr1();
    a();
    return 0;
}
$ gcc -pg -o abc_abc abc_abc.c
    </pre> </dd>
</dl>
<p>Tracing can be toggled anytime during execution.</p>
<dl> 
 
<dd> <pre>$ uftrace --agent --trace=off abc_abc &amp;
$ uftrace --pid $(pidof abc_abc) --trace=on
$ kill -s SIGUSR1 $(pidof abc_abc)
# DURATION     TID     FUNCTION
  10.508 us [ 30324] |   } /* wait_for_sigusr1 */
            [ 30324] |   a() {
            [ 30324] |     b() {
   0.138 us [ 30324] |       c();
   0.757 us [ 30324] |     } /* b */
   1.217 us [ 30324] |   } /* a */
  12.346 us [ 30324] | } /* main */
    </pre> </dd>
</dl>
<p>The call depth filter can be increased or decreased from the client.</p>
<dl> 
 
<dd> <pre>$ uftrace --agent --depth=2 abc_abc &amp;
$ uftrace --pid $(pidof abc_abc) --depth=4
$ kill -s SIGUSR1 $(pidof abc_abc)
# DURATION     TID     FUNCTION
            [ 32384] | main() {
   0.324 us [ 32384] |   a();
   5.081  s [ 32384] |   wait_for_sigusr1();
            [ 32384] |   a() {
            [ 32384] |     b() {
   0.106 us [ 32384] |       c();
   0.552 us [ 32384] |     } /* b */
   0.862 us [ 32384] |   } /* a */
   5.081  s [ 32384] | } /* main */
    </pre> </dd>
</dl>
<p>The time threshold can also be increased or decreased from the client.</p>
<dl> 
 
<dd> <pre>$ uftrace --agent --time-filter=0.8us abc_abc &amp;
$ uftrace --pid $(pidof abc_abc) --time-filter=0.5us
$ kill -s SIGUSR1 $(pidof abc_abc)
# DURATION     TID     FUNCTION
            [ 30196] | main() {
   0.805 us [ 30196] |   a();
   6.859  s [ 30196] |   wait_for_sigusr1();
            [ 30196] |   a() {
   0.522 us [ 30196] |     b();
   0.802 us [ 30196] |   } /* a */
   6.859  s [ 30196] | } /* main */
    </pre> </dd>
</dl>
<p>The agent can enforce opt-in and opt-out filters, as well as caller filters.</p>
<dl> 
 
<dd> <pre>$ uftrace --agent --filter=c abc_abc &amp;
$ uftrace --pid $(pidof abc_abc) --filter=a
$ kill -s SIGUSR1 $(pidof abc_abc)
# DURATION     TID     FUNCTION
   0.398 us [  3679] | c();
            [  3679] | a() {
            [  3679] |   b() {
   0.163 us [  3679] |     c();
   2.099 us [  3679] |   } /* b */
   3.655 us [  3679] | } /* a */
    </pre> </dd>
</dl>
<p>Filters can be removed using the @clear suffix.</p>
<dl> 
 
<dd> <pre>$ uftrace --agent --caller-filter=a abc_abc &amp;
$ uftrace --pid $(pidof abc_abc) --caller-filter=a@clear
$ kill -s SIGUSR1 $(pidof abc_abc)
# DURATION     TID     FUNCTION
            [  4956] | main() {
   0.821 us [  4956] |   a();
  10.525  s [  4956] |   wait_for_sigusr1();
            [  4956] |   a() {
            [  4956] |     b() {
   0.116 us [  4956] |       c();
   0.573 us [  4956] |     } /* b */
   0.806 us [  4956] |   } /* a */
  10.525  s [  4956] | } /* main */
    </pre> </dd>
</dl> <h2>WATCH POINT</h2>
<p>The uftrace watch point is to display certain value only if it’s changed. It’s conceptually the same as that of a debugger’s but only works at function entry and exit so it might miss some updates.</p>
<p>As of now, the following watch points are supported:</p>
<dl> 
<dt>•</dt> 
<dd>“cpu” : cpu number current task is running on</dd>
</dl>
<p>Like read triggers, the result is displayed as event (comment):</p>
<dl> 
 
<dd> <pre>$ uftrace -W cpu tests/t-abc
# DURATION     TID     FUNCTION
            [ 19060] | main() {
            [ 19060] |   /* watch:cpu (cpu=8) */
            [ 19060] |   a() {
            [ 19060] |     b() {
            [ 19060] |       c() {
   2.365 us [ 19060] |         getpid();
   8.002 us [ 19060] |       } /* c */
   8.690 us [ 19060] |     } /* b */
   9.350 us [ 19060] |   } /* a */
  12.479 us [ 19060] | } /* main */
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>uftrace-record(1), uftrace-replay(1), uftrace-report(1), uftrace-script(1)</p> <h2>AUTHORS</h2>
<p>Namhyung Kim <a href="mailto:namhyung@gmail.com">namhyung@gmail.com</a>.</p>
