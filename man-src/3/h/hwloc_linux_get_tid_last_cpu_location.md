---

title: "hwloc_linux_get_tid_last_cpu_location(3)"
name: "hwloc_linux_get_tid_last_cpu_location"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_linux_get_tid_last_cpu_location/"
description: "hwlocality_linux – Linux-specific helpers"
---

<p>hwlocality_linux – Linux-specific helpers</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int hwloc_linux_set_tid_cpubind (hwloc_topology_t topology, pid_t tid, hwloc_const_cpuset_t set)
int hwloc_linux_get_tid_cpubind (hwloc_topology_t topology, pid_t tid, hwloc_cpuset_t set)
int hwloc_linux_get_tid_last_cpu_location (hwloc_topology_t topology, pid_t tid, hwloc_bitmap_t set)
int hwloc_linux_read_path_as_cpumask (const char *path, hwloc_bitmap_t set)</code></pre><h2>Detailed Description</h2>
<p>This includes helpers for manipulating Linux kernel cpumap files, and hwloc equivalents of the Linux sched_setaffinity and sched_getaffinity system calls.</p> <h2>Function Documentation</h2> <h3>int hwloc_linux_get_tid_cpubind (<b>hwloc_topology_t</b> topology, pid_t tid, <b>hwloc_cpuset_t</b> set)</h3>
<p>Get the current binding of thread tid. The CPU-set set (previously allocated by the caller) is filled with the list of PUs which the thread was last bound to.</p>

<p>The behavior is exactly the same as the Linux sched_getaffinity system call, but uses a hwloc cpuset.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p>
<p><b>Note</b></p>
<p>This is equivalent to calling <b>hwloc_get_proc_cpubind()</b> with <b>HWLOC_CPUBIND_THREAD</b> as flags.</p> <h3>int hwloc_linux_get_tid_last_cpu_location (<b>hwloc_topology_t</b> topology, pid_t tid, <b>hwloc_bitmap_t</b> set)</h3>
<p>Get the last physical CPU where thread tid ran. The CPU-set set (previously allocated by the caller) is filled with the PU which the thread last ran on.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p>
<p><b>Note</b></p>
<p>This is equivalent to calling <b>hwloc_get_proc_last_cpu_location()</b> with <b>HWLOC_CPUBIND_THREAD</b> as flags.</p> <h3>int hwloc_linux_read_path_as_cpumask (const char * path, <b>hwloc_bitmap_t</b> set)</h3>
<p>Convert a linux kernel cpumask file path into a hwloc bitmap set. Might be used when reading CPU set from sysfs attributes such as topology and caches for processors, or local_cpus for devices.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p>
<p><b>Note</b></p>
<p>This function ignores the HWLOC_FSROOT environment variable.</p> <h3>int hwloc_linux_set_tid_cpubind (<b>hwloc_topology_t</b> topology, pid_t tid, <b>hwloc_const_cpuset_t</b> set)</h3>
<p>Bind a thread tid on cpus given in cpuset set. The behavior is exactly the same as the Linux sched_setaffinity system call, but uses a hwloc cpuset.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p>
<p><b>Note</b></p>
<p>This is equivalent to calling <b>hwloc_set_proc_cpubind()</b> with HWLOC_CPUBIND_THREAD as flags.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
