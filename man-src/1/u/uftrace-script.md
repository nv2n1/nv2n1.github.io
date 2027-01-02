---
title: "uftrace-script(1)"
name: "uftrace-script"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uftrace-script/"
description: "uftrace-script – Run a script for recorded function trace"
---

<p>uftrace-script – Run a script for recorded function trace</p> <h2>SYNOPSIS</h2>
<pre><code>uftrace script (-S|–script) [options] uftrace script (-S|–script)</code></pre><p>[options] –record COMMAND</p><h2>DESCRIPTION</h2>
<p>This command runs a script for trace data recorded using the uftrace-record(1) command.</p> <h2>SCRIPT OPTIONS</h2>
<dl> 
<dt>-S <i>SCRIPT_PATH</i>, --script=<i>SCRIPT_PATH</i></dt> 
<dd>Run a given script to do additional work at the entry and exit of function while processing recorded trace data. The type of script is detected by the file extension. For example `.py' for python and `.lua' for lua 5.1. See <i>SCRIPT EXECUTION</i>.</dd> 
<dt>--record COMMAND [<i>command-options</i>]</dt> 
<dd>Record a new trace before running a given script.</dd> 
<dt>--no-args</dt> 
<dd>Do not show function arguments and return value.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<dl> 
<dt>-F <i>FUNC</i>, --filter=<i>FUNC</i></dt> 
<dd>Set filter to trace selected functions and their children functions. This option can be used more than once. See uftrace-replay(1) for an explanation of filters.</dd> 
<dt>-N <i>FUNC</i>, --notrace=<i>FUNC</i></dt> 
<dd>Set filter not to trace selected functions and their children functions. This option can be used more than once. See uftrace-replay(1) for an explanation of filters.</dd> 
<dt>-C <i>FUNC</i>, --caller-filter=<i>FUNC</i></dt> 
<dd>Set filter to trace callers of selected functions only. This option can be used more than once. See uftrace-replay(1) for an explanation of filters.</dd> 
<dt>-T <i>TRG</i>, --trigger=<i>TRG</i></dt> 
<dd>Set trigger on selected functions. This option can be used more than once. See `uftrace-replay' for details.</dd> 
<dt>-D <i>DEPTH</i>, --depth <i>DEPTH</i></dt> 
<dd>Set trace limit in nesting level.</dd> 
<dt>-t <i>TIME</i>, --time-filter=<i>TIME</i></dt> 
<dd>Do not run script for functions which run under the time threshold. If some functions explicitly have the `trace' trigger applied, those are always traced regardless of execution time.</dd> 
<dt>-Z <i>SIZE</i>, --size-filter=<i>SIZE</i></dt> 
<dd>Do not show functions smaller than SIZE bytes.</dd> 
<dt>-L <i>LOCATION</i>, --loc-filter=<i>LOCATION</i></dt> 
<dd>Set filter to trace selected source locations. This option can be used more than once.</dd> 
<dt>--no-libcall</dt> 
<dd>Do not run script for library calls.</dd> 
<dt>--match=<i>TYPE</i></dt> 
<dd>Use pattern match using TYPE. Possible types are regex and glob. Default is regex.</dd> 
<dt>--with-syms=<i>DIR</i></dt> 
<dd>Read symbol data from the .sym files in <i>DIR</i> directory instead of the binary. This can be useful to deal with stripped binaries. The file name of the main binary should be the same when saved and used.</dd>
</dl> <h2>COMMON ANALYSIS OPTIONS</h2>
<dl> 
<dt>-H <i>FUNC</i>, --hide=<i>FUNC</i></dt> 
<dd>Set filter not to trace selected functions. It doesn’t affect their subtrees, but hides only the given functions. This option can be used more than once. See uftrace-replay(1) for an explanation of filters.</dd> 
<dt>--kernel-full</dt> 
<dd>Run script all kernel functions and events occurred outside of user functions.</dd> 
<dt>--kernel-only</dt> 
<dd>Run script kernel functions only without user functions.</dd> 
<dt>--tid=<i>TID</i>[,<i>TID</i>,...]</dt> 
<dd>Run script only for functions called by the given tasks. To see the list of tasks in the data file, you can use uftrace report --task or uftrace info. This option can also be used more than once.</dd> 
<dt>--demangle=<i>TYPE</i></dt> 
<dd>Use demangled C++ symbol names for filters, triggers, arguments and/or return values. Possible values are “full”, “simple” and “no”. Default is “simple” which ignores function arguments and template parameters.</dd> 
<dt>-r <i>RANGE</i>, --time-range=<i>RANGE</i></dt> 
<dd>Run script only for functions executed within the time RANGE. The RANGE can be &lt;start&gt;~&lt;stop&gt; (separated by “~”) and one of &lt;start&gt; and &lt;stop&gt; can be omitted. The &lt;start&gt; and &lt;stop&gt; are timestamp or elapsed time if they have &lt;time_unit&gt; postfix, for example `100us'. The timestamp or elapsed time can be shown with -f time or -f elapsed option respectively in uftrace replay(1).</dd>
</dl> <h2>SCRIPT EXECUTION</h2>
<p>The uftrace tool supports script execution for each function entry and exit. The supported script types are Python 2.7, Python 3 and Lua 5.1 as of now.</p>
<p>The user can write five functions. `uftrace_entry' and `uftrace_exit' are executed whenever each function is executed at the entry and exit. However `uftrace_begin' and `uftrace_end' are only executed once when the target program begins and ends. `uftrace_event' is called when it sees an event.</p>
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
def uftrace_event(ctx):
    name = ctx[&quot;name&quot;]
    print(&quot;event : &quot; + name)
