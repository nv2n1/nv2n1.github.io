---
title: "uftrace-report(1)"
name: "uftrace-report"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uftrace-report/"
description: "uftrace-report – Print statistics and summary for trace data"
---

<p>uftrace-report – Print statistics and summary for trace data</p> <h2>SYNOPSIS</h2>
<pre><code>uftrace report [options]</code></pre><h2>DESCRIPTION</h2>
<p>This command collects trace data from a given data file and prints statistics and summary information. It shows function statistics by default, but can show task statistics with the --task option and show differences between traces with the --diff option.</p> <h2>REPORT OPTIONS</h2>
<dl> 
<dt>-f <i>FIELD</i>, --output-fields=<i>FIELD</i></dt> 
<dd>Customize field in the output. Possible values are: total, total-avg, total-min, total-max, total-stdv, self, self-avg, self-min, self-max, self-stdv, size, call and all. Multiple fields can be set by using comma. Special field of `none' can be used (solely) to hide all fields and `all' can be used to show all fields. Default is `total,self,call'. See <i>FIELDS</i>. stdv stands for the relative standard deviation (RSD), which is the standard deviation expressed as a percentage of the mean. The relative standard deviation is calculated using the formula:</dd>
</dl> <p>[ RSD = ( ) % ]</p>
<p>where: - ( ) represents the standard deviation. - ( ) represents the mean of the function’s time.</p> <dl> 
<dt>-s <i>KEYS</i>[,<i>KEYS</i>,...], --sort=<i>KEYS</i>[,<i>KEYS</i>,...]</dt> 
<dd>Sort functions by given KEYS. Multiple KEYS can be given, separated by comma (,). Possible keys are total (time), total-avg, total-min, total-max, total-stdv, self (time), self-avg, self-min, self-max, self-stdv, size, call and func. But if either --avg-total or --avg-self is used, the possible keys can be avg, min and max that apply to total or self time respectively.</dd> 
<dt>--avg-total</dt> 
<dd>Show average, min, max, relative standard deviation of each function’s total time.</dd> 
<dt>--avg-self</dt> 
<dd>Show average, min, max, relative standard deviation of each function’s self time.</dd> 
<dt>--task</dt> 
<dd>Report task summary information rather than function statistics. Customize field in the output with -f option. Possible values are: total, self, func and tid. Multiple fields can be set by using comma. Special field of `none' can be used (solely) to hide all fields. Default is `total,self,func,tid'. See <i>TASK FIELDS</i>.</dd> 
<dt>--diff=<i>DATA</i></dt> 
<dd>Report differences between the input trace data and the given DATA.</dd> 
<dt>--diff-policy=<i>POLICY</i></dt> 
<dd>Apply custom diff policy. Available values are: “abs”, “no-abs”, “percent”, “no-percent”, “compact” and “full”. The “abs” is to sort diff result using absolute value so positive and negative entries can be shown together while “no-abs” will show positive entries first and then negative ones. The “percent” is to show diff in percentage while “no-percent” is to show the values. The “full” is to show all three columns of baseline, new data and difference while “compact” only shows the difference. The default is “abs”, “compact” and “no-percent”.</dd> 
<dt>--sort-column=<i>IDX</i></dt> 
<dd>When --diff is used with “full” policy, 3 columns will be shown for each total time, self time and call count. This option selects the index of the column to be used as a sort key. Index 0 is for original data given by the --data option, index 1 is for data given by the --diff option, and index 2 is for (percentage) differences between the two data.</dd> 
<dt>--srcline</dt> 
<dd>Show source location of each function if available.</dd> 
<dt>--format=<i>TYPE</i></dt> 
<dd>Show format style output. Currently, normal and html styles are supported.</dd>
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
<dd>Do not account functions which run under the time threshold. If some functions explicitly have the `trace' trigger applied, those are always accounted regardless of execution time.</dd> 
<dt>-Z <i>SIZE</i>, --size-filter=<i>SIZE</i></dt> 
<dd>Do not show functions smaller than SIZE bytes.</dd> 
<dt>-L <i>LOCATION</i>, --loc-filter=<i>LOCATION</i></dt> 
<dd>Set filter to trace selected source locations. This option can be used more than once.</dd> 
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
<dd>Show all kernel functions, including those called outside of user functions.</dd> 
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
</dl> <h2>EXAMPLE</h2>
<p>This command shows information like the following:</p>
<dl> 
 
<dd> <pre>$ uftrace record fibonacci
$ uftrace report
  Total time   Self time       Calls  Function
  ==========  ==========  ==========  ====================
    3.781 us    0.124 us           1  main
    3.657 us    3.657 us          41  fib
    0.345 us    0.345 us           1  __monstartup
    0.269 us    0.269 us           1  __cxa_atexit
$ uftrace report -s call,self
  Total time   Self time       Calls  Function
  ==========  ==========  ==========  ====================
    3.657 us    3.657 us          41  fib
    0.345 us    0.345 us           1  __monstartup
    0.269 us    0.269 us           1  __cxa_atexit
    3.781 us    0.124 us           1  main
$ uftrace report --avg-self
    Self avg    Self min    Self max   Self stdv  Function
  ==========  ==========  ==========  ==========  ====================
    0.414 us    0.414 us    0.414 us       0.00%   __monstartup
    0.356 us    0.356 us    0.356 us       0.00%   __cxa_atexit
    0.113 us    0.113 us    0.113 us       0.00%   main
    0.087 us    0.032 us    0.369 us      78.13%   fib
$ uftrace report --task
  Total time   Self time     TID   Num funcs  Task name
  ==========  ==========  ======  ==========  ====================
    4.395 us    4.395 us   28662          44  fibonacci
$ uftrace record --srcline abc
$ uftrace report --srcline
  Total time   Self time       Calls  Function [Source]
  ==========  ==========  ==========  ====================
   17.508 us    2.199 us           1  main [./tests/s-abc.c:26]
   15.309 us    2.384 us           1  a [./tests/s-abc.c:11]
   12.925 us    2.633 us           1  b [./tests/s-abc.c:16]
   10.292 us    5.159 us           1  c [./tests/s-abc.c:21]
    5.133 us    5.133 us           1  getpid
    3.437 us    3.437 us           1  __monstartup
    1.959 us    1.959 us           1  __cxa_atexit
    </pre> </dd>
</dl>
<p>To see a difference between two data:</p>
<dl> 
 
<dd> <pre>$ uftrace record abc
$ uftrace report --diff uftrace.data.old
#
# uftrace diff
#  [0] base: uftrace.data       (from uftrace record abc )
#  [1] diff: uftrace.data.old   (from uftrace record abc )
#
  Total time   Self time       Calls  Function
  ==========  ==========  ==========  ====================
   -0.301 us   -0.038 us          +0  main
   -0.263 us   -0.070 us          +0  a
   -0.193 us   -0.042 us          +0  b
   -0.151 us   -0.090 us          +0  c
   -0.131 us   -0.131 us          +0  __cxa_atexit
   -0.061 us   -0.061 us          +0  getpid
    </pre> </dd>
</dl>
<p>The above example shows difference sorted by absolute value of total time. The following changes it to use (non-absolute) value of self time.</p>
<dl> 
 
<dd> <pre>$ uftrace report --diff uftrace.data.old -s self --diff-policy no-abs
#
# uftrace diff
#  [0] base: uftrace.data       (from uftrace record abc )
#  [1] diff: uftrace.data.old   (from uftrace record abc )
#
  Total time   Self time       Calls  Function
  ==========  ==========  ==========  ====================
   -0.301 us   -0.038 us          +0  main
   -0.193 us   -0.042 us          +0  b
   -0.061 us   -0.061 us          +0  getpid
   -0.263 us   -0.070 us          +0  a
   -0.151 us   -0.090 us          +0  c
   -0.131 us   -0.131 us          +0  __cxa_atexit
    </pre> </dd>
</dl>
<p>By using “full” policy, user can see raw data as well like below. Also it’s possible to sort by different column (for raw data). The example below will sort output by total time of the base data.</p>
<dl> 
 
<dd> <pre>$ uftrace report --diff uftrace.data.old --sort-column 0 --diff-policy full,percent
#
# uftrace diff
#  [0] base: uftrace.data       (from uftrace record abc )
#  [1] diff: uftrace.data.old   (from uftrace record abc )
#
                 Total time (diff)                   Self time (diff)                  Nr. called (diff)   Function
  ================================   ================================   ================================   ====================
    2.812 us    2.511 us   -10.70%     0.403 us    0.365 us    -9.43%            1          1         +0   main
    2.409 us    2.146 us   -10.92%     0.342 us    0.272 us   -20.47%            1          1         +0   a
    2.067 us    1.874 us    -9.34%     0.410 us    0.368 us   -10.24%            1          1         +0   b
    1.657 us    1.506 us    -9.11%     0.890 us    0.800 us   -10.11%            1          1         +0   c
    0.920 us    0.789 us   -14.24%     0.920 us    0.789 us   -14.24%            1          1         +0   __cxa_atexit
    0.767 us    0.706 us    -7.95%     0.767 us    0.706 us    -7.95%            1          1         +0   getpid
    </pre> </dd>
</dl> <h2>FIELDS</h2>
<p>The uftrace allows user to customize the report output with a couple of fields. By default it uses total, self and call fields, but you can use other fields in any order like:</p>
<dl> 
 
<dd> <pre>$ uftrace report -f total,total-max,self-min,call
Total time   Total max    Self min       Calls  Function
==========  ==========  ==========  ==========  ====================
 97.234 us   36.033 us    1.073 us           3  lib_a
 50.552 us   26.690 us    2.828 us           2  lib_b
 46.806 us   46.806 us    3.290 us           1  main
 43.516 us   43.516 us    7.483 us           1  foo
 32.010 us   20.847 us    9.684 us           2  lib_c
    </pre> </dd>
</dl>
<p>Each field can be used as sort key:</p>
<dl> 
 
<dd> <pre>$ uftrace report -f total,total-max,self-min,call -s call
Total time   Total max    Self min       Calls  Function
==========  ==========  ==========  ==========  ====================
 97.234 us   36.033 us    1.073 us           3  lib_a
 50.552 us   26.690 us    2.828 us           2  lib_b
 32.010 us   20.847 us    9.684 us           2  lib_c
 43.516 us   43.516 us    7.483 us           1  foo
 46.806 us   46.806 us    3.290 us           1  main
$ uftrace report -f total,total-max,self-min,total-min,call -s self-min,total-min
Total time   Total max    Self min   Total min       Calls  Function
==========  ==========  ==========  ==========  ==========  ====================
 32.010 us   20.847 us    9.684 us   11.163 us           2  lib_c
 43.516 us   43.516 us    7.483 us   43.516 us           1  foo
 46.806 us   46.806 us    3.290 us   46.806 us           1  main
 50.552 us   26.690 us    2.828 us   23.862 us           2  lib_b
 97.234 us   36.033 us    1.073 us   27.763 us           3  lib_a
    </pre> </dd>
</dl>
<p>Each field can be used with –diff option:</p>
<dl> 
 
<dd> <pre>$ uftrace report --diff uftrace.data.old -f total,total-min
#
# uftrace diff
#  [0] base: uftrace.data       (from uftrace record test/t-lib)
#  [1] diff: uftrace.data.old   (from uftrace record test/t-lib)
#
 Total time     Total min   Function
===========   ===========   ====================
 +34.560 us     +9.884 us   lib_a
 +18.086 us     +8.517 us   lib_b
 +16.887 us    +16.887 us   main
 +15.479 us    +15.479 us   foo
 +10.600 us     +3.127 us   lib_c
$ uftrace report --diff uftrace.data.old -f total,total-min,self-avg --diff-policy full
#
# uftrace diff
#  [0] base: uftrace.data           (from uftrace record --srcline test/t-lib)
#  [1] diff: uftrace.data.old   (from uftrace record --srcline test/t-lib)
#
                  Total time (diff)                      Total min (diff)                       Self avg (diff)   Function
===================================   ===================================   ===================================   ====================
 14.616 us   13.796 us    +0.820 us     4.146 us    3.823 us    +0.323 us     0.443 us    0.459 us    -0.016 us   lib_a
  6.529 us    5.957 us    +0.572 us     6.529 us    5.957 us    +0.572 us     0.436 us    0.356 us    +0.080 us   main
  7.700 us    7.173 us    +0.527 us     3.677 us    3.426 us    +0.251 us     0.365 us    0.363 us    +0.002 us   lib_b
  6.093 us    5.601 us    +0.492 us     6.093 us    5.601 us    +0.492 us     0.741 us    0.476 us    +0.265 us   foo
  5.638 us    5.208 us    +0.430 us     2.346 us    2.187 us    +0.159 us     1.646 us    1.510 us    +0.136 us   lib_c
    </pre> </dd>
</dl>
<p>Each field has following meaning:</p>
<ul> <li>total: total time of each function.</li> <li>total-avg: average of total time of each function.</li> <li>total-min: min of total time of each function.</li> <li>total-max: max of total time of each function.</li> <li>self: self time of each function.</li> <li>self-avg: average of self time of each function.</li> <li>self-min: min of self time of each function.</li> <li>self-max: max of self time of each function.</li> <li>call: called count of each function.</li>
</ul>
<p>The default value is `total,self,call'. If given field name starts with “+”, then it’ll be appended to the default fields. So “-f +total-avg” is as same as “-f total,self,call,total-avg”. And it also accepts a special field name of `none' which disables the field display and shows function output only.</p> <h2>TASK FIELDS</h2>
<ul> <li>total: total time of each task.</li> <li>self: self time of each task.</li> <li>func: number of functions in the task.</li> <li>tid: task ID.</li>
</ul>
<p>The default value is `total,self,func,tid'. See <i>FIELDS</i> for field usage.</p> <h2>SEE ALSO</h2>
<p>uftrace(1), uftrace-record(1), uftrace-replay(1), uftrace-tui(1)</p> <h2>AUTHORS</h2>
<p>Namhyung Kim <a href="mailto:namhyung@gmail.com">namhyung@gmail.com</a>.</p>
