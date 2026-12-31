---

title: "trace-cmd-report(1)"
name: "trace-cmd-report"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trace-cmd-report/"
description: "trace-cmd-report – show in ASCII a trace created by trace-cmd record"
---

<p>trace-cmd-report – show in ASCII a trace created by trace-cmd record</p> <h2>SYNOPSIS</h2>
<pre><code>trace-cmd report [OPTIONS] [input-file [input-file ...]]</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1) report command will output a human readable report of a trace created by trace-cmd record.</p> <h2>OPTIONS</h2>
<p><b>-i</b> <i>input-file</i></p>
<p>By default, trace-cmd report will read the file <i>trace.dat</i>. But the <b>-i</b> option open up the given <i>input-file</i> instead. Note, the input file may also be specified as the last item on the command line.</p>
<p><b>-e</b></p>
<p>This outputs the endianess of the file. trace-cmd report is smart enough to be able to read big endian files on little endian machines, and vise versa.</p>
<p><b>-f</b></p>
<p>This outputs the list of all functions that have been mapped in the trace.dat file. Note, this list may contain functions that may not appear in the trace, as it is the list of mappings to translate function addresses into function names.</p>
<p><b>-P</b></p>
<p>This outputs the list of &quot;trace_printk()&quot; data. The raw trace data points to static pointers in the kernel. This must be stored in the trace.dat file.</p>
<p><b>-E</b></p>
<p>This lists the possible events in the file (but this list is not necessarily the list of events in the file).</p>
<p><b>--events</b></p>
<p>This will list the event formats that are stored in the trace.dat file.</p>
<p><b>--event</b> regex</p>
<p>This will print events that match the given regex. If a colon is specified, then the characters before the colon will be used to match the system and the characters after the colon will match the event.</p> <pre>trace-cmd report --event sys:read</pre>  <pre>The above will only match events where the system name contains &quot;sys&quot;
and the event name contains &quot;read&quot;.</pre>  <pre>trace-cmd report --event read</pre>  <pre>The above will match all events that contain &quot;read&quot; in its name. Also it
may list all events of a system that contains &quot;read&quot; as well.</pre> <p><b>--check-events</b></p>
<p>This will parse the event format strings that are stored in the trace.dat file and return whether the formats can be parsed correctly. It will load plugins unless <b>-N</b> is specified.</p>
<p><b>-t</b></p>
<p>Print the full timestamp. The timestamps in the data file are usually recorded to the nanosecond. But the default display of the timestamp is only to the microsecond. To see the full timestamp, add the <b>-t</b> option.</p>
<p><b>-F</b> <i>filter</i></p>
<p>Add a filter to limit what events are displayed. Filters defined after an input file (specified with <b>-i</b>) only apply to that input file. Filters provided before any input file is given are considered global and apply to all input files.</p> <pre>The format of the filter is:</pre>  <pre>    &lt;events&gt; ':' &lt;filter&gt;
    &lt;events&gt; = SYSTEM'/'EVENT  | SYSTEM | EVENT | &lt;events&gt; ',' &lt;events&gt;
    &lt;filter&gt; = EVENT_FIELD &lt;op&gt; &lt;value&gt; | &lt;filter&gt; '&amp;&amp;' &lt;filter&gt; |
               &lt;filter&gt; '||' &lt;filter&gt; | '(' &lt;filter&gt; ')' | '!' &lt;filter&gt;
    &lt;op&gt; = '==' | '!=' | '&gt;=' | '&lt;=' | '&gt;' | '&lt;' | '&amp;' | '|' | '^' |
           '+' | '-' | '*' | '/' | '%'
    &lt;value&gt; = NUM | STRING | EVENT_FIELD</pre>  <pre>SYSTEM is the name of the system to filter on. If the EVENT is left out,