def uftrace_end():
    print(&quot;program is finished&quot;)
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
<p>The above script can be executed while reading the recorded data. The usage is as follows:</p>
<dl> 
 
<dd> <pre>$ uftrace record -F main tests/t-abc
$ uftrace script -S scripts/simple.py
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
    </pre> </dd>
</dl>
<p>The below is another example that shows the different output compared to previous one for the same recorded data. The output looks similar to uftrace replay this time.</p>
<dl> 
 
<dd> <pre>$ uftrace script -S scripts/replay.py
# DURATION    TID     FUNCTION
            [25794] | main() {
            [25794] |   a() {
            [25794] |     b() {
            [25794] |       c() {
            [25794] |         getpid() {
  11.037 us [25794] |         } /* getpid */
  44.752 us [25794] |       } /* c */
  70.924 us [25794] |     } /* b */
  98.191 us [25794] |   } /* a */
 124.329 us [25794] | } /* main */
    </pre> </dd>
</dl>
<p>The script above can be modified to do more output customization.</p>
<p>A script can have an optional “UFTRACE_FUNCS” list which can have name (or pattern depending on the –match option) of functions to run the script. If it exists, only matched functions will run the script. For example, if you add following lines to the script, it will run only for functions with a single letter name.</p>
<dl> 
 
<dd> <pre>$ echo 'UFTRACE_FUNCS = [ &quot;^.$&quot; ]' &gt;&gt; replay.py
$ uftrace script -S replay.py
# DURATION    TID     FUNCTION
            [25794] |   a() {
            [25794] |     b() {
            [25794] |       c() {
  44.752 us [25794] |       } /* c */
  70.924 us [25794] |     } /* b */
  98.191 us [25794] |   } /* a */
    </pre> </dd>
</dl>
<p>Also a script can have options for record if it requires some form of data (i.e. function argument or return value). A comment line started with “uftrace-option:” will provide (a part of) such options when recording.</p>
<dl> 
 
<dd> <pre>$ cat arg.py
#
# uftrace-option: -A a@arg1 -R b@retval
#
def uftrace_entry(ctx):
    if &quot;args&quot; in ctx:
        print(ctx[&quot;name&quot;] + &quot; has args&quot;)
def uftrace_exit(ctx):
    if &quot;retval&quot; in ctx:
        print(ctx[&quot;name&quot;] + &quot; has retval&quot;)
$ uftrace record -S arg.py abc
a has args
b has retval
$ uftrace script -S arg.py
a has args
b has retval
    </pre> </dd>
</dl>
<p>Also a script can handle event records and optional event data in “args”. The argument is a string containing KEY=VALUE pairs. Currently it only works with uftrace script and not for record.</p>
<dl> 
 
<dd> <pre>$ cat event.py
def uftrace_entry(ctx):
    pass
def uftrace_exit(ctx):
    pass
def uftrace_event(ctx):
    if &quot;args&quot; in ctx:
        print(ctx[&quot;name&quot;] + &quot; ::: &quot; + ctx[&quot;args&quot;])
    else:
        print(ctx[&quot;name&quot;])
$ uftrace record -T a@read=proc/statm abc
$ uftrace script -S event.py
read:proc/statm ::: vmsize=31060KB vmrss=15412KB shared=11064KB
diff:proc/statm ::: vmsize=+0KB vmrss=+0KB shared=+0KB
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>uftrace(1), uftrace-record(1), uftrace-replay(1), uftrace-live(1)</p> <h2>AUTHORS</h2>
<p>Honggyu Kim <a href="mailto:honggyu.kp@gmail.com">honggyu.kp@gmail.com</a>, Namhyung Kim <a href="mailto:namhyung@gmail.com">namhyung@gmail.com</a>.</p>
