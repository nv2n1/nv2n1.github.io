---

title: "trace-cmd-record(1)"
name: "trace-cmd-record"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trace-cmd-record/"
description: "trace-cmd-record – record a trace from the Ftrace Linux internal tracer"
---

<p>trace-cmd-record – record a trace from the Ftrace Linux internal tracer</p> <h2>SYNOPSIS</h2>
<pre><code>trace-cmd record [OPTIONS] [command]</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1) record command will set up the Ftrace Linux kernel tracer to record the specified plugins or events that happen while the <i>command</i> executes. If no command is given, then it will record until the user hits Ctrl-C.</p>
<p>The record command of trace-cmd will set up the Ftrace tracer to start tracing the various events or plugins that are given on the command line. It will then create a number of tracing processes (one per CPU) that will start recording from the kernel ring buffer straight into temporary files. When the command is complete (or Ctrl-C is hit) all the files will be combined into a trace.dat file that can later be read (see <a href="/docs/linux/man/1-trace-cmd-report/">trace-cmd-report</a>(1)).</p> <h2>OPTIONS</h2>
<p><b>-p</b> <i>tracer</i></p>
<p>Specify a tracer. Tracers usually do more than just trace an event. Common tracers are: <b>function</b>, <b>function_graph</b>, <b>preemptirqsoff</b>, <b>irqsoff</b>, <b>preemptoff</b> and <b>wakeup</b>. A tracer must be supported by the running kernel. To see a list of available tracers, see <a href="/docs/linux/man/1-trace-cmd-list/">trace-cmd-list</a>(1).</p>
<p><b>-e</b> <i>event</i></p>
<p>Specify an event to trace. Various static trace points have been added to the Linux kernel. They are grouped by subsystem where you can enable all events of a given subsystem or specify specific events to be enabled. The <i>event</i> is of the format &quot;subsystem:event-name&quot;. You can also just specify the subsystem without the <i>:event-name</i> or the event-name without the &quot;subsystem:&quot;. Using &quot;-e sched_switch&quot; will enable the &quot;sched_switch&quot; event where as, &quot;-e sched&quot; will enable all events under the &quot;sched&quot; subsystem.</p> <pre>The 'event' can also contain glob expressions. That is, &quot;*stat*&quot; will
select all events (or subsystems) that have the characters &quot;stat&quot; in their
names.</pre>  <pre>The keyword 'all' can be used to enable all events.</pre> <p><b>-a</b></p>
<p>Every event that is being recorded has its output format file saved in the output file to be able to display it later. But if other events are enabled in the trace without trace-cmd’s knowledge, the formats of those events will not be recorded and trace-cmd report will not be able to display them. If this is the case, then specify the <b>-a</b> option and the format for all events in the system will be saved.</p>
<p><b>-T</b></p>
<p>Enable a stacktrace on each event. For example:</p> <pre>          &lt;idle&gt;-0     [003] 58549.289091: sched_switch:         kworker/0:1:0 [120] R ==&gt; trace-cmd:2603 [120]
          &lt;idle&gt;-0     [003] 58549.289092: kernel_stack:         &lt;stack trace&gt;
=&gt; schedule (ffffffff814b260e)
=&gt; cpu_idle (ffffffff8100a38c)
=&gt; start_secondary (ffffffff814ab828)</pre> <p><b>--func-stack</b></p>
<p>Enable a stack trace on all functions. Note this is only applicable for the &quot;function&quot; plugin tracer, and will only take effect if the -l option is used and succeeds in limiting functions. If the function tracer is not filtered, and the stack trace is enabled, you can live lock the machine.</p>
<p><b>-f</b> <i>filter</i></p>
<p>Specify a filter for the previous event. This must come after a <b>-e</b>. This will filter what events get recorded based on the content of the event. Filtering is passed to the kernel directly so what filtering is allowed may depend on what version of the kernel you have. Basically, it will let you use C notation to check if an event should be processed or not.</p>
 <pre>    ==, &gt;=, &lt;=, &gt;, &lt;, &amp;, |, &amp;&amp; and ||</pre>  <pre>The above are usually safe to use to compare fields.</pre> <p><b>--no-filter</b></p>
