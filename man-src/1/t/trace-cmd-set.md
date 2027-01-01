---
title: "trace-cmd-set(1)"
name: "trace-cmd-set"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trace-cmd-set/"
description: "trace-cmd-set – set a configuration parameter of the Ftrace Linux internal tracer"
---

<p>trace-cmd-set – set a configuration parameter of the Ftrace Linux internal tracer</p> <h2>SYNOPSIS</h2>
<pre><code>trace-cmd set [OPTIONS] [command]</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1) set command will set a configuration parameter of the Ftrace Linux kernel tracer. The specified <b>command</b> will be run after the ftrace state is set. The configured ftrace state can be restored to default using the <a href="/docs/linux/man/1-trace-cmd-reset/">trace-cmd-reset</a>(1) command.</p> <h2>OPTIONS</h2>
<p><b>-p</b> <i>tracer</i></p>
<p>Specify a tracer. Tracers usually do more than just trace an event. Common tracers are: <b>function</b>, <b>function_graph</b>, <b>preemptirqsoff</b>, <b>irqsoff</b>, <b>preemptoff</b> and <b>wakeup</b>. A tracer must be supported by the running kernel. To see a list of available tracers, see <a href="/docs/linux/man/1-trace-cmd-list/">trace-cmd-list</a>(1).</p>
<p><b>-e</b> <i>event</i></p>
<p>Specify an event to trace. Various static trace points have been added to the Linux kernel. They are grouped by subsystem where you can enable all events of a given subsystem or specify specific events to be enabled. The <i>event</i> is of the format &quot;subsystem:event-name&quot;. You can also just specify the subsystem without the <i>:event-name</i> or the event-name without the &quot;subsystem:&quot;. Using &quot;-e sched_switch&quot; will enable the &quot;sched_switch&quot; event where as, &quot;-e sched&quot; will enable all events under the &quot;sched&quot; subsystem.</p> <pre>The 'event' can also contain glob expressions. That is, &quot;*stat*&quot; will
select all events (or subsystems) that have the characters &quot;stat&quot; in their
names.</pre>  <pre>The keyword 'all' can be used to enable all events.</pre> <p><b>-T</b></p>
<p>Enable a stacktrace on each event. For example:</p> <pre>          &lt;idle&gt;-0     [003] 58549.289091: sched_switch:         kworker/0:1:0 [120] R ==&gt; trace-cmd:2603 [120]
          &lt;idle&gt;-0     [003] 58549.289092: kernel_stack:         &lt;stack trace&gt;
=&gt; schedule (ffffffff814b260e)
=&gt; cpu_idle (ffffffff8100a38c)
=&gt; start_secondary (ffffffff814ab828)</pre> <p><b>--func-stack</b></p>
<p>Enable a stack trace on all functions. Note this is only applicable for the &quot;function&quot; plugin tracer, and will only take effect if the -l option is used and succeeds in limiting functions. If the function tracer is not filtered, and the stack trace is enabled, you can live lock the machine.</p>
<p><b>-f</b> <i>filter</i></p>
<p>Specify a filter for the previous event. This must come after a <b>-e</b>. This will filter what events get recorded based on the content of the event. Filtering is passed to the kernel directly so what filtering is allowed may depend on what version of the kernel you have. Basically, it will let you use C notation to check if an event should be processed or not.</p>
 <pre>    ==, &gt;=, &lt;=, &gt;, &lt;, &amp;, |, &amp;&amp; and ||</pre>  <pre>The above are usually safe to use to compare fields.</pre> <p><b>-R</b> <i>trigger</i></p>
<p>Specify a trigger for the previous event. This must come after a <b>-e</b>. This will add a given trigger to the given event. To only enable the trigger and not the event itself, then place the event after the <b>-v</b> option.</p> <pre>See Documentation/trace/events.txt in the Linux kernel source for more
information on triggers.</pre> <p><b>-v</b></p>
<p>This will negate options specified after it on the command line. It affects:</p>
 <pre>     <b>-e</b>: Causes all specified events to not be traced. This is useful for
           selecting a subsystem to be traced but to leave out various events.
           For example: &quot;-e sched -v -e &quot;*stat*&quot;&quot; will enable all events in
           the sched subsystem except those that have &quot;stat&quot; in their names.
     <b>-B</b>: Deletes the specified ftrace instance. There must be no
           configuration options related to this instance in the command line.
           For example: &quot;-v -B bar -B foo&quot; will delete instance bar and create
           a new instance foo.
    Note: the <b>-v</b> option was taken from the way grep(1) inverts the following
    matches.</pre> <p><b>-P</b> <i>pid</i></p>
