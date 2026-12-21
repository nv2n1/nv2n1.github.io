---

title: "setns(2)"
name: "setns"
section: "2"
letter: "s"
url: "/docs/linux/man/2-setns/"
description: "setns – reassociate thread with a namespace"
---

<p>setns – reassociate thread with a namespace</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include &lt;sched.h&gt;
int setns(int fd, int nstype);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>setns</b>() system call allows the calling thread to move into different namespaces. The <i>fd</i> argument is one of the following:</p>
<dl> 
<dt>•</dt> 
<dd>a file descriptor referring to one of the magic links in a <i>/proc/</i>pid<i>/ns/</i> directory (or a bind mount to such a link);</dd> 
<dt>•</dt> 
<dd>a PID file descriptor (see <b><a href="/docs/linux/man/2-pidfd_open/">pidfd_open</a></b>(2)).</dd>
</dl>
<p>The <i>nstype</i> argument is interpreted differently in each case.</p> <h3>fd refers to a <i>/proc/</i>pid<i>/ns/</i> link</h3>
<p>If <i>fd</i> refers to a <i>/proc/</i>pid<i>/ns/</i> link, then <b>setns</b>() reassociates the calling thread with the namespace associated with that link, subject to any constraints imposed by the <i>nstype</i> argument. In this usage, each call to <b>setns</b>() changes just one of the caller's namespace memberships.</p>
<p>The <i>nstype</i> argument specifies which type of namespace the calling thread may be reassociated with. This argument can have <i>one</i> of the following values:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Allow any type of namespace to be joined.</dd> 
<dt><b>CLONE_NEWCGROUP</b> (since Linux 4.6)</dt> 
<dd><i>fd</i> must refer to a cgroup namespace.</dd> 
<dt><b>CLONE_NEWIPC</b> (since Linux 3.0)</dt> 
<dd><i>fd</i> must refer to an IPC namespace.</dd> 
<dt><b>CLONE_NEWNET</b> (since Linux 3.0)</dt> 
<dd><i>fd</i> must refer to a network namespace.</dd> 
<dt><b>CLONE_NEWNS</b> (since Linux 3.8)</dt> 
<dd><i>fd</i> must refer to a mount namespace.</dd> 
<dt><b>CLONE_NEWPID</b> (since Linux 3.8)</dt> 
<dd><i>fd</i> must refer to a descendant PID namespace.</dd> 
<dt><b>CLONE_NEWTIME</b> (since Linux 5.8)</dt> 
<dd><i>fd</i> must refer to a time namespace.</dd> 
<dt><b>CLONE_NEWUSER</b> (since Linux 3.8)</dt> 
<dd><i>fd</i> must refer to a user namespace.</dd> 
<dt><b>CLONE_NEWUTS</b> (since Linux 3.0)</dt> 
<dd><i>fd</i> must refer to a UTS namespace.</dd>
</dl>
<p>Specifying <i>nstype</i> as 0 suffices if the caller knows (or does not care) what type of namespace is referred to by <i>fd</i>. Specifying a nonzero value for <i>nstype</i> is useful if the caller does not know what type of namespace is referred to by <i>fd</i> and wants to ensure that the namespace is of a particular type. (The caller might not know the type of the namespace referred to by <i>fd</i> if the file descriptor was opened by another process and, for example, passed to the caller via a UNIX domain socket.)</p> <h3>fd is a PID file descriptor</h3>
<p>Since Linux 5.8, <i>fd</i> may refer to a PID file descriptor obtained from <b><a href="/docs/linux/man/2-pidfd_open/">pidfd_open</a></b>(2) or <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2). In this usage, <b>setns</b>() atomically moves the calling thread into one or more of the same namespaces as the thread referred to by <i>fd</i>.</p>
<p>The <i>nstype</i> argument is a bit mask specified by ORing together <i>one or more</i> of the <b>CLONE_NEW*</b> namespace constants listed above. The caller is moved into each of the target thread's namespaces that is specified in <i>nstype</i>; the caller's memberships in the remaining namespaces are left unchanged.</p>
<p>For example, the following code would move the caller into the same user, network, and UTS namespaces as PID 1234, but would leave the caller's other namespace memberships unchanged:</p>

