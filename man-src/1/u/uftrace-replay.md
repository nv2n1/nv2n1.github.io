---
title: "uftrace-replay(1)"
name: "uftrace-replay"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uftrace-replay/"
description: "uftrace-replay – Print recorded function trace"
---

<p>uftrace-replay – Print recorded function trace</p> <h2>SYNOPSIS</h2>
<pre><code>uftrace replay [options]</code></pre><h2>DESCRIPTION</h2>
<p>This command prints trace data recorded using the uftrace-record(1) command. The traced functions are printed like a C program in time order.</p> <h2>REPLAY OPTIONS</h2>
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
<dd>Show libname name along with function name.</dd> 
<dt>--srcline</dt> 
<dd>Show source location of each function if available.</dd> 
<dt>--format=<i>TYPE</i></dt> 
<dd>Show format style output. Currently, normal and html styles are supported.</dd> 
<dt>--no-args</dt> 
<dd>Do not show function arguments and return value.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<dl> 
<dt>-F <i>FUNC</i>, --filter=<i>FUNC</i></dt> 
<dd>Set filter to trace selected functions and their children functions. This option can be used more than once. See <i>FILTERS</i>.</dd> 
<dt>-N <i>FUNC</i>, --notrace=<i>FUNC</i></dt> 
<dd>Set filter not to trace selected functions and their children functions. This option can be used more than once. See <i>FILTERS</i>.</dd> 
<dt>-C <i>FUNC</i>, --caller-filter=<i>FUNC</i></dt> 
<dd>Set filter to trace callers of selected functions only. This option can be used more than once. See <i>FILTERS</i>.</dd> 
<dt>-T <i>TRG</i>, --trigger=<i>TRG</i></dt> 
<dd>Set trigger on selected functions. This option can be used more than once. See <i>TRIGGERS</i>.</dd> 
<dt>-D <i>DEPTH</i>, --depth <i>DEPTH</i></dt> 
<dd>Set trace limit in nesting level. See <i>FILTERS</i>.</dd> 
<dt>-t <i>TIME</i>, --time-filter=<i>TIME</i></dt> 
<dd>Do not show functions which run under the time threshold. If some functions explicitly have the `trace' trigger applied, those are always traced regardless of execution time. See <i>FILTERS</i>.</dd> 
<dt>-Z <i>SIZE</i>, --size-filter=<i>SIZE</i></dt> 
<dd>Do not show functions smaller than SIZE bytes. See <i>FILTERS</i>.</dd> 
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
<dt>--disable</dt> 
<dd>DEPRECATED. Use --trace=off instead.</dd> 
<dt>--trace=<i>STATE</i></dt> 
<dd>Set uftrace tracing STATE. Possible states are on and off. Default is on. This is only meaningful when used with a trace_on trigger or with the agent</dd> 
<dt>--with-syms=<i>DIR</i></dt> 
<dd>Read symbol data from the .sym files in <i>DIR</i> directory instead of the binary. This can be useful to deal with stripped binaries. The file name of the main binary should be the same when saved and used.</dd>
</dl> <h2>COMMON ANALYSIS OPTIONS</h2>
<dl> 
<dt>-H <i>FUNC</i>, --hide=<i>FUNC</i></dt> 
<dd>Set filter not to trace selected functions. It doesn’t affect their subtrees, but hides only the given functions. This option can be used more than once. See <i>FILTERS</i>.</dd> 
<dt>--kernel-full</dt> 
<dd>Show all kernel functions and events occurred outside of user functions.</dd> 
<dt>--kernel-only</dt> 
<dd>Show kernel functions only without user functions.</dd> 
<dt>--event-full</dt> 
<dd>Show all (user) events outside of user functions.</dd> 
<dt>--tid=<i>TID</i>[,<i>TID</i>,...]</dt> 
<dd>Only print functions called by the given tasks. To see the list of tasks in the data file, you can use uftrace report --task or uftrace info. This option can also be used more than once.</dd> 
<dt>--demangle=<i>TYPE</i></dt> 
<dd>Use demangled C++ symbol names for filters, triggers, arguments and/or return values. Possible values are “full”, “simple” and “no”. Default is “simple” which ignores function arguments and template parameters.</dd> 
<dt>-r <i>RANGE</i>, --time-range=<i>RANGE</i></dt> 
<dd>Only show functions executed within the time RANGE. The RANGE can be &lt;start&gt;~&lt;stop&gt; (separated by “~”) and one of &lt;start&gt; and &lt;stop&gt; can be omitted. The &lt;start&gt; and &lt;stop&gt; are timestamp or elapsed time if they have &lt;time_unit&gt; postfix, for example `100us'. The timestamp or elapsed time can be shown with -f time or -f elapsed option respectively. See <i>FILTERS</i>.</dd>
</dl> <h2>FILTERS</h2>
<p>The uftrace tool supports filtering out uninteresting functions. When uftrace is called it receives two types of function filter; an opt-in filter with -F/--filter and an opt-out filter with -N/--notrace. These filters can be applied either at record time or replay time.</p>
<p>The first one is an opt-in filter. By default, it doesn’t show anything. But when one of the specified functions is met, printing is started. When the function returns, printing is stopped again.</p>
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
<p>Normally uftrace replay will show all the functions from main() to c().</p>
<dl> 
 
