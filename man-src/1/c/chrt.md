---
title: "chrt(1)"
name: "chrt"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chrt/"
description: "chrt – manipulate the real-time attributes of a process"
---

<p>chrt – manipulate the real-time attributes of a process</p> <h2>SYNOPSIS</h2>
<p>chrt [options] [priority] command [argument...]</p><p>chrt --pid [options] [priority] PID</p><h2>DESCRIPTION</h2>
<p><b>chrt</b> sets or retrieves the real-time scheduling attributes of an existing <i>PID</i>, or runs <i>command</i> with the given attributes.</p> <h2>POLICY OPTIONS</h2>
<p><b>-o</b>, <b>--other</b></p>
<p>Set scheduling policy to <b>SCHED_OTHER</b> (time-sharing scheduling). This is the default Linux scheduling policy. Since util-linux v2.42, the priority argument is optional; if specified, it must be set to zero.</p>
<p><b>-f</b>, <b>--fifo</b></p>
<p>Set scheduling policy to <b>SCHED_FIFO</b> (first in-first out).</p>
<p><b>-r</b>, <b>--rr</b></p>
<p>Set scheduling policy to <b>SCHED_RR</b> (round-robin scheduling). When no policy is defined, the <b>SCHED_RR</b> is used as the default.</p>
<p><b>-b</b>, <b>--batch</b></p>
<p>Set scheduling policy to <b>SCHED_BATCH</b> (scheduling batch processes). Linux-specific, supported since 2.6.16. Since util-linux v2.42, the priority argument is optional; if specified, it must be set to zero.</p>
<p><b>-i</b>, <b>--idle</b></p>
<p>Set scheduling policy to <b>SCHED_IDLE</b> (scheduling very low priority jobs). Linux-specific, supported since 2.6.23. Since util-linux v2.42, the priority argument is optional; if specified, it must be set to zero.</p>
<p><b>-d</b>, <b>--deadline</b></p>
<p>Set scheduling policy to <b>SCHED_DEADLINE</b> (sporadic task model deadline scheduling). Linux-specific, supported since 3.14. Since util-linux v2.42, the priority argument is optional; if specified, it must be set to zero. See also <b>--sched-runtime</b>, <b>--sched-deadline</b> and <b>--sched-period</b>. The relation between the options required by the kernel is runtime ⇐ deadline ⇐ period. <b>chrt</b> copies <i>period</i> to <i>deadline</i> if <b>--sched-deadline</b> is not specified and <i>deadline</i> to <i>runtime</i> if <b>--sched-runtime</b> is not specified. It means that at least <b>--sched-period</b> has to be specified. See <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7) for more details.</p>
<p><b>-e</b>, <b>--ext</b></p>
<p>Set scheduling policy to <b>SCHED_EXT</b> (BPF program-defined scheduling). Linux-specific, supported since 6.12. Since util-linux v2.42, the priority argument is optional; if specified, it must be set to zero. Note that for the policy to be recognized, the following kernel configuration options need to be enabled: <b>CONFIG_BPF</b>, <b>CONFIG_SCHED_CLASS_EXT</b>, <b>CONFIG_BPF_SYSCALL</b>, <b>CONFIG_BPF_JIT</b>, <b>CONFIG_DEBUG_INFO_BTF</b>, <b>CONFIG_BPF_JIT_ALWAYS_ON</b> and <b>CONFIG_BPF_JIT_DEFAULT_ON</b>.</p> <h2>SCHEDULING OPTIONS</h2>
<p><b>-T</b>, <b>--sched-runtime</b> <i>nanoseconds</i></p>
<p>Specifies runtime parameter for <b>SCHED_DEADLINE</b> and custom slice length for <b>SCHED_OTHER</b> and <b>SCHED_BATCH</b> policies (Linux-specific). Note that custom slice length via the runtime parameter is supported since Linux 6.12.</p>
<p><b>-P</b>, <b>--sched-period</b> <i>nanoseconds</i></p>
<p>Specifies period parameter for <b>SCHED_DEADLINE</b> policy (Linux-specific). Note that the kernel’s lower limit is 100 microseconds.</p>
<p><b>-D</b>, <b>--sched-deadline</b> <i>nanoseconds</i></p>
<p>Specifies deadline parameter for <b>SCHED_DEADLINE</b> policy (Linux-specific).</p>
<p><b>-R</b>, <b>--reset-on-fork</b></p>
<p>Use <b>SCHED_RESET_ON_FORK</b> or <b>SCHED_FLAG_RESET_ON_FORK</b> flag. Linux-specific, supported since 2.6.31.</p><p>Each thread has a <i>reset-on-fork</i> scheduling flag. When this flag is set, children created by <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) do not inherit privileged scheduling policies. After the <i>reset-on-fork</i> flag has been enabled, it can be reset only if the thread has the <b>CAP_SYS_NICE</b> capability. This flag is disabled in child processes created by <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2).</p>
<p>More precisely, if the <i>reset-on-fork</i> flag is set, the following rules apply for subsequently created children:</p>

