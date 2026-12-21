---

title: "unshare(2)"
name: "unshare"
section: "2"
letter: "u"
url: "/docs/linux/man/2-unshare/"
description: "unshare – disassociate parts of the process execution context"
---

<p>unshare – disassociate parts of the process execution context</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE
#include &lt;sched.h&gt;
int unshare(int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>unshare</b>() allows a process (or thread) to disassociate parts of its execution context that are currently being shared with other processes (or threads). Part of the execution context, such as the mount namespace, is shared implicitly when a new process is created using <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) or <b><a href="/docs/linux/man/2-vfork/">vfork</a></b>(2), while other parts, such as virtual memory, may be shared by explicit request when creating a process or thread using <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2).</p>
<p>The main use of <b>unshare</b>() is to allow a process to control its shared execution context without creating a new process.</p>
<p>The <i>flags</i> argument is a bit mask that specifies which parts of the execution context should be unshared. This argument is specified by ORing together zero or more of the following constants:</p>
<dl> 
<dt><b>CLONE_FILES</b></dt> 
<dd>Reverse the effect of the <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) <b>CLONE_FILES</b> flag. Unshare the file descriptor table, so that the calling process no longer shares its file descriptors with any other process.</dd> 
<dt><b>CLONE_FS</b></dt> 
<dd>Reverse the effect of the <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) <b>CLONE_FS</b> flag. Unshare filesystem attributes, so that the calling process no longer shares its root directory (<b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2)), current directory (<b><a href="/docs/linux/man/2-chdir/">chdir</a></b>(2)), or umask (<b><a href="/docs/linux/man/2-umask/">umask</a></b>(2)) attributes with any other process.</dd> 
<dt><b>CLONE_NEWCGROUP</b> (since Linux 4.6)</dt> 
<dd>This flag has the same effect as the <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) <b>CLONE_NEWCGROUP</b> flag. Unshare the cgroup namespace. Use of <b>CLONE_NEWCGROUP</b> requires the <b>CAP_SYS_ADMIN</b> capability.</dd> 
<dt><b>CLONE_NEWIPC</b> (since Linux 2.6.19)</dt> 
<dd>This flag has the same effect as the <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) <b>CLONE_NEWIPC</b> flag. Unshare the IPC namespace, so that the calling process has a private copy of the IPC namespace which is not shared with any other process. Specifying this flag automatically implies <b>CLONE_SYSVSEM</b> as well. Use of <b>CLONE_NEWIPC</b> requires the <b>CAP_SYS_ADMIN</b> capability.</dd> 
<dt><b>CLONE_NEWNET</b> (since Linux 2.6.24)</dt> 
<dd>This flag has the same effect as the <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) <b>CLONE_NEWNET</b> flag. Unshare the network namespace, so that the calling process is moved into a new network namespace which is not shared with any previously existing process. Use of <b>CLONE_NEWNET</b> requires the <b>CAP_SYS_ADMIN</b> capability.</dd> 
<dt><b>CLONE_NEWNS</b></dt> 
<dd>This flag has the same effect as the <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) <b>CLONE_NEWNS</b> flag. Unshare the mount namespace, so that the calling process has a private copy of its namespace which is not shared with any other process. Specifying this flag automatically implies <b>CLONE_FS</b> as well. Use of <b>CLONE_NEWNS</b> requires the <b>CAP_SYS_ADMIN</b> capability. For further information, see <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7).</dd> 
<dt><b>CLONE_NEWPID</b> (since Linux 3.8)</dt> 
<dd>This flag has the same effect as the <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) <b>CLONE_NEWPID</b> flag. Unshare the PID namespace, so that the calling process has a new PID namespace for its children which is not shared with any previously existing process. The calling process is <i>not</i> moved into the new namespace. The first child created by the calling process will have the process ID 1 and will assume the role of <b><a href="/docs/linux/man/1-init/">init</a></b>(1) in the new namespace. <b>CLONE_NEWPID</b> automatically implies <b>CLONE_THREAD</b> as well. Use of <b>CLONE_NEWPID</b> requires the <b>CAP_SYS_ADMIN</b> capability. For further information, see <b><a href="/docs/linux/man/7-pid_namespaces/">pid_namespaces</a></b>(7).</dd> 
<dt><b>CLONE_NEWTIME</b> (since Linux 5.6)</dt> 
<dd>Unshare the time namespace, so that the calling process has a new time namespace for its children which is not shared with any previously existing process. The calling process is <i>not</i> moved into the new namespace. Use of <b>CLONE_NEWTIME</b> requires the <b>CAP_SYS_ADMIN</b> capability. For further information, see <b><a href="/docs/linux/man/7-time_namespaces/">time_namespaces</a></b>(7).</dd> 
<dt><b>CLONE_NEWUSER</b> (since Linux 3.8)</dt> 
<dd>This flag has the same effect as the <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) <b>CLONE_NEWUSER</b> flag. Unshare the user namespace, so that the calling process is moved into a new user namespace which is not shared with any previously existing process. As with the child process created by <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) with the <b>CLONE_NEWUSER</b> flag, the caller obtains a full set of capabilities in the new namespace.</dd>
<dd><b>CLONE_NEWUSER</b> requires that the calling process is not threaded; specifying <b>CLONE_NEWUSER</b> automatically implies <b>CLONE_THREAD</b>. Since Linux 3.9, <b>CLONE_NEWUSER</b> also automatically implies <b>CLONE_FS</b>. <b>CLONE_NEWUSER</b> requires that the user ID and group ID of the calling process are mapped to user IDs and group IDs in the user namespace of the calling process at the time of the call.</dd> 
 
