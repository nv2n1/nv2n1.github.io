---
title: "procps_misc(3)"
name: "procps_misc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-procps_misc/"
description: "procps_misc – API for miscellaneous information in the /proc filesystem"
---

<p>procps_misc – API for miscellaneous information in the /proc filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libproc2/misc.h&gt;
Platform Particulars
long         procps_cpu_count (void);
long         procps_hertz_get (void);
unsigned int procps_pid_length (void);
int          procps_linux_version (void);
Runtime Particulars
int   procps_container_uptime (double *uptime_secs);
int   procps_loadavg (double *av1, double *av5, double *av15);
int   procps_uptime (double *uptime_secs, double *idle_secs);
int   procps_uptime_snprint ( char *restrict str, size_t size, double uptime_secs, const int pretty);
char *procps_uptime_sprint (void);
char *procps_uptime_sprint_short (void);
int   procps_users (void);
Namespace Particulars
int         procps_ns_get_id (const char *name);
const char *procps_ns_get_name (int id);
int         procps_ns_read_pid (int pid, struct procps_ns *nsp);
Mask Name Resolving
int procps_sigmask_names (char *const str, size_t size , const char *sigmask);
int procps_capmask_names (char *const str, size_t size,  const char *capmask);
Link with -lproc2.</code></pre><h2>DESCRIPTION</h2>
<p><b>procps_cpu_count</b>() returns the number of CPUs that are currently online as <b>sysconf(</b><i>_SC_NPROCESSORS_ONLY</i><b>)</b> or an assumed <i>1</i>.</p>
<p><b>procps_hertz_get</b>() returns the number of clock ticks per second as <b>sysconf(</b><i>_SC_CLK_TCK</i><b>)</b> or an assumed <i>100</i>. Dividing tics by this value yields seconds.</p>
<p><b>procps_pid_length</b>() returns the maximum string length for a PID on the system. For example, if the largest possible PID value on was 123, then the length would be 3. If the file <i>/proc/sys/kernel/pid_max</i> is unreadable, the value is assumed to be <i>5</i>.</p>
<p><b>procps_linux_version</b>() returns the current Linux version as an encoded integer. On non-Linux systems that have an emulated proc filesystem this function returns the version of the Linux emulation instead. The version consists of three positive integers representing the major, minor and patch levels. The following macros are provided for encoding a given Linux version or separating out the components of the current version.</p> <p>LINUX_VERSION( major , minor , patch )</p>
<p>LINUX_VERSION_MAJOR( ver )</p>
<p>LINUX_VERSION_MINOR( ver )</p>
<p>LINUX_VERSION_PATCH( ver )</p> <p><b>procps_loadavg</b>() fetches the system load average and puts the 1, 5 and 15 minute averages into location(s) specified by any pointer which is not <i>NULL</i>.</p>
<p><b>procps_container_uptime</b>() returns the uptime of a container into location specified by the pointer if it is not <i>NULL</i>. This is currently determined by the elapsed time of PID 1, which could be given with the command:</p>

<pre>$ <b>ps -o etimes 1</b>
ELAPSED
12345
</pre><p>There is no concept of idle time in a container so <b>procps_container_uptime</b>() doesn't have that parameter.</p>
<p><b>procps_uptime</b>() returns uptime and/or idle seconds into location(s) specified by any pointer which is not <i>NULL</i>. The <b>sprint</b> varieties return a human-readable string in one of two forms.</p> <p>HH:MM:SS up HH:MM, # users, load average: 1, 5, 15 MM averages</p>
<p>up HH, MM</p> <p><b>procps_uptime_snprint</b>() Uses the given buffer <i>str</i> of <i>size</i> length to fill in the uptime string instead of a statically allocated buffer. The function requires the <i>uptime_secs</i> value, which can be obtained from <b>procps_uptime</b>() or <b>procps_container_uptime</b>() and the <i>pretty</i> flag determines if the output is standard or pretty/short.</p>
<p><b>procps_users</b>() returns the number of users on the system. This value comes from <b><a href="/docs/linux/man/3-sd_get_sessions/">sd_get_sessions</a></b>(3) and counting the sessions of user, user-early and user-incomplete class or enumerating through <b><a href="/docs/linux/man/3-getutent/">getutent</a></b>(3).</p>
<p><b>procps_ns_get_id</b>() returns the integer id (enum namespace_type) of the namespace for the given namespace <i>name</i>.</p>
<p><b>procps_ns_get_name</b>() returns the name of the namespace for the given <i>id</i> (enum namespace_type).</p>
<p><b>procps_ns_read_pid</b>() returns the inodes for the namespaces of the given process in the procps_ns structure pointed to by <i>nsp</i>. Those inodes will appear in the order proscribed by enum namespace_type.</p>
 <pre>enum namespace_type {
    PROCPS_NS_CGROUP,
    PROCPS_NS_IPC,
    PROCPS_NS_MNT,
    PROCPS_NS_NET,
    PROCPS_NS_PID,
    PROCPS_NS_TIME,
    PROCPS_NS_USER,
    PROCPS_NS_UTS
};</pre> <p><b>procps_sigmask_names</b>() Fills <i>str</i> with a human-readable text string of up to <i>size</i> bytes of the signals set in the hexadecimal signal mask <i>sigmask</i>, see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7). If the list of signals exceeds <i>size</i> bytes, the string will be truncated and will end with a '+'. It is up to the calling program to ensure that <i>str</i> is correctly allocated with at least <i>size</i> bytes.</p>
<p><b>procps_capmask_names</b>() Fills <i>str</i> with a human-readable text string of up to <i>size</i> bytes of the capabilites set in the hexadecimal capability mask <i>capmask</i>, see <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7). If the list of capabilities exceeds <i>size</i> bytes, the string will be truncated and will end with a '+'. It is up to the calling program to ensure that <i>str</i> is correctly allocated with at least <i>size</i> bytes.</p>
<p>For a process that has no capabilities or all capabilities the string will be &quot;-&quot; and &quot;full&quot; respectively.</p>
 <h2>RETURN VALUE</h2> <h3>Functions Returning an ‘int’ or ‘long’</h3>
<p>An error will be indicated by a negative number that is always the inverse of some well known errno.h value.</p> <h3>Functions Returning an ‘address’</h3>
<p>An error will be indicated by a NULL return pointer with the reason found in the formal errno value.</p> <h2>FILES</h2>
<dl> 
<dt><i>/proc/loadavg</i></dt> 
<dd>The raw values for load average.</dd> 
<dt><i>/proc/sys/kernel/osrelease</i></dt> 
<dd>Contains the release version of the Linux kernel or proc filesystem.</dd> 
<dt><i>/proc/sys/kernel/pid_max</i></dt> 
<dd>Contains the value at which PIDs wrap around, one greater than the maximum PID value.</dd> 
<dt><i>/proc/uptime</i></dt> 
<dd>The raw values for system uptime and idle time.</dd> 
<dt><i>/proc/</i>PID<i>/ns</i></dt> 
<dd>contains the set of namespaces for a particular <i>PID</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>procps</b>(3), <b>procps_pids</b>(3), <b><a href="/docs/linux/man/3-getutent/">getutent</a></b>(3), <b><a href="/docs/linux/man/3-sd_get_sessions/">sd_get_sessions</a></b>(3), <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</p>