<p>This will filter only the specified process IDs. Using <b>-P</b> will let you trace only events that are caused by the process.</p>
<p><b>-c</b></p>
<p>Used <b>-P</b> to trace the process' children too (if kernel supports it).</p>
<p><b>--user</b></p>
<p>Execute the specified <b>command</b> as given user.</p>
<p><b>-C</b> <i>clock</i></p>
<p>Set the trace clock to &quot;clock&quot;.</p> <pre>Use trace-cmd(1) list -C to see what clocks are available.</pre> <p><b>-l</b> <i>function-name</i></p>
<p>This will limit the <i>function</i> and <i>function_graph</i> tracers to only trace the given function name. More than one <b>-l</b> may be specified on the command line to trace more than one function. The limited use of glob expressions are also allowed. These are <i>match*</i> to only filter functions that start with <i>match</i>. <i>*match</i> to only filter functions that end with <i>match</i>. <i>*match\*</i> to only filter on functions that contain <i>match</i>.</p>
<p><b>-g</b> <i>function-name</i></p>
<p>This option is for the function_graph plugin. It will graph the given function. That is, it will only trace the function and all functions that it calls. You can have more than one <b>-g</b> on the command line.</p>
<p><b>-n</b> <i>function-name</i></p>
<p>This has the opposite effect of <b>-l</b>. The function given with the <b>-n</b> option will not be traced. This takes precedence, that is, if you include the same function for both <b>-n</b> and <b>-l</b>, it will not be traced.</p>
<p><b>-d</b></p>
<p>Some tracer plugins enable the function tracer by default. Like the latency tracers. This option prevents the function tracer from being enabled at start up.</p>
<p><b>-D</b></p>
<p>The option <b>-d</b> will try to use the function-trace option to disable the function tracer (if available), otherwise it defaults to the proc file: /proc/sys/kernel/ftrace_enabled, but will not touch it if the function-trace option is available. The <b>-D</b> option will disable both the ftrace_enabled proc file as well as the function-trace option if it exists.</p> <pre>Note, this disable function tracing for all users, which includes users
outside of ftrace tracers (stack_tracer, perf, etc).</pre> <p><b>-O</b> <i>option</i></p>
<p>Ftrace has various options that can be enabled or disabled. This allows you to set them. Appending the text <i>no</i> to an option disables it. For example: &quot;-O nograph-time&quot; will disable the &quot;graph-time&quot; Ftrace option.</p>
<p><b>-b</b> <i>size</i></p>
<p>This sets the ring buffer size to <i>size</i> kilobytes. Because the Ftrace ring buffer is per CPU, this size is the size of each per CPU ring buffer inside the kernel. Using &quot;-b 10000&quot; on a machine with 4 CPUs will make Ftrace have a total buffer size of 40 Megs.</p>
<p><b>-B</b> <i>buffer-name</i></p>
<p>If the kernel supports multiple buffers, this will add a buffer with the given name. If the buffer name already exists, that buffer is just reset.</p> <pre>After a buffer name is stated, all events added after that will be
associated with that buffer. If no buffer is specified, or an event
is specified before a buffer name, it will be associated with the
main (toplevel) buffer.</pre>  <pre>trace-cmd set -e sched -B block -e block -B time -e timer sleep 1</pre>  <pre>The above is will enable all sched events in the main buffer. It will
then create a 'block' buffer instance and enable all block events within
that buffer. A 'time' buffer instance is created and all timer events
will be enabled for that event.</pre> <p><b>-m</b> <i>size</i></p>
<p>The max size in kilobytes that a per cpu buffer should be. Note, due to rounding to page size, the number may not be totally correct. Also, this is performed by switching between two buffers that are half the given size thus the output may not be of the given size even if much more was written.</p> <pre>Use this to prevent running out of diskspace for long runs.</pre> <p><b>-M</b> <i>cpumask</i></p>
<p>Set the cpumask for to trace. It only affects the last buffer instance given. If supplied before any buffer instance, then it affects the main buffer. The value supplied must be a hex number.</p> <pre>trace-cmd set -p function -M c -B events13 -e all -M 5</pre>  <pre>If the -M is left out, then the mask stays the same. To enable all
CPUs, pass in a value of '-1'.</pre> <p><b>-i</b></p>
<p>By default, if an event is listed that trace-cmd does not find, it will exit with an error. This option will just ignore events that are listed on the command line but are not found on the system.</p>
<p><b>-q</b> | <b>--quiet</b></p>
<p>Suppresses normal output, except for errors.</p>
<p><b>--max-graph-depth</b> <i>depth</i></p>
<p>Set the maximum depth the function_graph tracer will trace into a function. A value of one will only show where userspace enters the kernel but not any functions called in the kernel. The default is zero, which means no limit.</p>
<p><b>--cmdlines-size</b> <i>size</i></p>
<p>Set the number of entries the kernel tracing file &quot;saved_cmdlines&quot; can contain. This file is a circular buffer which stores the mapping between cmdlines and PIDs. If full, it leads to unresolved cmdlines (&quot;&lt;...&gt;&quot;) within the trace. The kernel default value is 128.</p>
<p><b>--module</b> <i>module</i></p>
<p>Filter a module’s name in function tracing. It is equivalent to adding <i>:mod:module</i> after all other functions being filtered. If no other function filter is listed, then all modules functions will be filtered in the filter.</p> <pre>'--module snd'  is equivalent to  '-l :mod:snd'</pre>  <pre>'--module snd -l &quot;*jack*&quot;' is equivalent to '-l &quot;*jack*:mod:snd&quot;'</pre>  <pre>'--module snd -n &quot;*&quot;' is equivalent to '-n :mod:snd'</pre> <p><b>--stderr</b></p>
<p>Have output go to stderr instead of stdout, but the output of the command executed will not be changed. This is useful if you want to monitor the output of the command being executed, but not see the output from trace-cmd.</p>
<p><b>--fork</b></p>
<p>If a command is listed, then trace-cmd will wait for that command to finish, unless the <b>--fork</b> option is specified. Then it will fork the command and return immediately.</p>
<p><b>--verbose</b>[=<i>level</i>]</p>
<p>Set the log level. Supported log levels are &quot;none&quot;, &quot;critical&quot;, &quot;error&quot;, &quot;warning&quot;, &quot;info&quot;, &quot;debug&quot;, &quot;all&quot; or their identifiers &quot;0&quot;, &quot;1&quot;, &quot;2&quot;, &quot;3&quot;, &quot;4&quot;, &quot;5&quot;, &quot;6&quot;. Setting the log level to specific value enables all logs from that and all previous levels. The level will default to &quot;info&quot; if one is not specified.</p> <pre>Example: enable all critical, error and warning logs</pre>  <pre>trace-cmd set --verbose=warning</pre> <h2>EXAMPLES</h2>
<p>Enable all events for tracing:</p>
 <pre> # trace-cmd set -e all</pre> <p>Set the function tracer:</p>
 <pre> # trace-cmd set -p function</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1), <a href="/docs/linux/man/1-trace-cmd-report/">trace-cmd-report</a>(1), <a href="/docs/linux/man/1-trace-cmd-start/">trace-cmd-start</a>(1), <a href="/docs/linux/man/1-trace-cmd-stop/">trace-cmd-stop</a>(1), <a href="/docs/linux/man/1-trace-cmd-extract/">trace-cmd-extract</a>(1), <a href="/docs/linux/man/1-trace-cmd-reset/">trace-cmd-reset</a>(1), <a href="/docs/linux/man/1-trace-cmd-split/">trace-cmd-split</a>(1), <a href="/docs/linux/man/1-trace-cmd-list/">trace-cmd-list</a>(1), <a href="/docs/linux/man/1-trace-cmd-listen/">trace-cmd-listen</a>(1), <a href="/docs/linux/man/1-trace-cmd-profile/">trace-cmd-profile</a>(1)</p> <h2>AUTHOR</h2>
<p>Written by Tzvetomir Stoyanov (VMware) &lt;<b>tz.stoyanov@gmail.com</b>[1]&gt;</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/utils/trace-cmd/trace-cmd.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2010 Red Hat, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>tz.stoyanov@gmail.com</dd>
</dl>
<p>mailto:tz.stoyanov@gmail.com</p>
