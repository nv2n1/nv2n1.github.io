---
title: "sysctl(3)"
name: "sysctl"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sysctl/"
description: "sysctl, sysctlbyname, sysctlnametomib – get or set system information"
---

<p><code>sysctl</code>, <code>sysctlbyname</code>, <code>sysctlnametomib</code> – get or set system information</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/sysctl.h&gt;
int
sysctl(const int *name, u_int namelen, void *oldp, size_t *oldlenp, const void *newp, size_t newlen);
int
sysctlbyname(const char *name, void *oldp, size_t *oldlenp, const void *newp, size_t newlen);
int
sysctlnametomib(const char *name, int *mibp, size_t *sizep);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>sysctl</code>() function retrieves system information and allows processes with appropriate privileges to set system information. The information available from <code>sysctl</code>() consists of integers, strings, and tables. Information may be retrieved and set from the command interface using the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) utility.</p>
<p>Unless explicitly noted below, <code>sysctl</code>() returns a consistent snapshot of the data requested. Consistency is obtained by locking the destination buffer into memory so that the data may be copied out without blocking. Calls to <code>sysctl</code>() are serialized to avoid deadlock.</p>
<p>The state is described using a ``Management Information Base'' (MIB) style name, listed in <var>name</var>, which is a <var>namelen</var> length array of integers.</p>
<p>The <code>sysctlbyname</code>() function accepts an ASCII representation of the name and internally looks up the integer name vector. Apart from that, it behaves the same as the standard <code>sysctl</code>() function.</p>
<p>The information is copied into the buffer specified by <var>oldp</var>. The size of the buffer is given by the location specified by <var>oldlenp</var> before the call, and that location gives the amount of data copied after a successful call and after a call that returns with the error code <code>ENOMEM</code>. If the amount of data available is greater than the size of the buffer supplied, the call supplies as much data as fits in the buffer provided and returns with the error code <code>ENOMEM</code>. If the old value is not desired, <var>oldp</var> and <var>oldlenp</var> should be set to NULL.</p>
<p>The size of the available data can be determined by calling <code>sysctl</code>() with the <code>NULL</code> argument for <var>oldp</var>. The size of the available data will be returned in the location pointed to by <var>oldlenp</var>. For some operations, the amount of space may change often. For these operations, the system attempts to round up so that the returned size is large enough for a call to return the data shortly thereafter.</p>
<p>To set a new value, <var>newp</var> is set to point to a buffer of length <var>newlen</var> from which the requested value is to be taken. If a new value is not to be set, <var>newp</var> should be set to NULL and <var>newlen</var> set to 0.</p>
<p>The <code>sysctlnametomib</code>() function accepts an ASCII representation of the name, looks up the integer name vector, and returns the numeric representation in the mib array pointed to by <var>mibp</var>. The number of elements in the mib array is given by the location specified by <var>sizep</var> before the call, and that location gives the number of entries copied after a successful call. The resulting <var>mib</var> and <var>size</var> may be used in subsequent <code>sysctl</code>() calls to get the data associated with the requested ASCII name. This interface is intended for use by applications that want to repeatedly request the same variable (the <code>sysctl</code>() function runs in about a third the time as the same request made via the <code>sysctlbyname</code>() function). The <code>sysctlnametomib</code>() function is also useful for fetching mib prefixes and then adding a final component. For example, to fetch process information for processes with pid's less than 100:</p>
 <pre>int i, mib[4];
size_t len;
struct kinfo_proc kp;

/* Fill out the first three components of the mib */
len = 4;
sysctlnametomib(&quot;kern.proc.pid&quot;, mib, &amp;len);

