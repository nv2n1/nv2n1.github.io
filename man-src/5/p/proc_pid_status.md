---
title: "proc_pid_status(5)"
name: "proc_pid_status"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_status/"
description: "/proc/pid/status – memory usage and status information"
---

<p>/proc/pid/status – memory usage and status information</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/status</i></dt> 
<dd>Provides much of the information in <i>/proc/</i>pid<i>/stat</i> and <i>/proc/</i>pid<i>/statm</i> in a format that's easier for humans to parse. Here's an example:</dd>
<dd><pre>$<b> cat /proc/$$/status</b>
Name:   bash
Umask:  0022
State:  S (sleeping)
Tgid:   17248
Ngid:   0
Pid:    17248
PPid:   17200
TracerPid:      0
Uid:    1000    1000    1000    1000
Gid:    100     100     100     100
FDSize: 256
Groups: 16 33 100
NStgid: 17248
NSpid:  17248
NSpgid: 17248
NSsid:  17200
VmPeak:	  131168 kB
VmSize:	  131168 kB
VmLck:	       0 kB
VmPin:	       0 kB
VmHWM:	   13484 kB
VmRSS:	   13484 kB
RssAnon:	   10264 kB
RssFile:	    3220 kB
RssShmem:	       0 kB
VmData:	   10332 kB
VmStk:	     136 kB
VmExe:	     992 kB
VmLib:	    2104 kB
VmPTE:	      76 kB
VmPMD:	      12 kB
VmSwap:	       0 kB
HugetlbPages:          0 kB		# 4.4
CoreDumping:	0                       # 4.15
Threads:        1
SigQ:   0/3067
SigPnd: 0000000000000000
ShdPnd: 0000000000000000
SigBlk: 0000000000010000
SigIgn: 0000000000384004
SigCgt: 000000004b813efb
CapInh: 0000000000000000
CapPrm: 0000000000000000
CapEff: 0000000000000000
CapBnd: ffffffffffffffff
CapAmb:	0000000000000000
NoNewPrivs:     0
Seccomp:        0
Seccomp_filters:        0
Speculation_Store_Bypass:       vulnerable
Cpus_allowed:   00000001
Cpus_allowed_list:      0
Mems_allowed:   1
Mems_allowed_list:      0
voluntary_ctxt_switches:        150
nonvoluntary_ctxt_switches:     545
    </pre> </dd> 
 
<dd>The fields are as follows:</dd></dl> <dl> 
<dt><i>Name</i></dt> 
<dd>Command run by this process. Strings longer than <b>TASK_COMM_LEN</b> (16) characters (including the terminating null byte) are silently truncated.</dd> 
<dt><i>Umask</i></dt> 
<dd>Process umask, expressed in octal with a leading zero; see <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2). (Since Linux 4.7.)</dd> 
<dt><i>State</i></dt> 
<dd>Current state of the process. One of &quot;R (running)&quot;, &quot;S (sleeping)&quot;, &quot;D (disk sleep)&quot;, &quot;T (stopped)&quot;, &quot;t (tracing stop)&quot;, &quot;Z (zombie)&quot;, or &quot;X (dead)&quot;.</dd> 
<dt><i>Tgid</i></dt> 
<dd>Thread group ID (i.e., Process ID).</dd> 
<dt><i>Ngid</i></dt> 
<dd>NUMA group ID (0 if none; since Linux 3.13).</dd> 
<dt><i>Pid</i></dt> 
<dd>Thread ID (see <b><a href="/docs/linux/man/2-gettid/">gettid</a></b>(2)).</dd> 
<dt><i>PPid</i></dt> 
<dd>PID of parent process.</dd> 
<dt><i>TracerPid</i></dt> 
<dd>PID of process tracing this process (0 if not being traced).</dd> 
<dt><i>Uid</i></dt> 
 