<pre>int fd = pidfd_open(1234, 0);
setns(fd, CLONE_NEWUSER | CLONE_NEWNET | CLONE_NEWUTS);
</pre><h3>Details for specific namespace types</h3>
<p>Note the following details and restrictions when reassociating with specific namespace types:</p>
<dl> 
<dt>User namespaces</dt> 
<dd>A process reassociating itself with a user namespace must have the <b>CAP_SYS_ADMIN</b> capability in the target user namespace. (This necessarily implies that it is only possible to join a descendant user namespace.) Upon successfully joining a user namespace, a process is granted all capabilities in that namespace, regardless of its user and group IDs.</dd>
<dd>A multithreaded process may not change user namespace with <b>setns</b>().</dd> 
 
<dd>It is not permitted to use <b>setns</b>() to reenter the caller's current user namespace. This prevents a caller that has dropped capabilities from regaining those capabilities via a call to <b>setns</b>().</dd> 
 
<dd>For security reasons, a process can't join a new user namespace if it is sharing filesystem-related attributes (the attributes whose sharing is controlled by the <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) <b>CLONE_FS</b> flag) with another process.</dd> 
 
<dd>For further details on user namespaces, see <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7).</dd></dl>
<dl> 
<dt>Mount namespaces</dt> 
<dd>Changing the mount namespace requires that the caller possess both <b>CAP_SYS_CHROOT</b> and <b>CAP_SYS_ADMIN</b> capabilities in its own user namespace and <b>CAP_SYS_ADMIN</b> in the user namespace that owns the target mount namespace.</dd>
<dd>A process can't join a new mount namespace if it is sharing filesystem-related attributes (the attributes whose sharing is controlled by the <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) <b>CLONE_FS</b> flag) with another process.</dd> 
 
<dd>See <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7) for details on the interaction of user namespaces and mount namespaces.</dd></dl>
<dl> 
<dt>PID namespaces</dt> 
<dd>In order to reassociate itself with a new PID namespace, the caller must have the <b>CAP_SYS_ADMIN</b> capability both in its own user namespace and in the user namespace that owns the target PID namespace.</dd>
<dd>Reassociating the PID namespace has somewhat different from other namespace types. Reassociating the calling thread with a PID namespace changes only the PID namespace that subsequently created child processes of the caller will be placed in; it does not change the PID namespace of the caller itself.</dd> 
 
<dd>Reassociating with a PID namespace is allowed only if the target PID namespace is a descendant (child, grandchild, etc.) of, or is the same as, the current PID namespace of the caller.</dd> 
 
