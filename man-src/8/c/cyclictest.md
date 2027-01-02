---
title: "cyclictest(8)"
name: "cyclictest"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyclictest/"
description: "cyclictest – High resolution test program"
---

<p># SPDX-License-Identifier: GPL-2.0-only</p><h2>NAME</h2>
<p>cyclictest - High resolution test program</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>cyclictest</code></td> <td>[ -hfmnqrsvMS ] [-a <i>proc</i> ] [-A <i>aligned</i> ] [-b <i>usec</i> ] [-c <i>clock</i> ] [-d <i>dist</i> ] [-h <i>histogram</i> ] [-i <i>intv</i> ] [--json <i>filename</i> ] [-l <i>loop</i> ] [-o <i>red</i> ] [-p <i>prio</i> ] [-t <i>num</i> ] [-D <i>time</i>] [-w] [-W] [-y <i>policy</i> ] [ -S | -U ]  </td> </tr>
</table><h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes ('--'). <br/> A summary of options is included below.</p>
<dl> 
<dt><b>-a, --affinity[=PROC-SET]</b></dt> 
<dd>Run threads on the set of processors given by PROC-SET. If PROC-SET is not specified, all processors will be used. Threads will be assigned to processors in the set in numeric order, in a round-robin fashion. <br/> The set of processors can be specified as A,B,C, or A-C, or A-B,D-F, and so on*. The ! character can be used to negate a set. For example, !B-D means to use all available CPUs except B through D. The cpu numbers are the same as shown in the <i>processor</i> field in /proc/cpuinfo. See <a href="/docs/linux/man/3-numa/">numa</a>(3) for more information on specifying CPU sets. * Support for CPU sets requires libnuma version &gt;= 2. For libnuma v1, PROC-SET, if specified, must be a single CPU number.</dd> 
<dt><b>-A, --aligned=USEC</b></dt> 
<dd>Align thread wakeups to a specific offset in microseconds</dd> 
<dt><b>-b, --breaktrace=USEC</b></dt> 
<dd>Send break trace command when latency &gt; USEC</dd> 
<dt><b>-c, --clock=CLOCK</b></dt> 
<dd>select clock <br/> 0 = CLOCK_MONOTONIC (default) <br/> 1 = CLOCK_REALTIME</dd> 
<dt><b>--deepest-idle-state=n</b></dt> 
<dd>Reduce exit from idle latency by limiting idle state up to n on used cpus (-1 disables all idle states). Power management is not suppresed on other cpus.</dd> 
<dt><b>--default-system</b></dt> 
<dd>Don't attempt to tune the system from cyclictest. Power management is not suppressed. This might give poorer results, but will allow you to discover if you need to tune the system.</dd> 
<dt><b>-d, --distance=DIST</b></dt> 
<dd>Distance of thread intervals in us, default = 500</dd> 
<dt><b>-D, --duration=TIME</b></dt> 
<dd>Specify a length for the test run. <br/> Append 'm', 'h', or 'd' to specify minutes, hours or days.</dd> 
<dt><b>-F, --fifo=&lt;path&gt;</b></dt> 
<dd>Create a named pipe at path and write stats to it</dd> 
<dt><b>-h, --histogram=US</b></dt> 
<dd>Dump latency histogram to stdout after the run. US is the max latency time to be be tracked in microseconds. This option runs all threads at the same priority.</dd> 
<dt><b>-H, --histofall=MAXLATENCYINUS</b></dt> 
<dd>Same as -h except that an additional histogram column is displayed at the right that contains summary data of all thread histograms. If cyclictest runs a single thread only, the -H option is equivalent to -h.</dd> 
<dt><b>--histfile=&lt;path&gt;</b></dt> 
<dd>Dump the latency histogram to &lt;path&gt; instead of stdout.</dd> 
<dt><b>-i, --interval=INTV</b></dt> 
<dd>Set the base interval of the thread(s) in microseconds (default is 1000us). This sets the interval of the first thread. See also -d.</dd> 
<dt><b>--json=FILENAME</b></dt> 
<dd>Write final results into FILENAME, JSON formatted.</dd> 
<dt><b>--laptop</b></dt> 
<dd>Save battery when running cyclictest. This will give you poorer realtime results, but will not drain your battery so quickly.</dd> 
<dt><b>--latency=PM_Q0S</b></dt> 
<dd>power management latency target value. This value is written to /dev/cpu_dma_latency and affects c-states. The default is 0</dd> 
<dt><b>-l, --loops=LOOPS</b></dt> 
<dd>Set the number of loops. The default is 0 (endless). This option is useful for automated tests with a given number of test cycles. Cyclictest is stopped once the number of timer intervals has been reached.</dd> 
<dt><b>--mainaffinity=CPUSET</b></dt> 
<dd>Run the main thread on CPU #N. This only affects the main thread and not the measurement threads</dd> 
<dt><b>-m, --mlockall</b></dt> 
<dd>Lock current and future memory allocations to prevent being paged out</dd> 
<dt><b>-M, --refresh_on_max</b></dt> 
<dd>Delay updating the screen until a new max latency is hit. (useful for running cyclictest on low-bandwidth connections)</dd> 
<dt><b>-N, --nsecs</b></dt> 
<dd>Show results in nanoseconds instead of microseconds, which is the default unit.</dd> 
<dt><b>-o, --oscope=RED</b></dt> 
<dd>Oscilloscope mode, reduce verbose output by RED.</dd> 
<dt><b>-p, --prio=PRIO</b></dt> 
<dd>Set the priority of the first thread. The given priority is set to the first test thread. Each further thread gets a lower priority: Priority(Thread N) = max(Priority(Thread N-1) - 1, 0)</dd> 
<dt><b>--policy=NAME</b></dt> 
<dd>set the scheduler policy of the measurement threads where NAME is one of: other, normal, batch, idle, fifo, rr</dd> 
<dt><b>--priospread</b></dt> 
<dd>spread priority levels starting at a specified value</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Print a summary only on exit. Useful for automated tests, where only the summary output needs to be captured.</dd> 
<dt><b>-r, --relative</b></dt> 
<dd>Use relative timers instead of absolute. The default behaviour of the tests is to use absolute timers. This option is there for completeness and should not be used for reproducible tests.</dd> 
<dt><b>-R, --resolution</b></dt> 
<dd>Check clock resolution, calling clock_gettime() many times. List of lock_gettime() values will be reported with -X</dd> 
<dt><b>--secaligned [USEC]</b></dt> 
<dd>align thread wakeups to the next full second and apply the optional offset.</dd> 
<dt><b>-s, --system</b></dt> 
<dd>Use sys_nanosleep and sys_setitimer instead of posix timers. Note, that -s can only be used with one thread because itimers are per process and not per thread. -s uses the nanosleep syscall and is not restricted to one thread.</dd> 
<dt><b>-S, --smp</b></dt> 
<dd>Set options for standard testing on SMP systems. Equivalent to using the options: &quot;-t -a&quot; as well keeping any specified priority equal across all threads</dd> 
<dt><b>--spike=&lt;trigger&gt;</b></dt> 
<dd>record all spikes &gt; trigger</dd> 
<dt><b>--spike-nodes=[num of nodes]</b></dt> 
<dd>These are the maximum number of spikes we can record. <br/> The default is 1024 if not specified.</dd> 
<dt><b>--smi</b></dt> 
<dd>Enable SMI count/detection on processors with SMI count support.</dd> 
<dt><b>-t, --threads[=NUM]</b></dt> 
<dd>Set the number of test threads (default is 1). Create NUM test threads. If NUM is not specified, NUM is set to the number of available CPUs. See -d, -i and -p for further information.</dd> 
<dt><b>--tracemark</b></dt> 
<dd>write a trace mark when -b latency is exceeded.</dd> 
<dt><b>-u, --unbuffered</b></dt> 
<dd>force unbuffered output for live processing</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Output values on stdout for statistics. This option is used to gather statistical information about the latency distribution. The output is sent to stdout. The output format is: <p>n:c:v</p> <p>where n=task number c=count v=latency value in us.</p> </dd> 
<dt><b>--dbg_cyclictest</b></dt> 
<dd>Print info userful for debugging cyclictest</dd> 
<dt><b>-x, --posix_timers</b></dt> 
<dd>Use POSIX timers instead of clock_nanosleep.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-numa/">numa</a></b>(3), <b><a href="/docs/linux/man/8-numactl/">numactl</a></b>(8),</p> <h2>AUTHOR</h2>
<p>cyclictest was written by Thomas Gleixner &lt;tglx@linuxtronix.de&gt;.</p>
<p>This manual page was written by Alessio Igor Bogani &lt;abogani@texware.it&gt;, for the Debian project (but may be used by others). <br/> Updated by John Kacur &lt;jkacur@redhat.com&gt;</p>