<dd> <pre>$ uftrace ./abc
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
<p>But when the -F b filter option is used, it will not show main() or a() but only b() and c(). Note that the filter was set on uftrace replay, not at record time.</p>
<dl> 
 
<dd> <pre>$ uftrace record ./abc
$ uftrace replay -F b
# DURATION    TID     FUNCTION
            [ 1234] | b() {
   3.880 us [ 1234] |   c();
   5.475 us [ 1234] | } /* b */
    </pre> </dd>
</dl>
<p>The second type of filter is opt-out. When used, everything is shown by default, but printing stops once one of the specified functions is met. When the given function returns, printing is started again.</p>
<p>In the above example, you can omit the function b() and all calls it makes with the -N option.</p>
<dl> 
 
<dd> <pre>$ uftrace record ./abc
$ uftrace replay -N b
# DURATION    TID     FUNCTION
 138.494 us [ 1234] | __cxa_atexit();
            [ 1234] | main() {
   6.448 us [ 1234] |   a();
   8.631 us [ 1234] | } /* main */
    </pre> </dd>
</dl>
<p>The filter condition can be applied to uftrace replay. But it’d work only if arguments are saved by uftrace record.</p>
<p>You can hide the function b() only without affecting the calls it makes in its subtree functions with -H option.</p>
<dl> 
 
<dd> <pre>$ uftrace record ./abc
$ uftrace replay -H b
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
<p>If users only care about specific functions and want to know how they are called, one can use the caller filter. It makes the function as leaf and prints the parent functions to the function.</p>
<dl> 
 
<dd> <pre>$ uftrace record ./abc
$ uftrace replay -C b
# DURATION    TID     FUNCTION
            [ 1234] | main() {
            [ 1234] |   a() {
   5.475 us [ 1234] |     b();
   6.448 us [ 1234] |   } /* a */
   8.631 us [ 1234] | } /* main */
    </pre> </dd>
</dl>
<p>In the above example, functions not in the calling path were not shown. Also the function `c' - which is a child of the function `b' - is also hidden.</p>
<p>In addition, you can limit the print nesting level with -D option.</p>
<dl> 
 
<dd> <pre>$ uftrace record ./abc
$ uftrace replay -D 3
# DURATION    TID     FUNCTION
 138.494 us [ 1234] | __cxa_atexit();
            [ 1234] | main() {
            [ 1234] |   a() {
   5.475 us [ 1234] |     b();
   6.448 us [ 1234] |   } /* a */
   8.631 us [ 1234] | } /* main */
    </pre> </dd>
</dl>
<p>In the above example, uftrace only prints functions up to a depth of 3, so leaf function c() was omitted. Note that the -D option also works with -F.</p>
<p>Sometimes it’s useful to see long-running functions only. This is good because there are usually many tiny functions that are not interesting. The -t/--time-filter option implements the time-based filter that only records functions which run longer than the given threshold. In the above example, the user might want to see functions running more than 5 microseconds like below:</p>
<dl> 
 
<dd> <pre>$ uftrace record ./abc
$ uftrace replay -t 5us
# DURATION    TID     FUNCTION
 138.494 us [ 1234] | __cxa_atexit();
            [ 1234] | main() {
            [ 1234] |   a() {
   5.475 us [ 1234] |     b();
   6.448 us [ 1234] |   } /* a */
   8.631 us [ 1234] | } /* main */
    </pre> </dd>
</dl>
<p>You can also see replay output with different time threshold for the same recorded data.</p>
<dl> 
 