<dd>For further information on user namespaces, see <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7).</dd></dl>
<dl> 
<dt><b>CLONE_NEWUTS</b> (since Linux 2.6.19)</dt> 
<dd>This flag has the same effect as the <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) <b>CLONE_NEWUTS</b> flag. Unshare the UTS IPC namespace, so that the calling process has a private copy of the UTS namespace which is not shared with any other process. Use of <b>CLONE_NEWUTS</b> requires the <b>CAP_SYS_ADMIN</b> capability.</dd> 
<dt><b>CLONE_SYSVSEM</b> (since Linux 2.6.26)</dt> 
<dd>This flag reverses the effect of the <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) <b>CLONE_SYSVSEM</b> flag. Unshare System V semaphore adjustment (<i>semadj</i>) values, so that the calling process has a new empty <i>semadj</i> list that is not shared with any other process. If this is the last process that has a reference to the process's current <i>semadj</i> list, then the adjustments in that list are applied to the corresponding semaphores, as described in <b><a href="/docs/linux/man/2-semop/">semop</a></b>(2).</dd>
</dl>
<p>In addition, <b>CLONE_THREAD</b>, <b>CLONE_SIGHAND</b>, and <b>CLONE_VM</b> can be specified in <i>flags</i> if the caller is single threaded (i.e., it is not sharing its address space with another process or thread). In this case, these flags have no effect. (Note also that specifying <b>CLONE_THREAD</b> automatically implies <b>CLONE_VM</b>, and specifying <b>CLONE_VM</b> automatically implies <b>CLONE_SIGHAND</b>.) If the process is multithreaded, then the use of these flags results in an error.</p>
<p>If <i>flags</i> is specified as zero, then <b>unshare</b>() is a no-op; no changes are made to the calling process's execution context.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On failure, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid bit was specified in <i>flags</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>CLONE_THREAD</b>, <b>CLONE_SIGHAND</b>, or <b>CLONE_VM</b> was specified in <i>flags</i>, and the caller is multithreaded.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>CLONE_NEWIPC</b> was specified in <i>flags</i>, but the kernel was not configured with the <b>CONFIG_SYSVIPC</b> and <b>CONFIG_IPC_NS</b> options.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>CLONE_NEWNET</b> was specified in <i>flags</i>, but the kernel was not configured with the <b>CONFIG_NET_NS</b> option.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>CLONE_NEWPID</b> was specified in <i>flags</i>, but the kernel was not configured with the <b>CONFIG_PID_NS</b> option.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>CLONE_NEWUSER</b> was specified in <i>flags</i>, but the kernel was not configured with the <b>CONFIG_USER_NS</b> option.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>CLONE_NEWUTS</b> was specified in <i>flags</i>, but the kernel was not configured with the <b>CONFIG_UTS_NS</b> option.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>CLONE_NEWPID</b> was specified in <i>flags</i>, but the process has previously called <b>unshare</b>() with the <b>CLONE_NEWPID</b> flag.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Cannot allocate sufficient memory to copy parts of caller's context that need to be unshared.</dd> 
<dt><b>ENOSPC</b> (since Linux 3.7)</dt> 
<dd><b>CLONE_NEWPID</b> was specified in flags, but the limit on the nesting depth of PID namespaces would have been exceeded; see <b><a href="/docs/linux/man/7-pid_namespaces/">pid_namespaces</a></b>(7).</dd> 
<dt><b>ENOSPC</b> (since Linux 4.9; beforehand <b>EUSERS</b>)</dt> 
<dd><b>CLONE_NEWUSER</b> was specified in <i>flags</i>, and the call would cause the limit on the number of nested user namespaces to be exceeded. See <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7).</dd>
<dd>From Linux 3.11 to Linux 4.8, the error diagnosed in this case was <b>EUSERS</b>.</dd></dl>
<dl> 
<dt><b>ENOSPC</b> (since Linux 4.9)</dt> 
<dd>One of the values in <i>flags</i> specified the creation of a new user namespace, but doing so would have caused the limit defined by the corresponding file in <i>/proc/sys/user</i> to be exceeded. For further details, see <b><a href="/docs/linux/man/7-namespaces/">namespaces</a></b>(7).</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling process did not have the required privileges for this operation.</dd> 
<dt><b>EPERM</b></dt> 
<dd><b>CLONE_NEWUSER</b> was specified in <i>flags</i>, but either the effective user ID or the effective group ID of the caller does not have a mapping in the parent namespace (see <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7)).</dd> 
<dt><b>EPERM</b> (since Linux 3.9)</dt> 
<dd><b>CLONE_NEWUSER</b> was specified in <i>flags</i> and the caller is in a chroot environment (i.e., the caller's root directory does not match the root directory of the mount namespace in which it resides).</dd> 
<dt><b>EUSERS</b> (from Linux 3.11 to Linux 4.8)</dt> 
<dd><b>CLONE_NEWUSER</b> was specified in <i>flags</i>, and the limit on the number of nested user namespaces would be exceeded. See the discussion of the <b>ENOSPC</b> error above.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.16.</p> <h2>NOTES</h2>
<p>Not all of the process attributes that can be shared when a new process is created using <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) can be unshared using <b>unshare</b>(). In particular, as at kernel 3.8, <b>unshare</b>() does not implement flags that reverse the effects of <b>CLONE_SIGHAND</b>, <b>CLONE_THREAD</b>, or <b>CLONE_VM</b>. Such functionality may be added in the future, if required.</p>
<p>Creating all kinds of namespace, except user namespaces, requires the <b>CAP_SYS_ADMIN</b> capability. However, since creating a user namespace automatically confers a full set of capabilities, creating both a user namespace and any other type of namespace in the same <b>unshare</b>() call does not require the <b>CAP_SYS_ADMIN</b> capability in the original namespace.</p> <h2>EXAMPLES</h2>
<p>The program below provides a simple implementation of the <b><a href="/docs/linux/man/1-unshare/">unshare</a></b>(1) command, which unshares one or more namespaces and executes the command supplied in its command-line arguments. Here's an example of the use of this program, running a shell in a new mount namespace, and verifying that the original shell and the new shell are in separate mount namespaces:</p>