<p>Do not filter out the trace-cmd threads. By default, the threads are filtered out to not be traced by events. This option will have the trace-cmd threads also be traced.</p>
<p><b>-R</b> <i>trigger</i></p>
<p>Specify a trigger for the previous event. This must come after a <b>-e</b>. This will add a given trigger to the given event. To only enable the trigger and not the event itself, then place the event after the <b>-v</b> option.</p> <pre>See Documentation/trace/events.txt in the Linux kernel source for more
information on triggers.</pre> <p><b>-v</b></p>
<p>This will cause all events specified after it on the command line to not be traced. This is useful for selecting a subsystem to be traced but to leave out various events. For Example: &quot;-e sched -v -e &quot;*stat\*&quot;&quot; will enable all events in the sched subsystem except those that have &quot;stat&quot; in their names.</p> <pre>Note: the *-v* option was taken from the way grep(1) inverts the following
matches.</pre> <p><b>-F</b></p>
<p>This will filter only the executable that is given on the command line. If no command is given, then it will filter itself (pretty pointless). Using <b>-F</b> will let you trace only events that are caused by the given command.</p>
<p><b>-P</b> <i>pid</i></p>
<p>Similar to <b>-F</b> but lets you specify a process ID to trace.</p>
<p><b>-c</b></p>
<p>Used with either <b>-F</b> (or <b>-P</b> if kernel supports it) to trace the process' children too.</p>
<p><b>--user</b></p>
<p>Execute the specified <b>command</b> as given user.</p>
<p><b>-C</b> <i>clock</i></p>
<p>Set the trace clock to &quot;clock&quot;.</p> <pre>Use trace-cmd(1) list -C to see what clocks are available.</pre> <p><b>-o</b> <i>output-file</i></p>
<p>By default, trace-cmd report will create a <i>trace.dat</i> file. You can specify a different file to write to with the <b>-o</b> option.</p>
<p><b>-l</b> <i>function-name</i></p>
<p>This will limit the <i>function</i> and <i>function_graph</i> tracers to only trace the given function name. More than one <b>-l</b> may be specified on the command line to trace more than one function. This supports both full <a href="/docs/linux/man/3-regex/">regex</a>(3) parsing, or basic glob parsing. If the filter has only alphanumeric, <i>_</i>, <i>*</i>, <i>?</i> and <i>.</i> characters, then it will be parsed as a basic glob. to force it to be a regex, prefix the filter with <i>^</i> or append it with <i>$</i> and it will then be parsed as a regex.</p>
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
<p><b>-s</b> <i>interval</i></p>
<p>The processes that trace-cmd creates to record from the ring buffer need to wake up to do the recording. Setting the <i>interval</i> to zero will cause the processes to wakeup every time new data is written into the buffer. But since Ftrace is recording kernel activity, the act of this processes going back to sleep may cause new events into the ring buffer which will wake the process back up. This will needlessly add extra data into the ring buffer.</p> <pre>The 'interval' metric is microseconds. The default is set to 1000 (1 ms).
This is the time each recording process will sleep before waking up to
record any new data that was written to the ring buffer.</pre> <p><b>-r</b> <i>priority</i></p>
<p>The priority to run the capture threads at. In a busy system the trace capturing threads may be staved and events can be lost. This increases the priority of those threads to the real time (FIFO) priority. But use this option with care, it can also change the behaviour of the system being traced.</p>
<p><b>-b</b> <i>size</i></p>
<p>This sets the ring buffer size to <i>size</i> kilobytes. Because the Ftrace ring buffer is per CPU, this size is the size of each per CPU ring buffer inside the kernel. Using &quot;-b 10000&quot; on a machine with 4 CPUs will make Ftrace have a total buffer size of 40 Megs.</p>
<p><b>--subbuf-size</b></p>
<p>The Linux kernel tracing ring buffer is broken up into sub-buffers. These sub-buffers are typically the size of the architecture &quot;page-size&quot;. (4096 or x86). An event can only be as big as the data portion of a sub-buffer, but in most cases that’s not an issue. But the time the writer takes to switch from one sub-buffer to the next has a bit more overhead than adding events within the sub-buffer. By increasing its size, it will allow bigger events (although that is seldom an issue) but also speed up the tracing itself.</p> <pre>The downside of larger sub-buffers is that a &quot;read&quot; of the ring buffer
will pull the sub-buffer size out of the ring buffer and replace it
with a new sub-buffer. This may not have any real impact, but it may
change the behavior slightly. Or it may not!</pre> <p><b>-B</b> <i>buffer-name</i></p>
<p>If the kernel supports multiple buffers, this will add a buffer with the given name. If the buffer name already exists, that buffer is just reset and will not be deleted at the end of record execution. If the buffer is created, it will be removed at the end of execution (unless the <b>-k</b> is set, or <i>start</i> command was used).</p> <pre>After a buffer name is stated, all events added after that will be
associated with that buffer. If no buffer is specified, or an event
is specified before a buffer name, it will be associated with the
main (toplevel) buffer.</pre>  <pre>trace-cmd record -e sched -B block -e block -B time -e timer sleep 1</pre>  <pre>The above is will enable all sched events in the main buffer. It will
then create a 'block' buffer instance and enable all block events within
that buffer. A 'time' buffer instance is created and all timer events
will be enabled for that event.</pre> <p><b>-m</b> <i>size</i></p>
<p>The max size in kilobytes that a per cpu buffer should be. Note, due to rounding to page size, the number may not be totally correct. Also, this is performed by switching between two buffers that are half the given size thus the output may not be of the given size even if much more was written.</p> <pre>Use this to prevent running out of diskspace for long runs.</pre> <p><b>-M</b> <i>cpumask</i></p>
<p>Set the cpumask for to trace. It only affects the last buffer instance given. If supplied before any buffer instance, then it affects the main buffer. The value supplied must be a hex number.</p> <pre>trace-cmd record -p function -M c -B events13 -e all -M 5</pre>  <pre>If the -M is left out, then the mask stays the same. To enable all
CPUs, pass in a value of '-1'.</pre> <p><b>-k</b></p>
<p>By default, when trace-cmd is finished tracing, it will reset the buffers and disable all the tracing that it enabled. This option keeps trace-cmd from disabling the tracer and resetting the buffer. This option is useful for debugging trace-cmd.</p> <pre>Note: usually trace-cmd will set the &quot;tracing_on&quot; file back to what it
was before it was called. This option will leave that file set to zero.</pre> <p><b>-K</b></p>
<p>By default, when before trace-cmd starts recording, it will reset the buffers and clear events as well as any triggers and such. This option keeps trace-cmd from doing that. It is similar to <b>trace-cmd set</b> but still records data.</p>
<p><b>-i</b></p>
<p>By default, if an event is listed that trace-cmd does not find, it will exit with an error. This option will just ignore events that are listed on the command line but are not found on the system.</p>
<p><b>-N</b> <i>host:port</i></p>
<p>If another machine is running &quot;trace-cmd listen&quot;, this option is used to have the data sent to that machine with UDP packets. Instead of writing to an output file, the data is sent off to a remote box. This is ideal for embedded machines with little storage, or having a single machine that will keep all the data in a single repository.</p> <pre>Note: This option is not supported with latency tracer plugins:
  wakeup, wakeup_rt, irqsoff, preemptoff and preemptirqsoff</pre> <p><b>-V</b> <i>cid:port</i></p>