<dt><i>Gid</i></dt> 
<dd>Real, effective, saved set, and filesystem UIDs (GIDs).</dd> 
<dt><i>FDSize</i></dt> 
<dd>Number of file descriptor slots currently allocated.</dd> 
<dt><i>Groups</i></dt> 
<dd>Supplementary group list.</dd> 
<dt><i>NStgid</i></dt> 
<dd>Thread group ID (i.e., PID) in each of the PID namespaces of which <i>pid</i> is a member. The leftmost entry shows the value with respect to the PID namespace of the process that mounted this procfs (or the root namespace if mounted by the kernel), followed by the value in successively nested inner namespaces. (Since Linux 4.1.)</dd> 
<dt><i>NSpid</i></dt> 
<dd>Thread ID in each of the PID namespaces of which <i>pid</i> is a member. The fields are ordered as for <i>NStgid</i>. (Since Linux 4.1.)</dd> 
<dt><i>NSpgid</i></dt> 
<dd>Process group ID in each of the PID namespaces of which <i>pid</i> is a member. The fields are ordered as for <i>NStgid</i>. (Since Linux 4.1.)</dd> 
<dt><i>NSsid</i></dt> 
<dd>descendant namespace session ID hierarchy Session ID in each of the PID namespaces of which <i>pid</i> is a member. The fields are ordered as for <i>NStgid</i>. (Since Linux 4.1.)</dd> 
<dt><i>VmPeak</i></dt> 
<dd>Peak virtual memory size.</dd> 
<dt><i>VmSize</i></dt> 
<dd>Virtual memory size.</dd> 
<dt><i>VmLck</i></dt> 
<dd>Locked memory size (see <b><a href="/docs/linux/man/2-mlock/">mlock</a></b>(2)).</dd> 
<dt><i>VmPin</i></dt> 
<dd>Pinned memory size (since Linux 3.2). These are pages that can't be moved because something needs to directly access physical memory.</dd> 
<dt><i>VmHWM</i></dt> 
<dd>Peak resident set size (&quot;high water mark&quot;). This value is inaccurate; see <i>/proc/</i>pid<i>/statm</i> above.</dd> 
<dt><i>VmRSS</i></dt> 
<dd>Resident set size. Note that the value here is the sum of <i>RssAnon</i>, <i>RssFile</i>, and <i>RssShmem</i>. This value is inaccurate; see <i>/proc/</i>pid<i>/statm</i> above.</dd> 
<dt><i>RssAnon</i></dt> 
<dd>Size of resident anonymous memory. (since Linux 4.5). This value is inaccurate; see <i>/proc/</i>pid<i>/statm</i> above.</dd> 
<dt><i>RssFile</i></dt> 
<dd>Size of resident file mappings. (since Linux 4.5). This value is inaccurate; see <i>/proc/</i>pid<i>/statm</i> above.</dd> 
<dt><i>RssShmem</i></dt> 
<dd>Size of resident shared memory (includes System V shared memory, mappings from <b>tmpfs</b>(5), and shared anonymous mappings). (since Linux 4.5).</dd> 
<dt><i>VmData</i></dt> 
 
<dt><i>VmStk</i></dt> 
 
<dt><i>VmExe</i></dt> 
<dd>Size of data, stack, and text segments. This value is inaccurate; see <i>/proc/</i>pid<i>/statm</i> above.</dd> 
<dt><i>VmLib</i></dt> 
<dd>Shared library code size.</dd> 
<dt><i>VmPTE</i></dt> 
<dd>Page table entries size (since Linux 2.6.10).</dd> 
<dt><i>VmPMD</i></dt> 
<dd>Size of second-level page tables (added in Linux 4.0; removed in Linux 4.15).</dd> 
<dt><i>VmSwap</i></dt> 
<dd>Swapped-out virtual memory size by anonymous private pages; shmem swap usage is not included (since Linux 2.6.34). This value is inaccurate; see <i>/proc/</i>pid<i>/statm</i> above.</dd> 
<dt><i>HugetlbPages</i></dt> 
<dd>Size of hugetlb memory portions (since Linux 4.4).</dd> 
<dt><i>CoreDumping</i></dt> 
<dd>Contains the value 1 if the process is currently dumping core, and 0 if it is not (since Linux 4.15). This information can be used by a monitoring process to avoid killing a process that is currently dumping core, which could result in a corrupted core dump file.</dd> 
<dt><i>Threads</i></dt> 
<dd>Number of threads in process containing this thread.</dd> 
<dt><i>SigQ</i></dt> 
<dd>This field contains two slash-separated numbers that relate to queued signals for the real user ID of this process. The first of these is the number of currently queued signals for this real user ID, and the second is the resource limit on the number of queued signals for this process (see the description of <b>RLIMIT_SIGPENDING</b> in <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2)).</dd> 
<dt><i>SigPnd</i></dt> 
 