/* Fetch and print entries for pid's &lt; 100 */
for (i = 0; i &lt; 100; i++) {
	mib[3] = i;
	len = sizeof(kp);
	if (sysctl(mib, 4, &amp;kp, &amp;len, NULL, 0) == -1)
		perror(&quot;sysctl&quot;);
	else if (len &gt; 0)
		printkproc(&amp;kp);
}</pre> <p>The top level names are defined with a CTL_ prefix in <code>&lt;sys/sysctl.h&gt;</code>, and are as follows. The next and subsequent levels down are found in the include files listed here, and described in separate sections below.</p>
<table> <tr> <td><b>Name</b></td> <td><b>Next Level Names</b></td> <td><b>Description</b></td> </tr> <tr> <td><code>CTL_DEBUG</code></td> <td><code>&lt;sys/sysctl.h&gt;</code></td> <td>Debugging</td> </tr> <tr> <td><code>CTL_VFS</code></td> <td><code>&lt;sys/mount.h&gt;</code></td> <td>File system</td> </tr> <tr> <td><code>CTL_HW</code></td> <td><code>&lt;sys/sysctl.h&gt;</code></td> <td>Generic CPU, I/O</td> </tr> <tr> <td><code>CTL_KERN</code></td> <td><code>&lt;sys/sysctl.h&gt;</code></td> <td>High kernel limits</td> </tr> <tr> <td><code>CTL_MACHDEP</code></td> <td><code>&lt;sys/sysctl.h&gt;</code></td> <td>Machine dependent</td> </tr> <tr> <td><code>CTL_NET</code></td> <td><code>&lt;sys/socket.h&gt;</code></td> <td>Networking</td> </tr> <tr> <td><code>CTL_USER</code></td> <td><code>&lt;sys/sysctl.h&gt;</code></td> <td>User-level</td> </tr> <tr> <td><code>CTL_VM</code></td> <td><code>&lt;vm/vm_param.h&gt;</code></td> <td>Virtual memory</td> </tr>
</table>
<p>For example, the following retrieves the maximum number of processes allowed in the system:</p>
 <pre>int mib[2], maxproc;
size_t len;

mib[0] = CTL_KERN;
mib[1] = KERN_MAXPROC;
len = sizeof(maxproc);
sysctl(mib, 2, &amp;maxproc, &amp;len, NULL, 0);</pre> <p>To retrieve the standard search path for the system utilities:</p>
 <pre>int mib[2];
size_t len;
char *p;

mib[0] = CTL_USER;
mib[1] = USER_CS_PATH;
sysctl(mib, 2, NULL, &amp;len, NULL, 0);
p = malloc(len);
sysctl(mib, 2, p, &amp;len, NULL, 0);</pre> <h3>CTL_DEBUG</h3>
<p>The debugging variables vary from system to system. A debugging variable may be added or deleted without need to recompile <code>sysctl</code>() to know about it. Each time it runs, <code>sysctl</code>() gets the list of debugging variables from the kernel and displays their current values. The system defines twenty (<var>struct ctldebug</var>) variables named <var>debug0</var> through <var>debug19</var>. They are declared as separate variables so that they can be individually initialized at the location of their associated variable. The loader prevents multiple use of the same variable by issuing errors if a variable is initialized in more than one place. For example, to export the variable <var>dospecialcheck</var> as a debugging variable, the following declaration would be used:</p>
 <pre>int dospecialcheck = 1;