then it applies to all events under the SYSTEM. If only one string is used
without the '/' to deliminate between SYSTEM and EVENT, then the filter
will be applied to all systems and events that match the given string.</pre>  <pre>Whitespace is ignored, such that &quot;sched:next_pid==123&quot; is equivalent to
&quot;sched : next_pid == 123&quot;.</pre>  <pre>STRING is defined with single or double quotes (single quote must end with
single quote, and double with double). Whitespace within quotes are not
ignored.</pre>  <pre>The representation of a SYSTEM or EVENT may also be a regular expression
as defined by 'regcomp(3)'.</pre>  <pre>The EVENT_FIELD is the name of the field of an event that is being
filtered. If the event does not contain the EVENT_FIELD, that part of the
equation will be considered false.</pre>  <pre>    -F 'sched : bogus == 1 || common_pid == 2'</pre>  <pre>The &quot;bogus == 1&quot; will always evaluate to FALSE because no event has a
field called &quot;bogus&quot;, but the &quot;common_pid == 2&quot; will still be evaluated
since all events have the field &quot;common_pid&quot;. Any &quot;sched&quot; event that was
traced by the process with the PID of 2 will be shown.</pre>  <pre>Note, the EVENT_FIELD is the field name as shown by an events format
(as displayed with *--events*), and not what is found in the output.
If the output shows &quot;ID:foo&quot; but the field that &quot;foo&quot; belongs to was
called &quot;name&quot; in the event format, then &quot;name&quot; must be used in the filter.
The same is true about values. If the value that is displayed is converted
by to a string symbol, the filter checks the original value and not the
value displayed. For example, to filter on all tasks that were in the
running state at a context switch:</pre>  <pre>    -F 'sched/sched_switch : prev_state==0'</pre>  <pre>Although the output displays 'R', having 'prev_stat==&quot;R&quot;' will not work.</pre>  <pre>Note: You can also specify 'COMM' as an EVENT_FIELD. This will use the
task name (or comm) of the record to compare. For example, to filter out
all of the &quot;trace-cmd&quot; tasks:</pre>  <pre>    -F '.*:COMM != &quot;trace-cmd&quot;'</pre> <p><b>-I</b></p>
<p>Do not print events where the HARDIRQ latency flag is set. This will filter out most events that are from interrupt context. Note, it may not filter out function traced functions that are in interrupt context but were called before the kernel &quot;in interrupt&quot; flag was set.</p>
<p><b>-S</b></p>
<p>Do not print events where the SOFTIRQ latency flag is set. This will filter out most events that are from soft interrupt context.</p>
<p><b>-v</b></p>
<p>This causes the following filters of <b>-F</b> to filter out the matching events.</p>
 <pre>    -v -F 'sched/sched_switch : prev_state == 0'</pre>  <pre>Will not display any sched_switch events that have a prev_state of 0.
Removing the *-v* will only print out those events.</pre> <p><b>-T</b></p>
<p>Test the filters of -F. After processing a filter string, the resulting filter will be displayed for each event. This is useful for using a filter for more than one event where a field may not exist in all events. Also it can be used to make sure there are no misspelled event field names, as they will simply be ignored. <b>-T</b> is ignored if <b>-F</b> is not specified.</p>
<p><b>-V</b></p>
<p>Show verbose messages (see <b>--verbose</b> but only for the numbers)</p>
<p><b>-L</b></p>
<p>This will not load system wide plugins. It loads &quot;local only&quot;. That is what it finds in the ~/.trace-cmd/plugins directory.</p>
<p><b>-N</b></p>
<p>This will not load any plugins.</p>
<p><b>-n</b> <i>event-re</i></p>
<p>This will cause all events that match the option to ignore any registered handler (by the plugins) to print the event. The normal event will be printed instead. The <i>event-re</i> is a regular expression as defined by <i><a href="/docs/linux/man/3-regcomp/">regcomp</a>(3)</i>.</p>
<p><b>--profile</b></p>
<p>With the <b>--profile</b> option, &quot;trace-cmd report&quot; will process all the events first, and then output a format showing where tasks have spent their time in the kernel, as well as where they are blocked the most, and where wake up latencies are.</p> <pre>See trace-cmd-profile(1) for more details and examples.</pre> <p><b>-G</b></p>
<p>Set interrupt (soft and hard) events as global (associated to CPU instead of tasks). Only works for --profile.</p>
<p><b>-H</b> <i>event-hooks</i></p>
<p>Add custom event matching to connect any two events together.</p> <pre>See trace-cmd-profile(1) for format.</pre> <p><b>-R</b></p>
<p>This will show the events in &quot;raw&quot; format. That is, it will ignore the event’s print formatting and just print the contents of each field.</p>
<p><b>-r</b> <i>event-re</i></p>
<p>This will cause all events that match the option to print its raw fields. The <i>event-re</i> is a regular expression as defined by <i><a href="/docs/linux/man/3-regcomp/">regcomp</a>(3)</i>.</p>
<p><b>-l</b></p>
<p>This adds a &quot;latency output&quot; format. Information about interrupts being disabled, soft irq being disabled, the &quot;need_resched&quot; flag being set, preempt count, and big kernel lock are all being recorded with every event. But the default display does not show this information. This option will set display this information with 6 characters. When one of the fields is zero or N/A a '.\' is shown.</p>
 <pre>      &lt;idle&gt;-0       0d.h1. 106467.859747: function:             ktime_get &lt;-- tick_check_idle</pre>  <pre>The 0d.h1. denotes this information.</pre>  <pre>It starts with a number. This represents the CPU number that the event occurred
