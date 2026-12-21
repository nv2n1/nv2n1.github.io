---

title: "uclampset(1)"
name: "uclampset"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uclampset/"
description: "uclampset – manipulate the utilization clamping attributes of the system or a process"
---

<p>uclampset – manipulate the utilization clamping attributes of the system or a process</p> <h2>SYNOPSIS</h2>
<p>uclampset [options] [-m minimum] [-M maximum] -p PID</p><p>uclampset [options] [-m minimum] [-M maximum] command [argument...]</p><h2>DESCRIPTION</h2>
<p><b>uclampset</b> sets or retrieves the utilization clamping attributes of an existing <i>PID</i>, or runs <i>command</i> with the given attributes.</p>
<p>Utilization clamping is a new feature added in v5.3. It gives a hint to the scheduler about the allowed range of utilization the task should be operating at.</p>
<p>The utilization of the task affects frequency selection and task placement. Only schedutil cpufreq governor understands handling util clamp hints at the time of writing. Consult your kernel docs for further info about other cpufreq governors support.</p>
<p>If you’re running on asymmetric heterogeneous system like Arm’s big.LITTLE. Utilization clamping can help bias task placement. If the task is boosted such that <i>util_min</i> value is higher than the little cores' capacity, then the scheduler will do its best to place it on a big core.</p>
<p>Similarly, if <i>util_max</i> is smaller than or equal the capacity of the little cores, then the scheduler can still choose to place it there even if the actual utilization of the task is at max.</p>
<p>Setting a task’s <i>uclamp_min</i> to a none zero value will effectively boost the task as when it runs it’ll always start from this utilization value.</p>
<p>By setting a task’s <i>uclamp_max</i> below 1024, this will effectively cap the task as when it runs it’ll never be able to go above this utilization value.</p>
<p>The full utilization range is: [0:1024]. The special value -1 is used to reset to system’s default.</p>
<p>Consult latest kernel documentation for more details:</p>
 <pre>https://kernel.org/doc/html/latest/scheduler/sched-util-clamp.html</pre> <h2>OPTIONS</h2>
<p><b>-m</b></p>
<p>Set <i>util_min</i> value.</p>
<p><b>-M</b></p>
<p>Set <i>util_max</i> value.</p>
<p><b>-a</b>, <b>--all-tasks</b></p>
<p>Set or retrieve the utilization clamping attributes of all the tasks (threads) for a given PID.</p>
<p><b>-p</b>, <b>--pid</b></p>
<p>Operate on an existing PID and do not launch a new task.</p>
<p><b>-s</b>, <b>--system</b></p>
<p>Set or retrieve the system-wide utilization clamping attributes.</p>
<p><b>-R</b>, <b>--reset-on-fork</b></p>
<p>Set <b>SCHED_FLAG_RESET_ON_FORK</b> flag.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Show status information.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>USAGE</h2>
<p>The default behavior is to run a new command:</p>
<p><b>uclampset</b> <i>[-m uclamp_min]</i> <i>[-M uclamp_max]</i> <i>command</i> [<i>arguments</i>]</p>
<p>You can also retrieve the utilization clamping attributes of an existing task:</p>
<p><b>uclampset -p</b> <i>PID</i></p>
<p>Or set them:</p>
<p><b>uclampset -p</b> <i>PID</i> <i>[-m uclamp_min]</i> <i>[-M uclamp_max]</i></p>
<p>Or control the system-wide attributes:</p>
<p><b>uclampset -s</b> <i>[-m uclamp_min]</i> <i>[-M uclamp_max]</i></p> <h2>PERMISSIONS</h2>
<p>A user must possess <b>CAP_SYS_NICE</b> to change the scheduling attributes of a process. Any user can retrieve the scheduling information.</p> <h2>NOTES</h2>
<p>The system wide utilization clamp attributes are there to control the <i>allowed</i> range the tasks can use. By default both <i>uclamp_min</i> and <i>uclamp_max</i> are set to 1024. This means users can set the utilization clamp values for their task across the full range [0:1024].</p>
<p>For example:</p>
<p><b>uclampset -s</b> -m 512 -M 700</p>
<p>will prevent any task from being boosted higher than 512. And all tasks in the systems are capped to a utilization of 700. Effectively rendering the maximum performance of the system to 700.</p>
<p>Consult your kernel docs for the exact expected behavior on that kernel.</p> <h2>AUTHORS</h2>
<p><i>Qais Yousef</i> &lt;qyousef@layalina.io&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nice/">nice</a></b>(1), <b><a href="/docs/linux/man/1-renice/">renice</a></b>(1), <b><a href="/docs/linux/man/1-taskset/">taskset</a></b>(1), <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7)</p>
<p>See <b><a href="/docs/linux/man/2-sched_setscheduler/">sched_setscheduler</a></b>(2) and <b><a href="/docs/linux/man/2-sched_setattr/">sched_setattr</a></b>(2) for a description of the Linux scheduling scheme.</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>uclampset</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