<p>If recording on a guest VM and the host is running <b>trace-cmd listen</b> with the <b>-V</b> option as well, or if this is recording on the host, and a guest in running <b>trace-cmd listen</b> with the <b>-V</b> option, then connect to the listener (the same as connecting with the <b>-N</b> option via the network). This has the same limitations as the <b>-N</b> option above with respect to latency tracer plugins.</p>
<p><b>-t</b></p>
<p>This option is used with <b>-N</b>, when there’s a need to send the live data with TCP packets instead of UDP. Although TCP is not nearly as fast as sending the UDP packets, but it may be needed if the network is not that reliable, the amount of data is not that intensive, and a guarantee is needed that all traced information is transfered successfully.</p>
<p><b>-q</b> | <b>--quiet</b></p>
<p>For use with recording an application. Suppresses normal output (except for errors) to allow only the application’s output to be displayed.</p>
<p><b>--date</b></p>
<p>With the <b>--date</b> option, &quot;trace-cmd&quot; will write timestamps into the trace buffer after it has finished recording. It will then map the timestamp to gettimeofday which will allow wall time output from the timestamps reading the created <i>trace.dat</i> file.</p>
<p><b>--max-graph-depth</b> <i>depth</i></p>
<p>Set the maximum depth the function_graph tracer will trace into a function. A value of one will only show where userspace enters the kernel but not any functions called in the kernel. The default is zero, which means no limit.</p>
<p><b>--cmdlines-size</b> <i>size</i></p>
<p>Set the number of entries the kernel tracing file &quot;saved_cmdlines&quot; can contain. This file is a circular buffer which stores the mapping between cmdlines and PIDs. If full, it leads to unresolved cmdlines (&quot;&lt;...&gt;&quot;) within the trace. The kernel default value is 128.</p>
<p><b>--module</b> <i>module</i></p>
<p>Filter a module’s name in function tracing. It is equivalent to adding <i>:mod:module</i> after all other functions being filtered. If no other function filter is listed, then all modules functions will be filtered in the filter.</p> <pre>'--module snd'  is equivalent to  '-l :mod:snd'</pre>  <pre>'--module snd -l &quot;*jack*&quot;' is equivalent to '-l &quot;*jack*:mod:snd&quot;'</pre>  <pre>'--module snd -n &quot;*&quot;' is equivalent to '-n :mod:snd'</pre> <p><b>--proc-map</b></p>
<p>Save the traced process address map into the trace.dat file. The traced processes can be specified using the option <b>-P</b>, or as a given <i>command</i>.</p>
<p><b>--profile</b></p>
<p>With the <b>--profile</b> option, &quot;trace-cmd&quot; will enable tracing that can be used with <a href="/docs/linux/man/1-trace-cmd-report/">trace-cmd-report</a>(1) --profile option. If a tracer <b>-p</b> is not set, and function graph depth is supported by the kernel, then the function_graph tracer will be enabled with a depth of one (only show where userspace enters into the kernel). It will also enable various tracepoints with stack tracing such that the report can show where tasks have been blocked for the longest time.</p> <pre>See trace-cmd-profile(1) for more details and examples.</pre> <p><b>-G</b></p>
<p>Set interrupt (soft and hard) events as global (associated to CPU instead of tasks). Only works for --profile.</p>
<p><b>-H</b> <i>event-hooks</i></p>
<p>Add custom event matching to connect any two events together. When not used with <b>--profile</b>, it will save the parameter and this will be used by trace-cmd report --profile, too. That is:</p> <pre>trace-cmd record -H hrtimer_expire_entry,hrtimer/hrtimer_expire_exit,hrtimer,sp
trace-cmd report --profile</pre>  <pre>Will profile hrtimer_expire_entry and hrtimer_expire_ext times.</pre>  <pre>See trace-cmd-profile(1) for format.</pre> <p><b>-S</b></p>
<p>(for --profile only) Only enable the tracer or events speficied on the command line. With this option, the function_graph tracer is not enabled, nor are any events (like sched_switch), unless they are specifically specified on the command line (i.e. -p function -e sched_switch -e sched_wakeup)</p>
<p><b>--temp</b> <i>directory</i></p>
<p>When <b>trace-cmd</b> is recording the trace, it records the per CPU data into a separate file for each CPU. At the end of the trace, these files are concatenated onto the final trace.dat file. If the final file is on a network file system, it may not be appropriate to copy these temp files into the same location. <b>--temp</b> can be used to tell <b>trace-cmd</b> where those temp files should be created.</p>
<p><b>--ts-offset offset</b></p>
<p>Add an offset for the timestamp in the trace.dat file. This will add a offset option into the trace.dat file such that a trace-cmd report will offset all the timestamps of the events by the given offset. The offset is in raw units. That is, if the event timestamps are in nanoseconds the offset will also be in nanoseconds even if the displayed units are in microseconds.</p>
<p><b>--tsync-interval</b></p>
<p>Set the loop interval, in ms, for timestamps synchronization with guests: If a negative number is specified, timestamps synchronization is disabled If 0 is specified, no loop is performed - timestamps offset is calculated only twice, at the beginning and at the end of the trace. Timestamps synchronization with guests works only if there is support for VSOCK.</p>
<p><b>--tsc2nsec</b></p>
<p>Convert the current clock to nanoseconds, using tsc multiplier and shift from the Linux kernel’s perf interface. This option does not change the trace clock, just assumes that the tsc multiplier and shift are applicable for the selected clock. You may use the &quot;-C tsc2nsec&quot; clock, if not sure what clock to select.</p>
<p><b>--stderr</b></p>
<p>Have output go to stderr instead of stdout, but the output of the command executed will not be changed. This is useful if you want to monitor the output of the command being executed, but not see the output from trace-cmd.</p>
<p><b>--poll</b></p>
<p>Waiting for data to be available on the trace ring-buffers may trigger IPIs. This might generate unacceptable trace noise when tracing low latency or real time systems. The poll option forces trace-cmd to use O_NONBLOCK. Traces are extracted by busy waiting, which will hog the CPUs, so only use when really needed.</p>
<p><b>--name</b></p>
<p>Give a specific name for the current agent being processed. Used after <b>-A</b> to give the guest being traced a name. Useful when using the vsocket ID instead of a name of the guest.</p>
<p><b>--verbose</b>[=<i>level</i>]</p>
<p>Set the log level. Supported log levels are &quot;none&quot;, &quot;critical&quot;, &quot;error&quot;, &quot;warning&quot;, &quot;info&quot;, &quot;debug&quot;, &quot;all&quot; or their identifiers &quot;0&quot;, &quot;1&quot;, &quot;2&quot;, &quot;3&quot;, &quot;4&quot;, &quot;5&quot;, &quot;6&quot;. Setting the log level to specific value enables all logs from that and all previous levels. The level will default to &quot;info&quot; if one is not specified.</p> <pre>Example: enable all critical, error and warning logs</pre>  <pre>trace-cmd record --verbose=warning</pre> <p><b>--file-version</b></p>
<p>Desired version of the output file. Supported versions are 6 or 7.</p>
<p><b>--compression</b></p>
<p>Compression of the trace output file, one of these strings can be passed:</p> <pre>'any'  - auto select the best available compression algorithm</pre>  <pre>'none' - do not compress the trace file</pre>  <pre>'name' - the name of the desired compression algorithms. Available algorithms can be listed with
trace-cmd list -c</pre> <p><b>--proxy</b> <i>vsocket</i></p>
<p>Use a vsocket proxy to reach the agent. Acts the same as <b>-A</b> (for an agent) but will send the proxy connection to the agent. It is expected to run on a privileged guest that the host is aware of (as denoted by the <i>cid</i> in the <b>-P</b> option for the agent).</p>
<p><b>--daemonize</b> Run trace-cmd in the background as a daemon after recording has started. Creates a pidfile at /var/run/trace-cmd-record.pid with the pid of trace-cmd during the recording.</p> <h2>EXAMPLES</h2>
<p>The basic way to trace all events:</p>
 <pre> # trace-cmd record -e all ls &gt; /dev/null
 # trace-cmd report
       trace-cmd-13541 [003] 106260.693809: filemap_fault: address=0x128122 offset=0xce
       trace-cmd-13543 [001] 106260.693809: kmalloc: call_site=81128dd4 ptr=0xffff88003dd83800 bytes_req=768 bytes_alloc=1024 gfp_flags=GFP_KERNEL|GFP_ZERO
              ls-13545 [002] 106260.693809: kfree: call_site=810a7abb ptr=0x0
              ls-13545 [002] 106260.693818: sys_exit_write:       0x1</pre> <p>To use the function tracer with sched switch tracing:</p>
 <pre> # trace-cmd record -p function -e sched_switch ls &gt; /dev/null
 # trace-cmd report
              ls-13587 [002] 106467.860310: function: hrtick_start_fair &lt;-- pick_next_task_fair
              ls-13587 [002] 106467.860313: sched_switch: prev_comm=trace-cmd prev_pid=13587 prev_prio=120 prev_state=R ==&gt; next_comm=trace-cmd next_pid=13583 next_prio=120
       trace-cmd-13585 [001] 106467.860314: function: native_set_pte_at &lt;-- __do_fault
       trace-cmd-13586 [003] 106467.860314: function:             up_read &lt;-- do_page_fault
              ls-13587 [002] 106467.860317: function:             __phys_addr &lt;-- schedule
       trace-cmd-13585 [001] 106467.860318: function: _raw_spin_unlock &lt;-- __do_fault
              ls-13587 [002] 106467.860320: function: native_load_sp0 &lt;-- __switch_to
       trace-cmd-13586 [003] 106467.860322: function: down_read_trylock &lt;-- do_page_fault</pre> <p>Here is a nice way to find what interrupts have the highest latency:</p>
 <pre> # trace-cmd record -p function_graph -e irq_handler_entry  -l do_IRQ sleep 10
 # trace-cmd report
          &lt;idle&gt;-0     [000] 157412.933969: funcgraph_entry:                  |  do_IRQ() {
          &lt;idle&gt;-0     [000] 157412.933974: irq_handler_entry:    irq=48 name=eth0
          &lt;idle&gt;-0     [000] 157412.934004: funcgraph_exit:       + 36.358 us |  }
          &lt;idle&gt;-0     [000] 157413.895004: funcgraph_entry:                  |  do_IRQ() {
          &lt;idle&gt;-0     [000] 157413.895011: irq_handler_entry:    irq=48 name=eth0
          &lt;idle&gt;-0     [000] 157413.895026: funcgraph_exit:                        + 24.014 us |  }
          &lt;idle&gt;-0     [000] 157415.891762: funcgraph_entry:                  |  do_IRQ() {
          &lt;idle&gt;-0     [000] 157415.891769: irq_handler_entry:    irq=48 name=eth0
          &lt;idle&gt;-0     [000] 157415.891784: funcgraph_exit:       + 22.928 us |  }
          &lt;idle&gt;-0     [000] 157415.934869: funcgraph_entry:                  |  do_IRQ() {
          &lt;idle&gt;-0     [000] 157415.934874: irq_handler_entry:    irq=48 name=eth0
          &lt;idle&gt;-0     [000] 157415.934906: funcgraph_exit:       + 37.512 us |  }
          &lt;idle&gt;-0     [000] 157417.888373: funcgraph_entry:                  |  do_IRQ() {
          &lt;idle&gt;-0     [000] 157417.888381: irq_handler_entry:    irq=48 name=eth0
          &lt;idle&gt;-0     [000] 157417.888398: funcgraph_exit:       + 25.943 us |  }</pre> <p>An example of the profile:</p>
 <pre> # trace-cmd record --profile sleep 1
 # trace-cmd report --profile --comm sleep