<dd> <pre>$ uftrace replay -t 6us
# DURATION    TID     FUNCTION
 138.494 us [ 1234] | __cxa_atexit();
            [ 1234] | main() {
   6.448 us [ 1234] |   a();
   8.631 us [ 1234] | } /* main */
    </pre> </dd>
</dl>
<p>In addition, The -r option can show functions executed within the given time range. When using this option, you can see TIMESTAMP or ELAPSED fields as well as DURATION and TID.</p>
<dl> 
 
<dd> <pre>$ uftrace replay -r 502716.387320101~502716.387322389
#     TIMESTAMP      DURATION    TID     FUNCTION
502716.387320101   0.289 us [ 6126] |   fgets();
502716.387320584            [ 6126] |   get_values_from() {
502716.387320709   0.245 us [ 6126] |     strdup();
502716.387321172   0.144 us [ 6126] |     strsep();
502716.387321542   0.223 us [ 6126] |     atoi();
502716.387321983   0.239 us [ 6126] |     atoi();
502716.387322389   1.805 us [ 6126] |   } /* get_values_from */
$ uftrace replay -r 40us~ | head -10
#  ELAPSED   DURATION    TID     FUNCTION
  40.141 us            [ 6126] |   get_values_from() {
  40.269 us   0.249 us [ 6126] |     strdup();
  40.756 us   0.149 us [ 6126] |     strsep();
  41.119 us   0.235 us [ 6126] |     atoi();
  41.578 us   0.211 us [ 6126] |     atoi();
  41.957 us   1.816 us [ 6126] |   } /* get_values_from */
  42.124 us   0.220 us [ 6126] |   fgets();
  42.529 us            [ 6126] |   get_values_from() {
  42.645 us   0.236 us [ 6126] |     strdup();
    </pre> </dd>
</dl>
<p>In addition, you can set filter to trace selected source locations with -L option. For this option, the --srcline option is required when using record command.</p>
<dl> 
 
<dd> <pre>$ uftrace record --srcline t-lib
$ uftrace replay --srcline -L s-libmain.c
# DURATION     TID     FUNCTION [SOURCE]
            [  5043] | main() { /* /home/uftrace/tests/s-libmain.c:16 */
   6.998 us [  5043] |   foo(); /* /home/uftrace/tests/s-libmain.c:11 */
   9.393 us [  5043] | } /* main */
    </pre> </dd>
</dl>
<p>You can set filter with the @hide suffix not to trace selected source locations.</p>
<dl> 
 
<dd> <pre>$ uftrace replay -L libmain*@hide
# DURATION     TID     FUNCTION
            [   866] | lib_a() {
            [   866] |   lib_b() {
   1.576 us [   866] |     lib_c();
   2.833 us [   866] |   } /* lib_b */
   3.132 us [   866] | } /* lib_a */
    </pre> </dd>
</dl>
<p>The -Z/--size-filter option is to filter functions that has small sizes. It reads symbols size from the .sym files and compare it with the given value. Note that .sym files might not have the precise value of the function size as it doesn’t save the size value. It calculate the function size from the difference of two adjacent function addresses. So if the compiler aligns the function start addresses by padding NOP instructions at the end, it could have slightly bigger size than the actual value.</p>
<dl> 
 
<dd> <pre>$ uftrace record  t-arg
$ uftrace replay -Z 100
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
<p>You can also set triggers on filtered functions. See <i>TRIGGERS</i> section below for details.</p> <h2>TRIGGERS</h2>
<p>The uftrace tool supports triggering actions on selected function calls with or without filters. Currently supported triggers are depth, backtrace, trace_on and trace_off. The BNF for trigger specifications is like below:</p>
<dl> 
 
<dd> <pre>&lt;trigger&gt;    :=  &lt;symbol&gt; &quot;@&quot; &lt;actions&gt;
&lt;actions&gt;    :=  &lt;action&gt;  | &lt;action&gt; &quot;,&quot; &lt;actions&gt;
&lt;action&gt;     :=  &quot;depth=&quot;&lt;num&gt; | &quot;backtrace&quot; | &quot;trace_on&quot; | &quot;trace_off&quot; |
                 &quot;color=&quot;&lt;color&gt; | &quot;time=&quot;&lt;time_spec&gt; | &quot;size=&quot;&lt;num&gt; |
                 &quot;filter&quot; | &quot;notrace&quot; | &quot;hide&quot; | &quot;if:&quot;&lt;cond_spec&gt;
&lt;time_spec&gt;  :=  &lt;num&gt; [ &lt;time_unit&gt; ]
&lt;time_unit&gt;  :=  &quot;ns&quot; | &quot;nsec&quot; | &quot;us&quot; | &quot;usec&quot; | &quot;ms&quot; | &quot;msec&quot; | &quot;s&quot; | &quot;sec&quot; | &quot;m&quot; | &quot;min&quot;
&lt;cond_spec&gt;  :=  &quot;arg&quot;&lt;num&gt; &lt;cond_op&gt; &lt;num&gt;
&lt;cond_op&gt;    :=  &quot;==&quot; | &quot;!=&quot; | &quot;&gt;&quot; | &quot;&gt;=&quot; | &quot;&lt;&quot; | &quot;&lt;=&quot;
    </pre> </dd>
</dl>
<p>The depth trigger is to change filter depth during execution of the function. It can be used to apply different filter depths for different functions. And the backtrace trigger is used to print a stack backtrace at replay time.</p>
<p>The color trigger is to change the color of the function in replay output. The supported colors are red, green, blue, yellow, magenta, cyan, bold, and gray.</p>
<p>The following example shows how triggers work. We set a filter on function b() with the backtrace action and change the maximum filter depth under b() to 2.</p>
<dl> 
 
<dd> <pre>$ uftrace record ./abc
$ uftrace replay -T 'b@filter,backtrace,depth=2'
# DURATION    TID     FUNCTION
  backtrace [ 1234] | /* [ 0] main */
  backtrace [ 1234] | /* [ 1] a */
            [ 1234] | b() {
   3.880 us [ 1234] |   c();
   5.475 us [ 1234] | } /* b */
    </pre> </dd>
</dl>
<p>The trace_on and trace_off actions (the _ can be omitted as traceon and traceoff) control whether uftrace shows functions or not. The trigger runs at replay time, not run time, so it can handle kernel functions as well. Contrast this with triggers used under uftrace record.</p>
<p>The time trigger is to change time filter setting during execution of the function. It can be used to apply different time filter for different functions.</p>
<p>The filter and notrace triggers have same effect as -F/--filter and -N/--notrace options respectively. And it can have a condition.</p>
<p>The hide trigger has the same effect as -H/--hide option that hides the given functions, but do not affect to the functions in their subtree unlike the notrace trigger.</p> <h2>FIELDS</h2>
<p>The uftrace allows for user to customize the replay output with a couple of fields. Here the field means info on the left side of the pipe (|) character. By default it uses duration and tid fields, but you can use other fields in any order like:</p>
<dl> 
 
<dd> <pre>$ uftrace replay -f time,delta,duration,addr
#     TIMESTAMP      TIMEDELTA  DURATION     ADDRESS     FUNCTION
    74469.340757350              1.583 us       4004d0 | __monstartup();
    74469.340762221   4.871 us   0.766 us       4004f0 | __cxa_atexit();
    74469.340764847   2.626 us                  4006b1 | main() {
    74469.340765061   0.214 us                  400656 |   a() {
    74469.340765195   0.134 us                  400669 |     b() {
    74469.340765344   0.149 us                  40067c |       c() {
    74469.340765524   0.180 us   0.742 us       4004b0 |         getpid();
    74469.340766935   1.411 us   1.591 us       40067c |       } /* c */
    74469.340767195   0.260 us   2.000 us       400669 |     } /* b */
    74469.340767372   0.177 us   2.311 us       400656 |   } /* a */
    74469.340767541   0.169 us   2.694 us       4006b1 | } /* main */
    </pre> </dd>
</dl>
<p>Each field has following meaning:</p>
<ul> <li>tid: task id (obtained by <a href="/docs/linux/man/2-gettid/">gettid</a>(2))</li> <li>duration: function execution time</li> <li>time: timestamp at the execution</li> <li>delta: difference between two timestamp in a task</li> <li>elapsed: elapsed time from the first timestamp</li> <li>addr: address of the function</li> <li>task: task name (comm)</li> <li>module: library or executable name of the function</li>
</ul>
<p>The default value is `duration,tid'. If given field name starts with “+”, then it’ll be appended to the default fields. So “-f +time” is as same as “-f duration,tid,time”. And it also accepts a special field name of `none' which disables the field display and shows function output only.</p> <h2>SEE ALSO</h2>
<p>uftrace(1), uftrace-record(1), uftrace-report(1), uftrace-info(1)</p> <h2>AUTHORS</h2>
<p>Namhyung Kim <a href="mailto:namhyung@gmail.com">namhyung@gmail.com</a>.</p>
