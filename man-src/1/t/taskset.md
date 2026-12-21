---

title: "taskset(1)"
name: "taskset"
section: "1"
letter: "t"
url: "/docs/linux/man/1-taskset/"
description: "taskset – set or retrieve a process's CPU affinity"
---

<p>taskset – set or retrieve a process's CPU affinity</p> <h2>SYNOPSIS</h2>
<p>taskset [options] mask command [argument...]</p><p>taskset [options] -p [mask] pid</p><h2>DESCRIPTION</h2>
<p>The <b>taskset</b> command is used to set or retrieve the CPU affinity of a running process given its <i>pid</i>, or to launch a new <i>command</i> with a given CPU affinity. CPU affinity is a scheduler property that &quot;bonds&quot; a process to a given set of CPUs on the system. The Linux scheduler will honor the given CPU affinity and the process will not run on any other CPUs. Note that the Linux scheduler also supports natural CPU affinity: the scheduler attempts to keep processes on the same CPU as long as practical for performance reasons. Therefore, forcing a specific CPU affinity is useful only in certain applications. The affinity of some processes like kernel per-CPU threads cannot be set.</p>
<p>The CPU affinity is represented as a bitmask, with the lowest order bit corresponding to the first logical CPU and the highest order bit corresponding to the last logical CPU. Not all CPUs may exist on a given system but a mask may specify more CPUs than are present. A retrieved mask will reflect only the bits that correspond to CPUs physically on the system. If an invalid mask is given (i.e., one that corresponds to no valid CPUs on the current system) an error is returned. The masks may be specified in hexadecimal (with or without a leading &quot;0x&quot;), or as a CPU list with the <b>--cpu-list</b> option. For example,</p>
<p><b>0x00000001</b></p>
<p>is processor #0,</p>
<p><b>0x00000003</b></p>
<p>is processors #0 and #1,</p>
<p><b>FFFFFFFF</b></p>
<p>is processors #0 through #31,</p>
<p><b>0x32</b></p>
<p>is processors #1, #4, and #5,</p>
<p><b>--cpu-list 0-2,6</b></p>
<p>is processors #0, #1, #2, and #6.</p>
<p><b>--cpu-list 0-10:2</b></p>
<p>is processors #0, #2, #4, #6, #8 and #10. The suffix &quot;:N&quot; specifies stride in the range, for example 0-10:3 is interpreted as 0,3,6,9 list.</p>
<p>When <b>taskset</b> returns, it is guaranteed that the given program has been scheduled to a legal CPU.</p> <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--all-tasks</b></p>
<p>Set or retrieve the CPU affinity of all the tasks (threads) for a given PID.</p>
<p><b>-c</b>, <b>--cpu-list</b></p>
<p>Interpret <i>mask</i> as numerical list of processors instead of a bitmask. Numbers are separated by commas and may include ranges. For example: <b>0,5,8-11</b>.</p>
<p><b>-p</b>, <b>--pid</b></p>
<p>Operate on an existing PID and do not launch a new task. If PID is zero, then operate on the <b>taskset</b> process.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>USAGE</h2>
<p>The default behavior is to run a new command with a given affinity mask:</p>
<p><b>taskset</b> <i>mask</i> <i>command</i> [<i>arguments</i>]</p>
<p>You can also retrieve the CPU affinity of an existing task:</p>
<p><b>taskset -p</b> <i>pid</i></p>
<p>Or set it:</p>
<p><b>taskset -p</b> <i>mask pid</i></p>
<p>When a cpu-list is specified for an existing process, the <b>-p</b> and <b>-c</b> options must be grouped together:</p>
<p><b>taskset -pc</b> <i>cpu-list pid</i></p>
<p>The <b>--cpu-list</b> form is applicable only for launching new commands:</p>
<p><b>taskset --cpu-list</b> <i>cpu-list command</i></p> <h2>PERMISSIONS</h2>
<p>A user can change the CPU affinity of a process belonging to the same user. A user must possess <b>CAP_SYS_NICE</b> to change the CPU affinity of a process belonging to another user. A user can retrieve the affinity mask of any process.</p> <h2>EXIT STATUS</h2>
<p><b>taskset</b> returns 0 in its affinity-getting mode as long as the provided PID exists.</p>
<p><b>taskset</b> returns 0 in its affinity-setting mode as long as the underlying <b><a href="/docs/linux/man/2-sched_setaffinity/">sched_setaffinity</a></b>(2) system call does. The success of the command does not guarantee that the specified thread has actually migrated to the indicated CPU(s), but only that the thread will not migrate to a CPU outside the new affinity mask. For example, the affinity of the kernel thread kswapd can be set, but the thread may not immediately migrate and is not guaranteed to ever do so:</p>
<p>$ ps ax -o comm,psr,pid | grep kswapd <br/> kswapd0 4 82 <br/> $ sudo taskset -p 1 82 <br/> pid 82’s current affinity mask: 1 <br/> pid 82’s new affinity mask: 1 <br/> $ echo $? <br/> 0 <br/> $ ps ax -o comm,psr,pid | grep kswapd <br/> kswapd0 4 82 <br/> $ taskset -p 82 <br/> pid 82’s current affinity mask: 1</p>
<p>In contrast, when the user specifies an illegal affinity, taskset will print an error and return 1:</p>
<p>$ ps ax -o comm,psr,pid | grep ksoftirqd/0 <br/> ksoftirqd/0 0 14 <br/> $ sudo taskset -p 1 14 <br/> pid 14’s current affinity mask: 1 <br/> taskset: failed to set pid 14’s affinity: Invalid argument <br/> $ echo $? <br/> 1</p> <h2>EXAMPLES</h2>
<p>Print the current CPU affinity as a list.</p>
<p>$ taskset -pc 0 <br/> pid 1355988’s current affinity list: 0-47</p> <h2>AUTHORS</h2>
<p>Written by Robert M. Love.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004 Robert M. Love. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chrt/">chrt</a></b>(1), <b><a href="/docs/linux/man/1-nice/">nice</a></b>(1), <b><a href="/docs/linux/man/1-renice/">renice</a></b>(1), <b><a href="/docs/linux/man/2-sched_getaffinity/">sched_getaffinity</a></b>(2), <b><a href="/docs/linux/man/2-sched_setaffinity/">sched_setaffinity</a></b>(2)</p>
<p>See <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7) for a description of the Linux scheduling scheme.</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>taskset</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