<p>•If the calling thread has a scheduling policy of <b>SCHED_FIFO</b> or <b>SCHED_RR</b>, the policy is reset to <b>SCHED_OTHER</b> in child processes.</p>

<p>•If the calling process has a negative nice value, the nice value is reset to zero in child processes.</p> <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--all-tasks</b></p>
<p>Set or retrieve the scheduling attributes of all the tasks (threads) for a given PID.</p>
<p><b>-m</b>, <b>--max</b></p>
<p>Show minimum and maximum valid priorities, then exit.</p>
<p><b>-p</b>, <b>--pid</b></p>
<p>Operate on an existing PID and do not launch a new task.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Show status information.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXAMPLES</h2>
<p>The default behavior is to run a new command:</p>
 <p><b>chrt</b> <i>priority</i> <i>command</i> [<i>arguments</i>] <br/>
</p> <p>You can also retrieve the real-time attributes of an existing task:</p>
 <p><b>chrt --pid</b> <i>PID</i> <br/>
</p> <p>Or set them:</p>
 <p><b>chrt --pid</b> <i>policy-option priority PID</i> <br/>
</p> <p>For example, to set the scheduling policy to <b>SCHED_RR</b> (round-robin) and the priority to <b>30</b> for process <b>1234</b>:</p>
 <p><b>chrt --pid -r 30 1234</b> <br/>
</p> <p>Reset priorities to default for a process:</p>
 <p><b>chrt --pid -o 0</b> <i>PID</i> <br/>
</p> <p>Set a custom slice of 1 ms for a <b>SCHED_OTHER</b> task (priority is optional for policies other than <b>SCHED_FIFO</b> and <b>SCHED_RR</b>):</p>
 <p><b>chrt --pid -o -T 1000000</b> <i>PID</i> <br/>
</p> <p>See <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7) for a detailed discussion of the different scheduler classes and how they interact.</p> <h2>PERMISSIONS</h2>
<p>A user must possess <b>CAP_SYS_NICE</b> to change the scheduling attributes of a process. Any user can retrieve the scheduling information.</p> <h2>NOTES</h2>
<p>Only <b>SCHED_FIFO</b>, <b>SCHED_OTHER</b> and <b>SCHED_RR</b> are part of POSIX 1003.1b Process Scheduling. The other scheduling attributes may be ignored on some systems.</p>
<p>Linux' default scheduling policy is <b>SCHED_OTHER</b>.</p> <h2>AUTHORS</h2>
<p><i>Robert Love</i> &lt;rml@tech9.net&gt;, <i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nice/">nice</a></b>(1), <b><a href="/docs/linux/man/1-renice/">renice</a></b>(1), <b><a href="/docs/linux/man/1-taskset/">taskset</a></b>(1), <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7)</p>
<p>See <b><a href="/docs/linux/man/2-sched_setscheduler/">sched_setscheduler</a></b>(2) for a description of the Linux scheduling scheme.</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>chrt</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