on.</pre>  <pre>The second character is one of the following:</pre>  <pre>'d' - Interrupts are disabled
'.' - Interrupts are enabled
'X' - Has flags that are not yet known by trace-cmd</pre>  <pre>The third character is the &quot;need rescheduling&quot; flag.</pre>  <pre>'N' - A schedule is set to take place
'.' - No scheduling is set</pre>  <pre>The fourth character represents the context the event was in when it triggered</pre>  <pre>'h' - Hard interrupt context
's' - Soft interrupt context
'H' - Hard interrupt context that interrupted a soft interrupt
'.' - Normal context</pre>  <pre>The next is a number (should be less than 10), that represents the preemption
depth (the number of times preempt_disable() is called without preempt_enable()).
'.' means preemption is enabled.</pre>  <pre>On some systems, &quot;migrate disable&quot; may exist, in which case a number will be
shown for that, or '.' meaning migration is enabled.</pre>  <pre>If lockdep in enabled on the system, then the number represents the depth of
locks that are held when the event triggered. '.' means no locks are held.</pre> <p><b>-w</b></p>
<p>If both the <i>sched_switch</i> and <i>sched_wakeup</i> events are enabled, then this option will report the latency between the time the task was first woken, and the time it was scheduled in.</p>
<p><b>-q</b></p>
<p>Quiet non critical warnings.</p>
<p><b>-O</b></p>
<p>Pass options to the trace-cmd plugins that are loaded.</p> <pre>-O plugin:var=value</pre>  <pre>The 'plugin:' and '=value' are optional. Value may be left off for options
that are boolean. If the 'plugin:' is left off, then any variable that matches
in all plugins will be set.</pre>  <pre>Example:  -O fgraph:tailprint</pre> <p><b>--cpu</b> &lt;cpu list&gt;</p>
<p>List of CPUs, separated by &quot;,&quot; or &quot;:&quot;, used for filtering the events. A range of CPUs can be specified using &quot;cpuX-cpuY&quot; notation, where all CPUs in the range between cpuX and cpuY will be included in the list. The order of CPUs in the list must be from lower to greater.</p> <pre>Example:  &quot;--cpu 0,3&quot; - show events from CPUs 0 and 3
          &quot;--cpu 2-4&quot; - show events from CPUs 2, 3 and 4</pre> <p><b>--cpus</b></p>