<dt><i>ShdPnd</i></dt> 
<dd>Mask (expressed in hexadecimal) of signals pending for thread and for process as a whole (see <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7) and <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)).</dd> 
<dt><i>SigBlk</i></dt> 
 
<dt><i>SigIgn</i></dt> 
 
<dt><i>SigCgt</i></dt> 
<dd>Masks (expressed in hexadecimal) indicating signals being blocked, ignored, and caught (see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)).</dd> 
<dt><i>CapInh</i></dt> 
 
<dt><i>CapPrm</i></dt> 
 
<dt><i>CapEff</i></dt> 
<dd>Masks (expressed in hexadecimal) of capabilities enabled in inheritable, permitted, and effective sets (see <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)).</dd> 
<dt><i>CapBnd</i></dt> 
<dd>Capability bounding set, expressed in hexadecimal (since Linux 2.6.26, see <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)).</dd> 
<dt><i>CapAmb</i></dt> 
<dd>Ambient capability set, expressed in hexadecimal (since Linux 4.3, see <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)).</dd> 
<dt><i>NoNewPrivs</i></dt> 
<dd>Value of the <i>no_new_privs</i> bit (since Linux 4.10, see <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2)).</dd> 
<dt><i>Seccomp</i></dt> 
<dd>Seccomp mode of the process (since Linux 3.8, see <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2)). 0 means <b>SECCOMP_MODE_DISABLED</b>; 1 means <b>SECCOMP_MODE_STRICT</b>; 2 means <b>SECCOMP_MODE_FILTER</b>. This field is provided only if the kernel was built with the <b>CONFIG_SECCOMP</b> kernel configuration option enabled.</dd> 
<dt><i>Seccomp_filters</i></dt> 
<dd>Number of seccomp filters attached to the process (since Linux 5.9, see <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2)).</dd> 
<dt><i>Speculation_Store_Bypass</i></dt> 
<dd>Speculation flaw mitigation state (since Linux 4.17, see <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2)).</dd> 
<dt><i>Cpus_allowed</i></dt> 
<dd>Hexadecimal mask of CPUs on which this process may run (since Linux 2.6.24, see <b><a href="/docs/linux/man/7-cpuset/">cpuset</a></b>(7)).</dd> 
<dt><i>Cpus_allowed_list</i></dt> 
<dd>Same as previous, but in &quot;list format&quot; (since Linux 2.6.26, see <b><a href="/docs/linux/man/7-cpuset/">cpuset</a></b>(7)).</dd> 
<dt><i>Mems_allowed</i></dt> 
<dd>Mask of memory nodes allowed to this process (since Linux 2.6.24, see <b><a href="/docs/linux/man/7-cpuset/">cpuset</a></b>(7)).</dd> 
<dt><i>Mems_allowed_list</i></dt> 
<dd>Same as previous, but in &quot;list format&quot; (since Linux 2.6.26, see <b><a href="/docs/linux/man/7-cpuset/">cpuset</a></b>(7)).</dd> 
<dt><i>voluntary_ctxt_switches</i></dt> 
 
<dt><i>nonvoluntary_ctxt_switches</i></dt> 
<dd>Number of voluntary and involuntary context switches (since Linux 2.6.23).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