task: sleep-21611
  Event: sched_switch:R (1) Total: 99442 Avg: 99442 Max: 99442 Min:99442
     &lt;stack&gt; 1 total:99442 min:99442 max:99442 avg=99442
       =&gt; ftrace_raw_event_sched_switch (0xffffffff8105f812)
       =&gt; __schedule (0xffffffff8150810a)
       =&gt; preempt_schedule (0xffffffff8150842e)
       =&gt; ___preempt_schedule (0xffffffff81273354)
       =&gt; cpu_stop_queue_work (0xffffffff810b03c5)
       =&gt; stop_one_cpu (0xffffffff810b063b)
       =&gt; sched_exec (0xffffffff8106136d)
       =&gt; do_execve_common.isra.27 (0xffffffff81148c89)
       =&gt; do_execve (0xffffffff811490b0)
       =&gt; SyS_execve (0xffffffff811492c4)
       =&gt; return_to_handler (0xffffffff8150e3c8)
       =&gt; stub_execve (0xffffffff8150c699)
  Event: sched_switch:S (1) Total: 1000506680 Avg: 1000506680 Max: 1000506680 Min:1000506680
     &lt;stack&gt; 1 total:1000506680 min:1000506680 max:1000506680 avg=1000506680
       =&gt; ftrace_raw_event_sched_switch (0xffffffff8105f812)
       =&gt; __schedule (0xffffffff8150810a)
       =&gt; schedule (0xffffffff815084b8)
       =&gt; do_nanosleep (0xffffffff8150b22c)
       =&gt; hrtimer_nanosleep (0xffffffff8108d647)
       =&gt; SyS_nanosleep (0xffffffff8108d72c)
       =&gt; return_to_handler (0xffffffff8150e3c8)
       =&gt; tracesys_phase2 (0xffffffff8150c304)
  Event: sched_wakeup:21611 (1) Total: 30326 Avg: 30326 Max: 30326 Min:30326
     &lt;stack&gt; 1 total:30326 min:30326 max:30326 avg=30326
       =&gt; ftrace_raw_event_sched_wakeup_template (0xffffffff8105f653)
       =&gt; ttwu_do_wakeup (0xffffffff810606eb)
       =&gt; ttwu_do_activate.constprop.124 (0xffffffff810607c8)
       =&gt; try_to_wake_up (0xffffffff8106340a)</pre> <p>An example of using --daemonize together with guest/host tracing:</p>
 <pre>$ sudo trace-cmd record --daemonize -p nop -e 'sched:sched_process_exec' -A guest -p nop -e net &amp;&amp;