struct ctldebug debug5 = { &quot;dospecialcheck&quot;, &amp;dospecialcheck };</pre> <h3>CTL_VFS</h3>
<p>A distinguished second level name, VFS_GENERIC, is used to get general information about all file systems. One of its third level identifiers is VFS_MAXTYPENUM that gives the highest valid file system type number. Its other third level identifier is VFS_CONF that returns configuration information about the file system type given as a fourth level identifier (see getvfsbyname(3) as an example of its use). The remaining second level identifiers are the file system type number returned by a <a href="/docs/linux/man/2-statfs/">statfs</a>(2) call or from VFS_CONF. The third level identifiers available for each file system are given in the header file that defines the mount argument structure for that file system.</p> <h3>CTL_HW</h3>
<p>The string and integer information available for the CTL_HW level is detailed below. The changeable column shows whether a process with appropriate privilege may change the value.</p>
<table> <tr> <td><b>Second Level Name</b></td> <td><b>Type</b></td> <td><b>Changeable</b></td> </tr> <tr> <td><code>HW_MACHINE</code></td> <td>string</td> <td>no</td> </tr> <tr> <td><code>HW_MODEL</code></td> <td>string</td> <td>no</td> </tr> <tr> <td><code>HW_NCPU</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>HW_BYTEORDER</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>HW_PHYSMEM</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>HW_USERMEM</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>HW_PAGESIZE</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>HW_FLOATINGPT</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>HW_MACHINE_ARCH</code></td> <td>string</td> <td>no</td> </tr> <tr> <td><code>HW_REALMEM</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>HW_AVAILPAGES</code></td> <td>integer</td> <td>no</td> </tr>
</table>
<dl> 
<dt><code>HW_MACHINE</code></dt> 
<dd>The machine class.</dd> 
<dt><code>HW_MODEL</code></dt> 
<dd>The machine model</dd> 
<dt><code>HW_NCPU</code></dt> 
<dd>The number of cpus.</dd> 
<dt><code>HW_BYTEORDER</code></dt> 
<dd>The byteorder (4321 or 1234).</dd> 
<dt><code>HW_PHYSMEM</code></dt> 
<dd>Amount of physical memory (in bytes), minus the amount used by the kernel, pre-loaded modules, and (on x86) the dcons buffer.</dd> 
<dt><code>HW_USERMEM</code></dt> 
<dd>Amount of memory (in bytes) which is not wired.</dd> 
<dt><code>HW_PAGESIZE</code></dt> 
<dd>The software page size.</dd> 
<dt><code>HW_FLOATINGPT</code></dt> 
<dd>Nonzero if the floating point support is in hardware.</dd> 
<dt><code>HW_MACHINE_ARCH</code></dt> 
<dd>The machine dependent architecture type.</dd> 
<dt><code>HW_REALMEM</code></dt> 
<dd>Amount of memory (in bytes) reported by the firmware. That value is sometimes not sane; in that case, the kernel reports the max memory address instead.</dd> 
<dt><code>HW_AVAILPAGES</code></dt> 
<dd>The same value as <code>HW_PHYSMEM</code>, measured in pages rather than bytes.</dd>
</dl> <h3>CTL_KERN</h3>
<p>The string and integer information available for the CTL_KERN level is detailed below. The changeable column shows whether a process with appropriate privilege may change the value. The types of data currently available are process information, system vnodes, the open file entries, routing table entries, virtual memory statistics, load average history, and clock rate information.</p>
<table> <tr> <td><b>Second Level Name</b></td> <td><b>Type</b></td> <td><b>Changeable</b></td> </tr> <tr> <td><code>KERN_ARGMAX</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>KERN_BOOTFILE</code></td> <td>string</td> <td>yes</td> </tr> <tr> <td><code>KERN_BOOTTIME</code></td> <td>struct timeval</td> <td>no</td> </tr> <tr> <td><code>KERN_CLOCKRATE</code></td> <td>struct clockinfo</td> <td>no</td> </tr> <tr> <td><code>KERN_FILE</code></td> <td>struct xfile</td> <td>no</td> </tr> <tr> <td><code>KERN_HOSTID</code></td> <td>integer</td> <td>yes</td> </tr> <tr> <td><code>KERN_HOSTUUID</code></td> <td>string</td> <td>yes</td> </tr> <tr> <td><code>KERN_HOSTNAME</code></td> <td>string</td> <td>yes</td> </tr> <tr> <td><code>KERN_JOB_CONTROL</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>KERN_MAXFILES</code></td> <td>integer</td> <td>yes</td> </tr> <tr> <td><code>KERN_MAXFILESPERPROC</code></td> <td>integer</td> <td>yes</td> </tr> <tr> <td><code>KERN_MAXPROC</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>KERN_MAXPROCPERUID</code></td> <td>integer</td> <td>yes</td> </tr> <tr> <td><code>KERN_MAXVNODES</code></td> <td>integer</td> <td>yes</td> </tr> <tr> <td><code>KERN_NGROUPS</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>KERN_NISDOMAINNAME</code></td> <td>string</td> <td>yes</td> </tr> <tr> <td><code>KERN_OSRELDATE</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>KERN_OSRELEASE</code></td> <td>string</td> <td>no</td> </tr> <tr> <td><code>KERN_OSREV</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>KERN_OSTYPE</code></td> <td>string</td> <td>no</td> </tr> <tr> <td><code>KERN_POSIX1</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>KERN_PROC</code></td> <td>node</td> <td>not applicable</td> </tr> <tr> <td><code>KERN_PROF</code></td> <td>node</td> <td>not applicable</td> </tr> <tr> <td><code>KERN_QUANTUM</code></td> <td>integer</td> <td>yes</td> </tr> <tr> <td><code>KERN_SAVED_IDS</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>KERN_SECURELVL</code></td> <td>integer</td> <td>raise only</td> </tr> <tr> <td><code>KERN_UPDATEINTERVAL</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>KERN_VERSION</code></td> <td>string</td> <td>no</td> </tr> <tr> <td><code>KERN_VNODE</code></td> <td>struct xvnode</td> <td>no</td> </tr>
</table>
<dl> 
<dt><code>KERN_ARGMAX</code></dt> 
<dd>The maximum bytes of argument to <a href="/docs/linux/man/2-execve/">execve</a>(2).</dd> 
<dt><code>KERN_BOOTFILE</code></dt> 
<dd>The full pathname of the file from which the kernel was loaded.</dd> 
<dt><code>KERN_BOOTTIME</code></dt> 
<dd>A <var>struct timeval</var> structure is returned. This structure contains the time that the system was booted.</dd> 
<dt><code>KERN_CLOCKRATE</code></dt> 
<dd>A <var>struct clockinfo</var> structure is returned. This structure contains the clock, statistics clock and profiling clock frequencies, the number of micro-seconds per hz tick and the skew rate.</dd> 
<dt><code>KERN_FILE</code></dt> 
<dd>Return the entire file table. The returned data consists of an array of <var>struct xfile</var>, whose size depends on the current number of such objects in the system.</dd> 
<dt><code>KERN_HOSTID</code></dt> 
<dd>Get or set the host ID.</dd> 
<dt><code>KERN_HOSTUUID</code></dt> 
<dd>Get or set the host's universally unique identifier (UUID).</dd> 
<dt><code>KERN_HOSTNAME</code></dt> 
<dd>Get or set the hostname.</dd> 
<dt><code>KERN_JOB_CONTROL</code></dt> 
<dd>Return 1 if job control is available on this system, otherwise 0.</dd> 
<dt><code>KERN_MAXFILES</code></dt> 
<dd>The maximum number of files that may be open in the system.</dd> 
<dt><code>KERN_MAXFILESPERPROC</code></dt> 
<dd>The maximum number of files that may be open for a single process. This limit only applies to processes with an effective uid of nonzero at the time of the open request. Files that have already been opened are not affected if the limit or the effective uid is changed.</dd> 
<dt><code>KERN_MAXPROC</code></dt> 
<dd>The maximum number of concurrent processes the system will allow.</dd> 
<dt><code>KERN_MAXPROCPERUID</code></dt> 
<dd>The maximum number of concurrent processes the system will allow for a single effective uid. This limit only applies to processes with an effective uid of nonzero at the time of a fork request. Processes that have already been started are not affected if the limit is changed.</dd> 
<dt><code>KERN_MAXVNODES</code></dt> 
<dd>The maximum number of vnodes available on the system.</dd> 
<dt><code>KERN_NGROUPS</code></dt> 
<dd>The maximum number of supplemental groups.</dd> 
<dt><code>KERN_NISDOMAINNAME</code></dt> 
<dd>The name of the current YP/NIS domain.</dd> 
<dt><code>KERN_OSRELDATE</code></dt> 
<dd>The kernel release version in the format <var>M</var><var>mm</var><var>R</var><var>xx</var>, where <var>M</var> is the major version, <var>mm</var> is the two digit minor version, <var>R</var> is 0 if release branch, otherwise 1, and <var>xx</var> is updated when the available APIs change. <p>The userland release version is available from <code>&lt;osreldate.h&gt;</code>; parse this file if you need to get the release version of the currently installed userland.</p> </dd> 
<dt><code>KERN_OSRELEASE</code></dt> 
<dd>The system release string.</dd> 
<dt><code>KERN_OSREV</code></dt> 
<dd>The system revision string.</dd> 
<dt><code>KERN_OSTYPE</code></dt> 
<dd>The system type string.</dd> 
<dt><code>KERN_POSIX1</code></dt> 
<dd>The version of IEEE Std 1003.1 (“POSIX.1”) with which the system attempts to comply.</dd> 
<dt><code>KERN_PROC</code></dt> 
<dd>Return selected information about specific running processes. <p>For the following names, an array of <var>struct kinfo_proc</var> structures is returned, whose size depends on the current number of such objects in the system.</p> <table> <tr> <td><b>Third Level Name</b></td> <td><b>Fourth Level</b></td> </tr> <tr> <td><code>KERN_PROC_ALL</code></td> <td>None</td> </tr> <tr> <td><code>KERN_PROC_PID</code></td> <td>A process ID</td> </tr> <tr> <td><code>KERN_PROC_PGRP</code></td> <td>A process group</td> </tr> <tr> <td><code>KERN_PROC_TTY</code></td> <td>A tty device</td> </tr> <tr> <td><code>KERN_PROC_UID</code></td> <td>A user ID</td> </tr> <tr> <td><code>KERN_PROC_RUID</code></td> <td>A real user ID</td> </tr> </table> <p>If the third level name is <code>KERN_PROC_ARGS</code> then the command line argument array is returned in a flattened form, i.e., zero-terminated arguments follow each other. The total size of array is returned. It is also possible for a process to set its own process title this way. If the third level name is <code>KERN_PROC_PATHNAME</code>, the path of the process' text file is stored. For <code>KERN_PROC_PATHNAME</code>, a process ID of <code>-1</code> implies the current process.</p> <table> <tr> <td><b>Third Level Name</b></td> <td><b>Fourth Level</b></td> </tr> <tr> <td><code>KERN_PROC_ARGS</code></td> <td>A process ID</td> </tr> <tr> <td><code>KERN_PROC_PATHNAME</code></td> <td>A process ID</td> </tr> </table> </dd> 
<dt><code>KERN_PROF</code></dt> 
<dd>Return profiling information about the kernel. If the kernel is not compiled for profiling, attempts to retrieve any of the KERN_PROF values will fail with <code>ENOENT</code>. The third level names for the string and integer profiling information is detailed below. The changeable column shows whether a process with appropriate privilege may change the value. <table> <tr> <td><b>Third Level Name</b></td> <td><b>Type</b></td> <td><b>Changeable</b></td> </tr> <tr> <td><code>GPROF_STATE</code></td> <td>integer</td> <td>yes</td> </tr> <tr> <td><code>GPROF_COUNT</code></td> <td>u_short[]</td> <td>yes</td> </tr> <tr> <td><code>GPROF_FROMS</code></td> <td>u_short[]</td> <td>yes</td> </tr> <tr> <td><code>GPROF_TOS</code></td> <td>struct tostruct</td> <td>yes</td> </tr> <tr> <td><code>GPROF_GMONPARAM</code></td> <td>struct gmonparam</td> <td>no</td> </tr> </table> <p>The variables are as follows:</p> <dl> 
<dt><code>GPROF_STATE</code></dt> 
<dd>Returns GMON_PROF_ON or GMON_PROF_OFF to show that profiling is running or stopped.</dd> 
<dt><code>GPROF_COUNT</code></dt> 
<dd>Array of statistical program counter counts.</dd> 
<dt><code>GPROF_FROMS</code></dt> 
<dd>Array indexed by program counter of call-from points.</dd> 
<dt><code>GPROF_TOS</code></dt> 
<dd>Array of <var>struct tostruct</var> describing destination of calls and their counts.</dd> 
<dt><code>GPROF_GMONPARAM</code></dt> 
<dd>Structure giving the sizes of the above arrays.</dd> </dl> </dd> 
<dt><code>KERN_QUANTUM</code></dt> 
<dd>The maximum period of time, in microseconds, for which a process is allowed to run without being preempted if other processes are in the run queue.</dd> 
<dt><code>KERN_SAVED_IDS</code></dt> 
<dd>Returns 1 if saved set-group and saved set-user ID is available.</dd> 
<dt><code>KERN_SECURELVL</code></dt> 
<dd>The system security level. This level may be raised by processes with appropriate privilege. It may not be lowered.</dd> 
<dt><code>KERN_VERSION</code></dt> 
<dd>The system version string.</dd> 
<dt><code>KERN_VNODE</code></dt> 
<dd>Return the entire vnode table. Note, the vnode table is not necessarily a consistent snapshot of the system. The returned data consists of an array whose size depends on the current number of such objects in the system. Each element of the array consists of a <var>struct xvnode</var>.</dd>
</dl> <h3>CTL_NET</h3>
<p>The string and integer information available for the CTL_NET level is detailed below. The changeable column shows whether a process with appropriate privilege may change the value.</p>
<table> <tr> <td><b>Second Level Name</b></td> <td><b>Type</b></td> <td><b>Changeable</b></td> </tr> <tr> <td><code>PF_ROUTE</code></td> <td>routing messages</td> <td>no</td> </tr> <tr> <td><code>PF_INET</code></td> <td>IPv4 values</td> <td>yes</td> </tr> <tr> <td><code>PF_INET6</code></td> <td>IPv6 values</td> <td>yes</td> </tr>
</table>
<dl> 
<dt><code>PF_ROUTE</code></dt> 
<dd>Return the entire routing table or a subset of it. The data is returned as a sequence of routing messages (see route(4) for the header file, format and meaning). The length of each message is contained in the message header. <p>The third level name is a protocol number, which is currently always 0. The fourth level name is an address family, which may be set to 0 to select all address families. The fifth, sixth, and seventh level names are as follows:</p> <table> <tr> <td><b>Fifth level</b></td> <td><b>Sixth Level</b></td> <td><b>Seventh Level</b></td> </tr> <tr> <td><code>NET_RT_FLAGS</code></td> <td>rtflags</td> <td>None</td> </tr> <tr> <td><code>NET_RT_DUMP</code></td> <td>None</td> <td>None or fib number</td> </tr> <tr> <td><code>NET_RT_IFLIST</code></td> <td>0 or if_index</td> <td>None</td> </tr> <tr> <td><code>NET_RT_IFMALIST</code></td> <td>0 or if_index</td> <td>None</td> </tr> <tr> <td><code>NET_RT_IFLISTL</code></td> <td>0 or if_index</td> <td>None</td> </tr> </table> <p>The <code>NET_RT_IFMALIST</code> name returns information about multicast group memberships on all interfaces if 0 is specified, or for the interface specified by <var>if_index</var>.</p> <p>The <code>NET_RT_IFLISTL</code> is like <code>NET_RT_IFLIST</code>, just returning message header structs with additional fields allowing the interface to be extended without breaking binary compatibility. The <code>NET_RT_IFLISTL</code> uses 'l' versions of the message header structures: <var>struct if_msghdrl</var> and <var>struct ifa_msghdrl</var>.</p> </dd> 
<dt><code>PF_INET</code></dt> 
<dd>Get or set various global information about the IPv4 (Internet Protocol version 4). The third level name is the protocol. The fourth level name is the variable name. The currently defined protocols and names are: <table> <tr> <td><b>Protocol</b></td> <td><b>Variable</b></td> <td><b>Type</b></td> <td><b>Changeable</b></td> </tr> <tr> <td>icmp</td> <td>bmcastecho</td> <td>integer</td> <td>yes</td> </tr> <tr> <td>icmp</td> <td>maskrepl</td> <td>integer</td> <td>yes</td> </tr> <tr> <td>ip</td> <td>forwarding</td> <td>integer</td> <td>yes</td> </tr> <tr> <td>ip</td> <td>redirect</td> <td>integer</td> <td>yes</td> </tr> <tr> <td>ip</td> <td>ttl</td> <td>integer</td> <td>yes</td> </tr> <tr> <td>udp</td> <td>checksum</td> <td>integer</td> <td>yes</td> </tr> </table> <p>The variables are as follows:</p> <dl> 
<dt><code>icmp.bmcastecho</code></dt> 
<dd>Returns 1 if an ICMP echo request to a broadcast or multicast address is to be answered.</dd> 
<dt><code>icmp.maskrepl</code></dt> 
<dd>Returns 1 if ICMP network mask requests are to be answered.</dd> 
<dt><code>ip.forwarding</code></dt> 
<dd>Returns 1 when IP forwarding is enabled for the host, meaning that the host is acting as a router.</dd> 
<dt><code>ip.redirect</code></dt> 
<dd>Returns 1 when ICMP redirects may be sent by the host. This option is ignored unless the host is routing IP packets, and should normally be enabled on all systems.</dd> 
<dt><code>ip.ttl</code></dt> 
<dd>The maximum time-to-live (hop count) value for an IP packet sourced by the system. This value applies to normal transport protocols, not to ICMP.</dd> 
<dt><code>udp.checksum</code></dt> 
<dd>Returns 1 when UDP checksums are being computed and checked. Disabling UDP checksums is strongly discouraged. <p>For variables net.inet.*.ipsec, please refer to ipsec(4).</p> </dd> </dl> </dd> 
<dt><code>PF_INET6</code></dt> 
<dd>Get or set various global information about the IPv6 (Internet Protocol version 6). The third level name is the protocol. The fourth level name is the variable name. <p>For variables net.inet6.* please refer to inet6(4). For variables net.inet6.*.ipsec6, please refer to ipsec(4).</p> </dd>
</dl> <h3>CTL_USER</h3>
<p>The string and integer information available for the CTL_USER level is detailed below. The changeable column shows whether a process with appropriate privilege may change the value.</p>
<table> <tr> <td><b>Second Level Name</b></td> <td><b>Type</b></td> <td><b>Changeable</b></td> </tr> <tr> <td><code>USER_BC_BASE_MAX</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>USER_BC_DIM_MAX</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>USER_BC_SCALE_MAX</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>USER_BC_STRING_MAX</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>USER_COLL_WEIGHTS_MAX</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>USER_CS_PATH</code></td> <td>string</td> <td>no</td> </tr> <tr> <td><code>USER_EXPR_NEST_MAX</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>USER_LINE_MAX</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>USER_POSIX2_CHAR_TERM</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>USER_POSIX2_C_BIND</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>USER_POSIX2_C_DEV</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>USER_POSIX2_FORT_DEV</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>USER_POSIX2_FORT_RUN</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>USER_POSIX2_LOCALEDEF</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>USER_POSIX2_SW_DEV</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>USER_POSIX2_UPE</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>USER_POSIX2_VERSION</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>USER_RE_DUP_MAX</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>USER_STREAM_MAX</code></td> <td>integer</td> <td>no</td> </tr> <tr> <td><code>USER_TZNAME_MAX</code></td> <td>integer</td> <td>no</td> </tr>
</table>
<dl> 
<dt><code>USER_BC_BASE_MAX</code></dt> 
<dd>The maximum ibase/obase values in the <a href="/docs/linux/man/1-bc/">bc</a>(1) utility.</dd> 
<dt><code>USER_BC_DIM_MAX</code></dt> 
<dd>The maximum array size in the <a href="/docs/linux/man/1-bc/">bc</a>(1) utility.</dd> 
<dt><code>USER_BC_SCALE_MAX</code></dt> 
<dd>The maximum scale value in the <a href="/docs/linux/man/1-bc/">bc</a>(1) utility.</dd> 
<dt><code>USER_BC_STRING_MAX</code></dt> 
<dd>The maximum string length in the <a href="/docs/linux/man/1-bc/">bc</a>(1) utility.</dd> 
<dt><code>USER_COLL_WEIGHTS_MAX</code></dt> 
<dd>The maximum number of weights that can be assigned to any entry of the LC_COLLATE order keyword in the locale definition file.</dd> 
<dt><code>USER_CS_PATH</code></dt> 
<dd>Return a value for the <code>PATH</code> environment variable that finds all the standard utilities.</dd> 
<dt><code>USER_EXPR_NEST_MAX</code></dt> 
<dd>The maximum number of expressions that can be nested within parenthesis by the <a href="/docs/linux/man/1-expr/">expr</a>(1) utility.</dd> 
<dt><code>USER_LINE_MAX</code></dt> 
<dd>The maximum length in bytes of a text-processing utility's input line.</dd> 
<dt><code>USER_POSIX2_CHAR_TERM</code></dt> 
<dd>Return 1 if the system supports at least one terminal type capable of all operations described in IEEE Std 1003.2 (“POSIX.2”), otherwise 0.</dd> 
<dt><code>USER_POSIX2_C_BIND</code></dt> 
<dd>Return 1 if the system's C-language development facilities support the C-Language Bindings Option, otherwise 0.</dd> 
<dt><code>USER_POSIX2_C_DEV</code></dt> 
<dd>Return 1 if the system supports the C-Language Development Utilities Option, otherwise 0.</dd> 
<dt><code>USER_POSIX2_FORT_DEV</code></dt> 
<dd>Return 1 if the system supports the FORTRAN Development Utilities Option, otherwise 0.</dd> 
<dt><code>USER_POSIX2_FORT_RUN</code></dt> 
<dd>Return 1 if the system supports the FORTRAN Runtime Utilities Option, otherwise 0.</dd> 
<dt><code>USER_POSIX2_LOCALEDEF</code></dt> 
<dd>Return 1 if the system supports the creation of locales, otherwise 0.</dd> 
<dt><code>USER_POSIX2_SW_DEV</code></dt> 
<dd>Return 1 if the system supports the Software Development Utilities Option, otherwise 0.</dd> 
<dt><code>USER_POSIX2_UPE</code></dt> 
<dd>Return 1 if the system supports the User Portability Utilities Option, otherwise 0.</dd> 
<dt><code>USER_POSIX2_VERSION</code></dt> 
<dd>The version of IEEE Std 1003.2 (“POSIX.2”) with which the system attempts to comply.</dd> 
<dt><code>USER_RE_DUP_MAX</code></dt> 
<dd>The maximum number of repeated occurrences of a regular expression permitted when using interval notation.</dd> 
<dt><code>USER_STREAM_MAX</code></dt> 
<dd>The minimum maximum number of streams that a process may have open at any one time.</dd> 
<dt><code>USER_TZNAME_MAX</code></dt> 
<dd>The minimum maximum number of types supported for the name of a timezone.</dd>
</dl> <h3>CTL_VM</h3>
<p>The string and integer information available for the CTL_VM level is detailed below. The changeable column shows whether a process with appropriate privilege may change the value.</p>
<table> <tr> <td><b>Second Level Name</b></td> <td><b>Type</b></td> <td><b>Changeable</b></td> </tr> <tr> <td><code>VM_LOADAVG</code></td> <td>struct loadavg</td> <td>no</td> </tr> <tr> <td><code>VM_TOTAL</code></td> <td>struct vmtotal</td> <td>no</td> </tr> <tr> <td><code>VM_SWAPPING_ENABLED</code></td> <td>integer</td> <td>maybe</td> </tr> <tr> <td><code>VM_V_FREE_MIN</code></td> <td>integer</td> <td>yes</td> </tr> <tr> <td><code>VM_V_FREE_RESERVED</code></td> <td>integer</td> <td>yes</td> </tr> <tr> <td><code>VM_V_FREE_TARGET</code></td> <td>integer</td> <td>yes</td> </tr> <tr> <td><code>VM_V_INACTIVE_TARGET</code></td> <td>integer</td> <td>yes</td> </tr> <tr> <td><code>VM_V_PAGEOUT_FREE_MIN</code></td> <td>integer</td> <td>yes</td> </tr> <tr> <td><code>VM_OVERCOMMIT</code></td> <td>integer</td> <td>yes</td> </tr>
</table>
<dl> 
<dt><code>VM_LOADAVG</code></dt> 
<dd>Return the load average history. The returned data consists of a <var>struct loadavg</var>.</dd> 
<dt><code>VM_TOTAL</code></dt> 
<dd>Return the system wide virtual memory statistics. The returned data consists of a <var>struct vmtotal</var>.</dd> 
<dt><code>VM_SWAPPING_ENABLED</code></dt> 
<dd>1 if process swapping is enabled or 0 if disabled. This variable is permanently set to 0 if the kernel was built with swapping disabled.</dd> 
<dt><code>VM_V_FREE_MIN</code></dt> 
<dd>Minimum amount of memory (cache memory plus free memory) required to be available before a process waiting on memory will be awakened.</dd> 
<dt><code>VM_V_FREE_RESERVED</code></dt> 
<dd>Processes will awaken the pageout daemon and wait for memory if the number of free and cached pages drops below this value.</dd> 
<dt><code>VM_V_FREE_TARGET</code></dt> 
<dd>The total amount of free memory (including cache memory) that the pageout daemon tries to maintain.</dd> 
<dt><code>VM_V_INACTIVE_TARGET</code></dt> 
<dd>The desired number of inactive pages that the pageout daemon should achieve when it runs. Inactive pages can be quickly inserted into process address space when needed.</dd> 
<dt><code>VM_V_PAGEOUT_FREE_MIN</code></dt> 
<dd>If the amount of free and cache memory falls below this value, the pageout daemon will enter &quot;memory conserving mode&quot; to avoid deadlock.</dd> 
<dt><code>VM_OVERCOMMIT</code></dt> 
<dd>Overcommit behaviour, as described in tuning(7).</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>FILES</h2>
<dl> 
<dt><code>&lt;sys/sysctl.h&gt;</code></dt> 
<dd>definitions for top level identifiers, second level kernel and hardware identifiers, and user level identifiers</dd> 
<dt><code>&lt;sys/socket.h&gt;</code></dt> 
<dd>definitions for second level network identifiers</dd> 
<dt><code>&lt;sys/gmon.h&gt;</code></dt> 
<dd>definitions for third level profiling identifiers</dd> 
<dt><code>&lt;vm/vm_param.h&gt;</code></dt> 
<dd>definitions for second level virtual memory identifiers</dd> 
<dt><code>&lt;netinet/in.h&gt;</code></dt> 
<dd>definitions for third level IPv4/IPv6 identifiers and fourth level IPv4/v6 identifiers</dd> 
<dt><code>&lt;netinet/icmp_var.h&gt;</code></dt> 
<dd>definitions for fourth level ICMP identifiers</dd> 
<dt><code>&lt;netinet/icmp6.h&gt;</code></dt> 
<dd>definitions for fourth level ICMPv6 identifiers</dd> 
<dt><code>&lt;netinet/udp_var.h&gt;</code></dt> 
<dd>definitions for fourth level UDP identifiers</dd>
</dl> <h2>ERRORS</h2>
<p>The following errors may be reported:</p>
<dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The buffer <var>name</var>, <var>oldp</var>, <var>newp</var>, or length pointer <var>oldlenp</var> contains an invalid address.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>name</var> array is less than two or greater than CTL_MAXNAME.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>A non-null <var>newp</var> is given and its specified length in <var>newlen</var> is too large or too small.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>The length pointed to by <var>oldlenp</var> is too short to hold the requested value.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>The smaller of either the length pointed to by <var>oldlenp</var> or the estimated size of the returned data exceeds the system limit on locked memory.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>Locking the buffer <var>oldp</var>, or a portion of the buffer if the estimated size of the data to be returned is smaller, would cause the process to exceed its per-process locked memory limit.</dd> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>The <var>name</var> array specifies an intermediate rather than terminal name.</dd> 
<dt>[<code>EISDIR</code>]</dt> 
<dd>The <var>name</var> array specifies a terminal name, but the actual name is not terminal.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The <var>name</var> array specifies a value that is unknown.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>An attempt is made to set a read-only value.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>A process without appropriate privilege attempts to set a value.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-confstr/">confstr</a>(3), kvm(3), <a href="/docs/linux/man/3-sysconf/">sysconf</a>(3), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>sysctl</code>() function first appeared in 4.4BSD.</p>