<p>List the CPUs that have data in the trace file then exit.</p>
<p><b>--first-event</b></p>
<p>Show the timestamp of the first event of all CPUs that have data.</p>
<p><b>--last-event</b></p>
<p>Show the timestamp of the last event of all CPUs that have data.</p>
<p><b>--stat</b></p>
<p>If the trace.dat file recorded the final stats (outputed at the end of record) the <b>--stat</b> option can be used to retrieve them.</p>
<p><b>--uname</b></p>
<p>If the trace.dat file recorded uname during the run, this will retrieve that information.</p>
<p><b>--version</b></p>
<p>If the trace.dat file recorded the version of the executable used to create it, report that version.</p>
<p><b>--ts-offset</b> offset</p>
<p>Add (or subtract if negative) an offset for all timestamps of the previous data file specified with <b>-i</b>. This is useful to merge sort multiple trace.dat files where the difference in the timestamp is known. For example if a trace is done on a virtual guest, and another trace is done on the host. If the host timestamp is 1000 units ahead of the guest, the following can be done:</p> <pre>trace-cmd report -i host.dat --ts-offset -1000 -i guest.dat</pre>  <pre>This will subtract 1000 timestamp units from all the host events as it merges
with the guest.dat events. Note, the units is for the raw units recorded in
the trace. If the units are nanoseconds, the addition (or subtraction) from
the offset will be nanoseconds even if the displayed units are microseconds.</pre> <p><b>--ts2secs</b> HZ</p>
<p>Convert the current clock source into a second (nanosecond resolution) output. When using clocks like x86-tsc, if the frequency is known, by passing in the clock frequency, this will convert the time to seconds.</p> <pre>This option affects any trace.dat file given with *-i* proceeding it.
If this option comes before any *-i* option, then that value becomes
the default conversion for all other trace.dat files. If another
--ts2secs option appears after a *-i* trace.dat file, than that option
will override the default value.</pre>  <pre>Example: On a 3.4 GHz machine</pre>  <pre>trace-cmd record -p function -C x86-tsc</pre>  <pre>trace-cmd report --ts2ns 3400000000</pre>  <pre>The report will convert the cycles timestamps into a readable second
display. The default display resolution is microseconds, unless *-t*
is used.</pre>  <pre>The value of --ts-offset must still be in the raw timestamp units, even
with this option. The offset will be converted as well.</pre> <p><b>--ts-diff</b></p>
<p>Show the time differences between events. The difference will appear in parenthesis just after the timestamp.</p>
<p><b>--ts-check</b></p>
<p>Make sure no timestamp goes backwards, and if it does, print out a warning message of the fact.</p>
<p><b>--nodate</b></p>
<p>Ignore converting the timestamps to the date set by <b>trace-cmd record</b>(3) --date option.</p>
<p><b>--raw-ts</b></p>
<p>Display raw timestamps, without any corrections.</p>
<p><b>--align-ts</b></p>
<p>Display timestamps aligned to the first event.</p>
<p><b>--verbose</b>[=<i>level</i>]</p>
<p>Set the log level. Supported log levels are &quot;none&quot;, &quot;crit&quot;, &quot;err&quot;, &quot;warn&quot;, &quot;info&quot;, &quot;debug&quot;, &quot;all&quot; or their identifiers &quot;0&quot;, &quot;1&quot;, &quot;2&quot;, &quot;3&quot;, &quot;4&quot;, &quot;5&quot;, &quot;6&quot;. Setting the log level to specific value enables all logs from that and all previous levels. The level will default to &quot;info&quot; if one is not specified.</p> <pre>Example: enable all critical, error and warning logs</pre>  <pre>trace-cmd report --verbose=warning</pre> <h2>EXAMPLES</h2>
<p>Using a trace.dat file that was created with:</p>
 <pre>    # trace-cmd record -p function -e all sleep 5</pre> <p>The default report shows:</p>
 <pre> # trace-cmd report
cpus=8
           sleep-89142 [001] ...1. 162573.215752: function:             mutex_unlock
           sleep-89142 [001] ...1. 162573.215754: function:             __mutex_unlock_slowpath
           sleep-89142 [001] ..... 162573.215755: lock_release:         0xffffffff855e7448 trace_types_lock
           sleep-89142 [001] ..... 162573.215757: lock_release:         0xffff892a01b54420 sb_writers
           sleep-89142 [001] ...1. 162573.215757: function:             preempt_count_add
           sleep-89142 [001] ...1. 162573.215758: preempt_disable:      caller=vfs_write+0x147 parent=vfs_write+0x147
           sleep-89142 [001] ...2. 162573.215758: function:             rcu_read_lock_any_held
           sleep-89142 [001] ...2. 162573.215759: function:                rcu_lockdep_current_cpu_online
           sleep-89142 [001] ...2. 162573.215759: function:             preempt_count_sub
           sleep-89142 [001] ...1. 162573.215760: preempt_enable:       caller=vfs_write+0x176 parent=vfs_write+0x176
           sleep-89142 [001] ...1. 162573.215761: function:             __f_unlock_pos
           sleep-89142 [001] ...1. 162573.215761: function:             mutex_unlock
[...]</pre> <p>The note on the third column:</p>
 <pre>           sleep-89998 [002] ...1. 223087.004011: lock_acquire:         0xffff892b7cf32c20 lock
           sleep-89998 [002] ...1. 223087.004011: lock_acquire:         0xffffffff85517f00 read rcu_read_lock
          &lt;idle&gt;-0     [005] dNh2. 223087.004012: sched_wakeup:         trace-cmd:89992 [120] CPU:005
           sleep-89998 [002] ...1. 223087.004012: lock_acquire:         0xffffffff85517f00 read rcu_read_lock
           sleep-89998 [002] ...1. 223087.004013: lock_release:         0xffffffff85517f00 rcu_read_lock</pre> <p>It follows the same as shown in the Linux kernel /sys/kernel/tracing/trace file.</p>
 <pre># cat /sys/kernel/tracing/trace