<dd>For further details on PID namespaces, see <b><a href="/docs/linux/man/7-pid_namespaces/">pid_namespaces</a></b>(7).</dd></dl>
<dl> 
<dt>Cgroup namespaces</dt> 
<dd>In order to reassociate itself with a new cgroup namespace, the caller must have the <b>CAP_SYS_ADMIN</b> capability both in its own user namespace and in the user namespace that owns the target cgroup namespace.</dd>
<dd>Using <b>setns</b>() to change the caller's cgroup namespace does not change the caller's cgroup memberships.</dd></dl>
<dl> 
<dt>Time namespaces</dt> 
<dd>In order to reassociate itself with a new time namespace, the caller must have the <b>CAP_SYS_ADMIN</b> capability both in its own user namespace and in the user namespace that owns the target namespace.</dd>
<dd>A multithreaded process may not change time namespace with <b>setns</b>().</dd></dl>
<dl> 
<dt>Network, IPC, and UTS namespaces</dt> 
<dd>In order to reassociate itself with a new network, IPC, time, or UTS namespace, the caller must have the <b>CAP_SYS_ADMIN</b> capability both in its own user namespace and in the user namespace that owns the target namespace.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>setns</b>() returns 0. On failure, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not a valid file descriptor.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>fd</i> refers to a namespace whose type does not match that specified in <i>nstype</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>There is a problem with reassociating the thread with the specified namespace.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The caller tried to join an ancestor (parent, grandparent, and so on) PID namespace.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The caller attempted to join the user namespace in which it is already a member.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The caller shares filesystem (<b>CLONE_FS</b>) state (in particular, the root directory) with other processes and tried to join a new user namespace.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The caller is multithreaded and tried to join a new user namespace.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>fd</i> is a PID file descriptor and <i>nstype</i> is invalid (e.g., it is 0).</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Cannot allocate sufficient memory to change the specified namespace.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling thread did not have the required capability for this operation.</dd> 
<dt><b>ESRCH</b></dt> 
<dd><i>fd</i> is a PID file descriptor but the process it refers to no longer exists (i.e., it has terminated and been waited on).</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>VERSIONS</h2>
<p>Linux 3.0, glibc 2.14.</p> <h2>NOTES</h2>
<p>For further information on the <i>/proc/</i>pid<i>/ns/</i> magic links, see <b><a href="/docs/linux/man/7-namespaces/">namespaces</a></b>(7).</p>
<p>Not all of the attributes that can be shared when a new thread is created using <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) can be changed using <b>setns</b>().</p> <h2>EXAMPLES</h2>
<p>The program below takes two or more arguments. The first argument specifies the pathname of a namespace file in an existing <i>/proc/</i>pid<i>/ns/</i> directory. The remaining arguments specify a command and its arguments. The program opens the namespace file, joins that namespace using <b>setns</b>(), and executes the specified command inside that namespace.</p>
<p>The following shell session demonstrates the use of this program (compiled as a binary named <i>ns_exec</i>) in conjunction with the <b>CLONE_NEWUTS</b> example program in the <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) man page (complied as a binary named <i>newuts</i>).</p>
<p>We begin by executing the example program in <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) in the background. That program creates a child in a separate UTS namespace. The child changes the hostname in its namespace, and then both processes display the hostnames in their UTS namespaces, so that we can see that they are different.</p>

<pre>$<b> su</b>;                   # Need privilege for namespace operations
Password:
#<b> ./newuts bizarro &amp;</b>
[1] 3549
clone() returned 3550
uts.nodename in child:  bizarro
uts.nodename in parent: antero
#<b> uname -n</b>;             # Verify hostname in the shell
antero
</pre><p>We then run the program shown below, using it to execute a shell. Inside that shell, we verify that the hostname is the one set by the child created by the first program:</p>

<pre>#<b> ./ns_exec /proc/3550/ns/uts /bin/bash</b>;
#<b> uname -n</b>;             # Executed in shell started by ns_exec
bizarro
</pre><h3>Program source</h3>
<pre>#define _GNU_SOURCE
#include &lt;err.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;sched.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
int
main(int argc, char *argv[])
{
    int fd;
    if (argc &lt; 3) {
        fprintf(stderr, &quot;%s /proc/PID/ns/FILE cmd args...\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    /* Get file descriptor for namespace; the file descriptor is opened
       with O_CLOEXEC so as to ensure that it is not inherited by the
       program that is later executed.  */
    fd = open(argv[1], O_RDONLY | O_CLOEXEC);
    if (fd == -1)
        err(EXIT_FAILURE, &quot;open&quot;);
    if (setns(fd, 0) == -1)       /* Join that namespace */
        err(EXIT_FAILURE, &quot;setns&quot;);
    execvp(argv[2], &amp;argv[2]);    /* Execute a command in namespace */
    err(EXIT_FAILURE, &quot;execvp&quot;);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nsenter/">nsenter</a></b>(1), <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-unshare/">unshare</a></b>(2), <b><a href="/docs/linux/man/2-vfork/">vfork</a></b>(2), <b><a href="/docs/linux/man/7-namespaces/">namespaces</a></b>(7), <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7)</p>