&gt; ping -c 1 10.20.1.2 &amp;&amp;
&gt; sudo start-stop-daemon --stop --signal INT --retry 20 --pidfile /var/run/trace-cmd-record.pid &amp;&amp;
&gt; sudo trace-cmd report -i trace.dat -i trace-guest.dat | head
Negotiated kvm time sync protocol with guest guest
Send SIGINT to pid 3071371 to stop recording
PING 10.20.1.2 (10.20.1.2) 56(84) bytes of data.
64 bytes from 10.20.1.2: icmp_seq=1 ttl=64 time=0.134 ms
--- 10.20.1.2 ping statistics ---
1 packets transmitted, 1 received, 0% packet loss, time 0ms
rtt min/avg/max/mdev = 0.134/0.134/0.134/0.000 ms
CPU0 data recorded at offset=0x14f000
    229 bytes in size (4096 uncompressed)
....
      trace.dat: cpus=28
trace-guest.dat: cpus=1
      trace.dat:           ping-3071450 [013] 1196830.834258: sched_process_exec:     filename=/bin/ping pid=3071450 old_pid=3071450
trace-guest.dat:           &lt;idle&gt;-0     [000] 1196830.835990: napi_gro_receive_entry: dev=eth1 napi_id=0x2002 queue_mapping=1 skbaddr=0xffff95d051a5c400 vlan_tagged=0 vlan_proto=0x0000 vlan_tci=0x0000 protocol=0x0800 ip_summed=0 hash=0x00000000 l4_hash=0 len=84 data_len=0 truesize=768 mac_header_valid=1 mac_header=-14 nr_frags=0 gso_size=0 gso_type=0
trace-guest.dat:           &lt;idle&gt;-0     [000] 1196830.835997: napi_gro_receive_exit:  ret=3
trace-guest.dat:           &lt;idle&gt;-0     [000] 1196830.835998: netif_receive_skb:      dev=eth1 skbaddr=0xffff95d051a5c400x len=84
trace-guest.dat:           &lt;idle&gt;-0     [000] 1196830.836021: net_dev_queue:          dev=eth1 skbaddr=0xffff95d051a5c700x len=98
trace-guest.dat:           &lt;idle&gt;-0     [000] 1196830.836024: net_dev_start_xmit:     dev=eth1 queue_mapping=0 skbaddr=0xffff95d051a5c700 vlan_tagged=0 vlan_proto=0x0000 vlan_tci=0x0000 protocol=0x0800 ip_summed=0 len=98 data_len=0 network_offset=14 transport_offset_valid=1 transport_offset=34 tx_flags=0 gso_size=0 gso_segs=0 gso_type=0
trace-guest.dat:           &lt;idle&gt;-0     [000] 1196830.836069: net_dev_xmit:           dev=eth1 skbaddr=0xffff95d051a5c700 len=98 rc=0
      trace.dat:           sudo-3071451 [015] 1196830.838262: sched_process_exec:     filename=/usr/bin/sudo pid=3071451 old_pid=3071451</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1), <a href="/docs/linux/man/1-trace-cmd-report/">trace-cmd-report</a>(1), <a href="/docs/linux/man/1-trace-cmd-start/">trace-cmd-start</a>(1), <a href="/docs/linux/man/1-trace-cmd-stop/">trace-cmd-stop</a>(1), <a href="/docs/linux/man/1-trace-cmd-extract/">trace-cmd-extract</a>(1), <a href="/docs/linux/man/1-trace-cmd-reset/">trace-cmd-reset</a>(1), <a href="/docs/linux/man/1-trace-cmd-split/">trace-cmd-split</a>(1), <a href="/docs/linux/man/1-trace-cmd-list/">trace-cmd-list</a>(1), <a href="/docs/linux/man/1-trace-cmd-listen/">trace-cmd-listen</a>(1), <a href="/docs/linux/man/1-trace-cmd-profile/">trace-cmd-profile</a>(1)</p> <h2>AUTHOR</h2>
<p>Written by Steven Rostedt, &lt;<b>rostedt@goodmis.org</b>[1]&gt;</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/utils/trace-cmd/trace-cmd.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2010 Red Hat, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