# tracer: nop
#
# entries-in-buffer/entries-written: 0/0   #P:8
#
#                                _-----=&gt; irqs-off/BH-disabled
#                               / _----=&gt; need-resched
#                              | / _---=&gt; hardirq/softirq
#                              || / _--=&gt; preempt-depth
#                              ||| / _-=&gt; migrate-disable
#                              |||| /     delay
#           TASK-PID     CPU#  |||||  TIMESTAMP  FUNCTION
#              | |         |   |||||     |         |</pre> <p>Is the same as explained in the <b>-l</b> option. Where the first position is:</p>
 <pre>'.' - means interrupts and bottom halves enabled
'd' - means interrupts and bottom halves are disabled</pre> <p>The second position:</p>
 <pre>'N' - means that the &quot;NEED_RESCHED&quot; flag is set and the kernel should try to
      schedule as soon as possible.</pre> <p>The third position:</p>
 <pre>'.' - In normal/schedulable context
's' - In soft interrupt context
'h' - In hard interrupt context
'H' - in hard interrupt context that interrupted a soft interrupt</pre> <p>The forth position is the preempt count depth:</p>
 <pre>'pass:[.]' - preemption is enabled
'#' - the depth of preemption disabled (nested)</pre> <p>The fifth column is the migration disabled counter:</p>
 <pre>'.' - migration is enabled
'#' - the depth of migration being disabled (nested)</pre> <p>To see everything but the function traces:</p>
 <pre> # trace-cmd report -v -F 'function'
cpus=8
           sleep-89142 [001] ..... 162573.215755: lock_release:         0xffffffff855e7448 trace_types_lock
           sleep-89142 [001] ..... 162573.215757: lock_release:         0xffff892a01b54420 sb_writers
           sleep-89142 [001] ...1. 162573.215758: preempt_disable:      caller=vfs_write+0x147 parent=vfs_write+0x147
           sleep-89142 [001] ...1. 162573.215760: preempt_enable:       caller=vfs_write+0x176 parent=vfs_write+0x176
           sleep-89142 [001] ..... 162573.215762: lock_release:         0xffff892a19601ac8 &amp;f-&gt;f_pos_lock
           sleep-89142 [001] ..... 162573.215764: sys_exit:             NR 1 = 1
           sleep-89142 [001] ..... 162573.215766: sys_exit_write:       0x1
           sleep-89142 [001] d.... 162573.215767: irq_disable:          caller=syscall_exit_to_user_mode+0x15 parent=0x0
           sleep-89142 [001] d.... 162573.215768: irq_enable:           caller=syscall_exit_to_user_mode+0xed parent=0x0
           sleep-89142 [001] ..... 162573.215773: lock_acquire:         0xffff892a4ad29318 read &amp;mm-&gt;mmap_lock
           sleep-89142 [001] ..... 162573.215775: lock_release:         0xffff892a4ad29318 &amp;mm-&gt;mmap_lock
           sleep-89142 [001] ..... 162573.215778: lock_acquire:         0xffff892a4ad29318 read &amp;mm-&gt;mmap_lock
[...]</pre> <p>To see only the kmalloc calls that were greater than 1000 bytes:</p>
 <pre> # trace-cmd report -F 'kmalloc: bytes_req &gt; 1000'
cpus=8
           sleep-89142 [001] ..... 162573.219401: kmalloc:              (tomoyo_find_next_domain+0x84) call_site=tomoyo_find_next_domain+0x84 ptr=0xffff892a176c0000 bytes_req=4096 bytes_alloc=4096 gfp_flags=0xd40 node=-1 accounted=false
           sleep-89142 [001] ..... 162573.219511: kmalloc:              (tomoyo_realpath_from_path+0x42) call_site=tomoyo_realpath_from_path+0x42 ptr=0xffff892a176c6000 bytes_req=4096 bytes_alloc=4096 gfp_flags=0xc40 node=-1 accounted=false
       trace-cmd-89135 [000] ..... 162573.244301: kmalloc:              (kvmalloc_node_noprof+0x43) call_site=kvmalloc_node_noprof+0x43 ptr=0xffff892a63f84000 bytes_req=8193 bytes_alloc=16384 gfp_flags=0x12dc0 node=-1 accounted=false
       trace-cmd-89135 [000] ..... 162573.244471: kmalloc:              (kvmalloc_node_noprof+0x43) call_site=kvmalloc_node_noprof+0x43 ptr=0xffff892a63f84000 bytes_req=8193 bytes_alloc=16384 gfp_flags=0x12dc0 node=-1 accounted=false
       trace-cmd-89134 [007] ..... 162573.267148: kmalloc:              (kvmalloc_node_noprof+0x43) call_site=kvmalloc_node_noprof+0x43 ptr=0xffff892a628d4000 bytes_req=8193 bytes_alloc=16384 gfp_flags=0x12dc0 node=-1 accounted=false
       trace-cmd-89134 [007] ..... 162573.267403: kmalloc:              (kvmalloc_node_noprof+0x43) call_site=kvmalloc_node_noprof+0x43 ptr=0xffff892a628d4000 bytes_req=8193 bytes_alloc=16384 gfp_flags=0x12dc0 node=-1 accounted=false
       trace-cmd-89141 [002] ..... 162573.290583: kmalloc:              (kvmalloc_node_noprof+0x43) call_site=kvmalloc_node_noprof+0x43 ptr=0xffff892a12d3c000 bytes_req=8193 bytes_alloc=16384 gfp_flags=0x12dc0 node=-1 accounted=false
       trace-cmd-89141 [002] ..... 162573.290754: kmalloc:              (kvmalloc_node_noprof+0x43) call_site=kvmalloc_node_noprof+0x43 ptr=0xffff892a12d3c000 bytes_req=8193 bytes_alloc=16384 gfp_flags=0x12dc0 node=-1 accounted=false
       trace-cmd-89139 [004] ..... 162573.784636: kmalloc:              (kvmalloc_node_noprof+0x43) call_site=kvmalloc_node_noprof+0x43 ptr=0xffff892a63d70000 bytes_req=8193 bytes_alloc=16384 gfp_flags=0x12dc0 node=-1 accounted=false
