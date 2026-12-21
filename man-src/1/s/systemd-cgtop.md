---

title: "systemd-cgtop(1)"
name: "systemd-cgtop"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-cgtop/"
description: "systemd-cgtop – Show top control groups by their resource usage"
---

<p>systemd-cgtop – Show top control groups by their resource usage</p> <h2>SYNOPSIS</h2>
<pre><code>systemd-cgtop [OPTIONS...] [GROUP]</code></pre><h2>DESCRIPTION</h2>
<p><b>systemd-cgtop</b> shows the top control groups of the local Linux control group hierarchy, ordered by their CPU, memory, or disk I/O load. The display is refreshed in regular intervals (by default every 1s), similar in style to <b><a href="/docs/linux/man/1-top/">top</a></b>(1). If a control group path is specified, shows only the services of the specified control group.</p>
<p>If <b>systemd-cgtop</b> is not connected to a tty, no column headers are printed and the default is to only run one iteration. The <b>--iterations=</b> argument, if given, is honored. This mode is suitable for scripting.</p>
<p>Resource usage is only accounted for control groups with the appropriate controllers turned on: &quot;memory&quot; controller for memory usage and &quot;io&quot; controller for disk I/O consumption. If resource monitoring for these resources is required, it is recommended to add the <i>MemoryAccounting=1</i> and <i>IOAccounting=1</i> settings in the unit files in question. See <b>systemd.resource-control</b>(5) for details.</p>
<p>The CPU load value can be between 0 and 100 times the number of processors the system has. For example, if the system has 8 processors, the CPU load value is going to be between 0% and 800%. The number of processors can be found in &quot;/proc/cpuinfo&quot;.</p>
<p>To emphasize: unless &quot;MemoryAccounting=1&quot; and &quot;IOAccounting=1&quot; are enabled for the services in question, no resource accounting will be available for system services and the data shown by <b>systemd-cgtop</b> will be incomplete.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-p</b>, <b>--order=path</b></p>
<p>Order by control group path name.</p>
<p><b>-t</b>, <b>--order=tasks</b></p>
<p>Order by number of tasks/processes in the control group.</p>
<p><b>-c</b>, <b>--order=cpu</b></p>
<p>Order by CPU load.</p>
<p><b>-m</b>, <b>--order=memory</b></p>
<p>Order by memory usage.</p>
<p><b>-i</b>, <b>--order=io</b></p>
<p>Order by disk I/O load.</p>
<p><b>-b</b>, <b>--batch</b></p>
<p>Run in &quot;batch&quot; mode: do not accept input and run until the iteration limit set with <b>--iterations=</b> is exhausted or until killed. This mode could be useful for sending output from <b>systemd-cgtop</b> to other programs or to a file.</p><p>Added in version 188.</p> <p><b>-r</b>, <b>--raw</b></p>
<p>Format byte counts (as in memory usage and I/O metrics) and CPU time with raw numeric values rather than human-readable numbers.</p><p>Added in version 221.</p> <p><b>--cpu=percentage</b>, <b>--cpu=time</b></p>
<p>Controls whether the CPU usage is shown as percentage or time. By default, the CPU usage is shown as percentage. When the option is used without an argument, it is equivalent to <b>--cpu=time</b>. This setting may also be toggled at runtime by pressing the % key.</p><p>Added in version 226.</p> <p><b>-P</b></p>
<p>Count only userspace processes instead of all tasks. By default, all tasks are counted: each kernel thread and each userspace thread individually. With this setting, kernel threads are excluded from the count and each userspace process only counts as one task, regardless of how many threads it consists of. This setting may also be toggled at runtime by pressing the P key. This option may not be combined with <b>-k</b>.</p><p>Added in version 227.</p> <p><b>-k</b></p>
<p>Count only userspace processes and kernel threads instead of all tasks. By default, all tasks are counted: each kernel thread and each userspace thread individually. With this setting, kernel threads are included in the count and each userspace process only counts as one task, regardless of how many threads it consists of. This setting may also be toggled at runtime by pressing the k key. This option may not be combined with <b>-P</b>.</p><p>Added in version 226.</p> <p><b>--recursive=</b></p>
<p>Controls whether the number of processes shown for a control group shall include all processes that are contained in any of the child control groups as well. Takes a boolean argument, which defaults to &quot;yes&quot;. If enabled, the processes in child control groups are included, if disabled, only the processes in the control group itself are counted. This setting may also be toggled at runtime by pressing the r key. Note that this setting only applies to process counting, i.e. when the <b>-P</b> or <b>-k</b> options are used. When all tasks are counted, setting this option to &quot;no&quot; is rejected with an error, as task counting is always recursive.</p><p>Added in version 226.</p> <p><b>-n</b>, <b>--iterations=</b></p>
<p>Perform only this many iterations. A value of 0 indicates that the program should run indefinitely.</p><p>Added in version 188.</p> <p><b>-1</b></p>
<p>A shortcut for <b>--iterations=1</b>.</p><p>Added in version 238.</p> <p><b>-d</b>, <b>--delay=</b></p>
<p>Specify refresh delay in seconds (or if one of &quot;ms&quot;, &quot;us&quot;, &quot;min&quot; is specified as unit in this time unit). This setting may also be increased and decreased at runtime by pressing the + and - keys.</p>
<p><b>--depth=</b></p>
<p>Maximum control group tree traversal depth. Specifies how deep <b>systemd-cgtop</b> shall traverse the control group hierarchies. If 0 is specified, only the root group is monitored. For 1, only the first level of control groups is monitored, and so on. Defaults to 3.</p>
<p><b>-M </b><b></b><i>MACHINE</i>, <b>--machine=</b><b></b><i>MACHINE</i></p>
<p>Limit control groups shown to the part corresponding to the container <i>MACHINE</i>. This option may not be used when a control group path is specified.</p><p>Added in version 227.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>KEYS</h2>
<p><b>systemd-cgtop</b> is an interactive tool and may be controlled via user input using the following keys:</p>
<p>h</p>
<p>Shows a short help text.</p>
<p>Space</p>
<p>Immediately refresh output.</p><p>Added in version 226.</p> <p>q</p>
<p>Terminate the program.</p>
<p>p, t, c, m, i</p>
<p>Sort the control groups by path, number of tasks, CPU load, memory usage, or I/O load, respectively. This setting may also be controlled using the <b>--order=</b> command line switch.</p>
<p>%</p>
<p>Toggle between showing CPU time as time or percentage. This setting may also be controlled using the <b>--cpu=</b> command line switch.</p><p>Added in version 201.</p> <p>+, -</p>
<p>Increase or decrease refresh delay, respectively. This setting may also be controlled using the <b>--delay=</b> command line switch.</p>
<p>P</p>
<p>Toggle between counting all tasks, or only userspace processes. This setting may also be controlled using the <b>-P</b> command line switch (see above).</p><p>Added in version 227.</p> <p>k</p>
<p>Toggle between counting all tasks, or only userspace processes and kernel threads. This setting may also be controlled using the <b>-k</b> command line switch (see above).</p><p>Added in version 226.</p> <p>r</p>
<p>Toggle between recursively including or excluding processes in child control groups in control group process counts. This setting may also be controlled using the <b>--recursive=</b> command line switch. This key is not available if all tasks are counted, it is only available if processes are counted, as enabled with the P or k keys.</p><p>Added in version 226.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1), <b><a href="/docs/linux/man/1-systemd-cgls/">systemd-cgls</a></b>(1), <b>systemd.resource-control</b>(5), <b><a href="/docs/linux/man/1-top/">top</a></b>(1)</p>