<pre>$<b> readlink /proc/$$/ns/mnt</b>;
mnt:[4026531840]
$<b> sudo ./unshare -m /bin/bash</b>;
#<b> readlink /proc/$$/ns/mnt</b>;
mnt:[4026532325]
</pre><p>The differing output of the two <b><a href="/docs/linux/man/1-readlink/">readlink</a></b>(1) commands shows that the two shells are in different mount namespaces.</p> <h3>Program source</h3>

<pre>/* unshare.c
   A simple implementation of the unshare(1) command: unshare
   namespaces and execute a command.
*/
#define _GNU_SOURCE
#include &lt;err.h&gt;
#include &lt;sched.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
static void
usage(char *pname)
{
    fprintf(stderr, &quot;Usage: %s [options] program [arg...]\n&quot;, pname);
    fprintf(stderr, &quot;Options can be:\n&quot;);
    fprintf(stderr, &quot;    -C   unshare cgroup namespace\n&quot;);
    fprintf(stderr, &quot;    -i   unshare IPC namespace\n&quot;);
    fprintf(stderr, &quot;    -m   unshare mount namespace\n&quot;);
    fprintf(stderr, &quot;    -n   unshare network namespace\n&quot;);
    fprintf(stderr, &quot;    -p   unshare PID namespace\n&quot;);
    fprintf(stderr, &quot;    -t   unshare time namespace\n&quot;);
    fprintf(stderr, &quot;    -u   unshare UTS namespace\n&quot;);
    fprintf(stderr, &quot;    -U   unshare user namespace\n&quot;);
    exit(EXIT_FAILURE);
}
int
main(int argc, char *argv[])
{
    int flags, opt;
    flags = 0;
    while ((opt = getopt(argc, argv, &quot;CimnptuU&quot;)) != -1) {
        switch (opt) {
        case 'C': flags |= CLONE_NEWCGROUP;     break;
        case 'i': flags |= CLONE_NEWIPC;        break;
        case 'm': flags |= CLONE_NEWNS;         break;
        case 'n': flags |= CLONE_NEWNET;        break;
        case 'p': flags |= CLONE_NEWPID;        break;
        case 't': flags |= CLONE_NEWTIME;       break;
        case 'u': flags |= CLONE_NEWUTS;        break;
        case 'U': flags |= CLONE_NEWUSER;       break;
        default:  usage(argv[0]);
        }
    }
    if (optind &gt;= argc)
        usage(argv[0]);
    if (unshare(flags) == -1)
        err(EXIT_FAILURE, &quot;unshare&quot;);
    execvp(argv[optind], &amp;argv[optind]);
    err(EXIT_FAILURE, &quot;execvp&quot;);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-unshare/">unshare</a></b>(1), <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-kcmp/">kcmp</a></b>(2), <b><a href="/docs/linux/man/2-setns/">setns</a></b>(2), <b><a href="/docs/linux/man/2-vfork/">vfork</a></b>(2), <b><a href="/docs/linux/man/7-namespaces/">namespaces</a></b>(7)</p>
<p><i>Documentation/userspace-api/unshare.rst</i> in the Linux kernel source tree</p>