[...]</pre> <p>To see wakeups and sched switches that left the previous task in the running state:</p>
 <pre> # trace-cmd report -F 'sched: prev_state == 0' -F 'sched_waking'
cpus=8
           sleep-89142 [001] d.h6. 162573.215941: sched_waking:         comm=trace-cmd pid=89135 prio=120 target_cpu=000
          &lt;idle&gt;-0     [000] dNh7. 162573.216219: sched_waking:         comm=trace-cmd pid=89134 prio=120 target_cpu=007
          &lt;idle&gt;-0     [000] d..2. 162573.216423: sched_switch:         swapper/0:0 [120] R ==&gt; trace-cmd:89135 [120]
          &lt;idle&gt;-0     [007] dNh7. 162573.216511: sched_waking:         comm=trace-cmd pid=89141 prio=120 target_cpu=002
          &lt;idle&gt;-0     [007] d..2. 162573.216698: sched_switch:         swapper/7:0 [120] R ==&gt; trace-cmd:89134 [120]
          &lt;idle&gt;-0     [002] dNh7. 162573.216776: sched_waking:         comm=trace-cmd pid=89136 prio=120 target_cpu=001
          &lt;idle&gt;-0     [002] d..2. 162573.216951: sched_switch:         swapper/2:0 [120] R ==&gt; trace-cmd:89141 [120]
           sleep-89142 [001] d.s3. 162573.231260: sched_waking:         comm=rcu_preempt pid=17 prio=120 target_cpu=002
          &lt;idle&gt;-0     [002] d..2. 162573.231568: sched_switch:         swapper/2:0 [120] R ==&gt; rcu_preempt:17 [120]
           sleep-89142 [001] d.s2. 162573.240425: sched_waking:         comm=rcu_preempt pid=17 prio=120 target_cpu=002
          &lt;idle&gt;-0     [002] d..2. 162573.240719: sched_switch:         swapper/2:0 [120] R ==&gt; rcu_preempt:17 [120]
           sleep-89142 [001] d.h7. 162573.241983: sched_waking:         comm=trace-cmd pid=89135 prio=120 target_cpu=000</pre> <p>The above needs a little explanation. The filter specifies the &quot;sched&quot; subsystem, which includes all scheduling events. Any event that does not have the format field &quot;prev_state&quot;, will evaluate those expressions as FALSE, and will not produce a match. Only the sched_switch event will match that. The second &quot;-F&quot; will include the sched_waking event.</p>
 <pre>  # trace-cmd report -w -F 'sched_switch, sched_wakeup.*'
[...]
       trace-cmd-89141 [007] d..2. 162583.263060: sched_switch:         trace-cmd:89141 [120] R ==&gt; trace-cmd:89135 [120]
   kworker/u36:1-51219 [000] d..2. 162583.266957: sched_switch:         kworker/u36:1:51219 [120] R ==&gt; kworker/u33:2:49692 [120] Latency: 4024.977 usecs
       trace-cmd-89135 [007] d..2. 162583.267109: sched_switch:         trace-cmd:89135 [120] R ==&gt; trace-cmd:89141 [120]
       trace-cmd-89139 [001] d..2. 162583.267147: sched_switch:         trace-cmd:89139 [120] D ==&gt; swapper/1:0 [120]
   kworker/u36:2-88857 [002] d..2. 162583.267913: sched_switch:         kworker/u36:2:88857 [120] R ==&gt; trace-cmd:89136 [120]
   kworker/u33:2-49692 [000] d..2. 162583.268334: sched_switch:         kworker/u33:2:49692 [120] I ==&gt; kworker/u36:1:51219 [120]
          &lt;idle&gt;-0     [001] dNh4. 162583.268747: sched_wakeup:         sleep:89142 [120] CPU:001
          &lt;idle&gt;-0     [001] d..2. 162583.268833: sched_switch:         swapper/1:0 [120] R ==&gt; sleep:89142 [120] Latency: 85.751 usecs
           sleep-89142 [001] d.h4. 162583.269022: sched_wakeup:         trace-cmd:89139 [120] CPU:001
       trace-cmd-89141 [007] d..2. 162583.271009: sched_switch:         trace-cmd:89141 [120] R ==&gt; trace-cmd:89135 [120]
       trace-cmd-89136 [002] d..2. 162583.271020: sched_switch:         trace-cmd:89136 [120] R ==&gt; kworker/u36:2:88857 [120]
   kworker/u36:2-88857 [002] d..2. 162583.271079: sched_switch:         kworker/u36:2:88857 [120] I ==&gt; trace-cmd:89136 [120]
       trace-cmd-89137 [006] d.h2. 162583.273950: sched_wakeup:         trace-cmd:89133 [120] CPU:006
           sleep-89142 [001] d..2. 162583.274064: sched_switch:         sleep:89142 [120] Z ==&gt; trace-cmd:89139 [120] Latency: 5042.285 usecs
       trace-cmd-89135 [007] d..2. 162583.275043: sched_switch:         trace-cmd:89135 [120] R ==&gt; trace-cmd:89141 [120]
       trace-cmd-89137 [006] d..2. 162583.275158: sched_switch:         trace-cmd:89137 [120] R ==&gt; trace-cmd:89133 [120] Latency: 1207.327 usecs
       trace-cmd-89136 [002] dNh3. 162583.275229: sched_wakeup:         rcu_preempt:17 [120] CPU:002
       trace-cmd-89136 [002] d..2. 162583.275294: sched_switch:         trace-cmd:89136 [120] R ==&gt; rcu_preempt:17 [120] Latency: 65.255 usecs
     rcu_preempt-17    [002] d..2. 162583.275399: sched_switch:         rcu_preempt:17 [120] I ==&gt; trace-cmd:89136 [120]
Average wakeup latency: 20082.580 usecs
Maximum Latency: 1032049.277 usecs at timestamp: 162574.787022
Minimum Latency: 29.023 usecs at timestamp: 162583.189731
RT task timings:
Average wakeup latency: 139.568 usecs
Maximum Latency: 220.583 usecs at timestamp: 162577.347038
Minimum Latency: 75.902 usecs at timestamp: 162577.719121</pre> <p>The above trace produces the wakeup latencies of the tasks. The &quot;sched_switch&quot; event reports each individual latency after writing the event information. At the end of the report, the average wakeup latency is reported, as well as the maxim and minimum latency and the timestamp they happened at. It does this for both normal tasks as well as real-time tasks.</p>
 <pre>  # trace-cmd report -w -F 'sched_switch, sched_wakeup.*: prio &lt; 100 || next_prio &lt; 100'
cpus=8
          &lt;idle&gt;-0     [001] dNh5. 162573.291142: sched_wakeup:         migration/1:23 [0] CPU:001
          &lt;idle&gt;-0     [001] d..2. 162573.291237: sched_switch:         swapper/1:0 [120] R ==&gt; migration/1:23 [0] Latency: 94.643 usecs
       trace-cmd-89141 [002] dNh6. 162573.346785: sched_wakeup:         migration/2:28 [0] CPU:002
       trace-cmd-89141 [002] d..2. 162573.346929: sched_switch:         trace-cmd:89141 [120] R ==&gt; migration/2:28 [0] Latency: 143.971 usecs
       trace-cmd-89134 [003] dNh4. 162573.410852: sched_wakeup:         migration/3:33 [0] CPU:003
       trace-cmd-89134 [003] d..2. 162573.411039: sched_switch:         trace-cmd:89134 [120] R ==&gt; migration/3:33 [0] Latency: 187.640 usecs
          &lt;idle&gt;-0     [004] dNh5. 162573.490944: sched_wakeup:         migration/4:38 [0] CPU:004
          &lt;idle&gt;-0     [004] d..2. 162573.491098: sched_switch:         swapper/4:0 [120] R ==&gt; migration/4:38 [0] Latency: 153.913 usecs
          &lt;idle&gt;-0     [005] dNh5. 162573.574955: sched_wakeup:         migration/5:43 [0] CPU:005
          &lt;idle&gt;-0     [005] d..2. 162573.575107: sched_switch:         swapper/5:0 [120] R ==&gt; migration/5:43 [0] Latency: 152.875 usecs
          &lt;idle&gt;-0     [006] dNh5. 162573.646878: sched_wakeup:         migration/6:48 [0] CPU:006
          &lt;idle&gt;-0     [006] d..2. 162573.646992: sched_switch:         swapper/6:0 [120] R ==&gt; migration/6:48 [0] Latency: 113.788 usecs
       trace-cmd-89140 [002] dNh7. 162577.346818: sched_wakeup:         migration/2:28 [0] CPU:002
       trace-cmd-89140 [002] d..2. 162577.347038: sched_switch:         trace-cmd:89140 [120] R ==&gt; migration/2:28 [0] Latency: 220.583 usecs
       trace-cmd-89134 [003] dNh5. 162577.410869: sched_wakeup:         migration/3:33 [0] CPU:003
       trace-cmd-89141 [005] dNh6. 162577.574792: sched_wakeup:         migration/5:43 [0] CPU:005
       trace-cmd-89141 [005] d..2. 162577.574915: sched_switch:         trace-cmd:89141 [120] R ==&gt; migration/5:43 [0] Latency: 122.648 usecs
       trace-cmd-89136 [007] dNh6. 162577.719045: sched_wakeup:         migration/7:53 [0] CPU:007
       trace-cmd-89136 [007] d..2. 162577.719121: sched_switch:         trace-cmd:89136 [120] R ==&gt; migration/7:53 [0] Latency: 75.902 usecs
       trace-cmd-89140 [005] dNh4. 162581.574827: sched_wakeup:         migration/5:43 [0] CPU:005
       trace-cmd-89140 [005] d..2. 162581.574957: sched_switch:         trace-cmd:89140 [120] R ==&gt; migration/5:43 [0] Latency: 129.717 usecs
   kworker/u46:1-51211 [006] dNh4. 162581.646809: sched_wakeup:         migration/6:48 [0] CPU:006
Average wakeup latency: 139.568 usecs
Maximum Latency: 220.583 usecs at timestamp: 162577.347038
Minimum Latency: 75.902 usecs at timestamp: 162577.719121
RT task timings:
Average wakeup latency: 139.568 usecs
Maximum Latency: 220.583 usecs at timestamp: 162577.347038
Minimum Latency: 75.902 usecs at timestamp: 162577.719121</pre> <p>The above version will only show the wakeups and context switches of Real Time tasks. The <i>prio</i> used inside the kernel starts at 0 for highest priority. That is <i>prio</i> 0 is equivalent to user space real time priority 99, and priority 98 is equivalent to user space real time priority 1. Prios less than 100 represent Real Time tasks. Notice that the total wake up timings are identical to the RT task timings.</p>
<p>An example of the profile:</p>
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
       =&gt; try_to_wake_up (0xffffffff8106340a)</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1), <a href="/docs/linux/man/1-trace-cmd-record/">trace-cmd-record</a>(1), <a href="/docs/linux/man/1-trace-cmd-start/">trace-cmd-start</a>(1), <a href="/docs/linux/man/1-trace-cmd-stop/">trace-cmd-stop</a>(1), <a href="/docs/linux/man/1-trace-cmd-extract/">trace-cmd-extract</a>(1), <a href="/docs/linux/man/1-trace-cmd-reset/">trace-cmd-reset</a>(1), <a href="/docs/linux/man/1-trace-cmd-split/">trace-cmd-split</a>(1), <a href="/docs/linux/man/1-trace-cmd-list/">trace-cmd-list</a>(1), <a href="/docs/linux/man/1-trace-cmd-listen/">trace-cmd-listen</a>(1), <a href="/docs/linux/man/1-trace-cmd-profile/">trace-cmd-profile</a>(1)</p> <h2>AUTHOR</h2>
<p>Written by Steven Rostedt, &lt;<b>rostedt@goodmis.org</b>[1]&gt;</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/utils/trace-cmd/trace-cmd.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2010 Red Hat, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
