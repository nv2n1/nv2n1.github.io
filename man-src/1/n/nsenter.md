---

title: "nsenter(1)"
name: "nsenter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nsenter/"
description: "nsenter – run program in different namespaces"
---

<p>nsenter – run program in different namespaces</p> <h2>SYNOPSIS</h2>
<pre><code>nsenter [options] [program [arguments]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nsenter</b> command executes <i>program</i> in the namespace(s) that are specified in the command-line options (described below). If <i>program</i> is not given, then &quot;${SHELL}&quot; is run (default: <i>/bin/sh</i>).</p>
<p>Enterable namespaces are:</p>
<p><b>mount namespace</b></p>
<p>Mounting and unmounting filesystems will not affect the rest of the system, except for filesystems which are explicitly marked as shared (with <b>mount --make-shared</b>; see <i>/proc/self/mountinfo</i> for the <b>shared</b> flag). For further details, see <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7) and the discussion of the <b>CLONE_NEWNS</b> flag in <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2).</p>
<p><b>UTS namespace</b></p>
<p>Setting hostname or domainname will not affect the rest of the system. For further details, see <b><a href="/docs/linux/man/7-uts_namespaces/">uts_namespaces</a></b>(7).</p>
<p><b>IPC namespace</b></p>
<p>The process will have an independent namespace for POSIX message queues as well as System V message queues, semaphore sets and shared memory segments. For further details, see <b><a href="/docs/linux/man/7-ipc_namespaces/">ipc_namespaces</a></b>(7).</p>
<p><b>network namespace</b></p>
<p>The process will have independent IPv4 and IPv6 stacks, IP routing tables, firewall rules, the <i>/proc/net</i> and <i>/sys/class/net</i> directory trees, sockets, etc. For further details, see <b><a href="/docs/linux/man/7-network_namespaces/">network_namespaces</a></b>(7).</p>
<p><b>PID namespace</b></p>
<p>Children will have a set of PID to process mappings separate from the <b>nsenter</b> process. <b>nsenter</b> will fork by default if changing the PID namespace, so that the new program and its children share the same PID namespace and are visible to each other. If <b>--no-fork</b> is used, the new program will be exec’ed without forking. For further details, see <b><a href="/docs/linux/man/7-pid_namespaces/">pid_namespaces</a></b>(7).</p>
<p><b>user namespace</b></p>
<p>The process will have a distinct set of UIDs, GIDs and capabilities. For further details, see <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7).</p>
<p><b>cgroup namespace</b></p>
<p>The process will have a virtualized view of <i>/proc/self/cgroup</i>, and new cgroup mounts will be rooted at the namespace cgroup root. For further details, see <b><a href="/docs/linux/man/7-cgroup_namespaces/">cgroup_namespaces</a></b>(7).</p>
<p><b>time namespace</b></p>
<p>The process can have a distinct view of <b>CLOCK_MONOTONIC</b> and/or <b>CLOCK_BOOTTIME</b> which can be changed using <i>/proc/self/timens_offsets</i>. For further details, see <b><a href="/docs/linux/man/7-time_namespaces/">time_namespaces</a></b>(7).</p>
<p>If you want to create a new namespace, use <b><a href="/docs/linux/man/1-unshare/">unshare</a></b>(1). Once created, you can run a program in it using <b>nsenter</b>.</p> <h2>OPTIONS</h2>
<p>Various of the options below that relate to namespaces take an optional <i>file</i> argument. This should be one of the <i>/proc/[pid]/ns/*</i> files described in <b><a href="/docs/linux/man/7-namespaces/">namespaces</a></b>(7), or the pathname of a bind mount that was created on one of those files.</p>
<p><b>-a</b>, <b>--all</b></p>
<p>Enter all namespaces of the target process by the default <i>/proc/&lt;pid&gt;/ns/*</i> namespace paths. The default paths to the target process namespaces may be overridden by namespace-specific options (e.g., <b>--all --mount=</b><i>path</i>).</p><p>The user namespace will be ignored if it is the same as the caller’s current user namespace. It prevents a caller that has dropped capabilities from regaining those capabilities via a call to <b><a href="/docs/linux/man/2-setns/">setns</a></b>(2). See the man page for more details.</p> <p><b>-t</b>, <b>--target</b> <i>PID</i>[<b>:</b><i>inode</i>]</p>
<p>Specify a target process to get contexts from. The paths to the contexts specified by <i>PID</i> are:</p>
<p><i>/proc/pid/ns/mnt</i></p>
<p>the mount namespace</p>
<p><i>/proc/pid/ns/uts</i></p>
<p>the UTS namespace</p>
<p><i>/proc/pid/ns/ipc</i></p>
<p>the IPC namespace</p>
<p><i>/proc/pid/ns/net</i></p>
<p>the network namespace</p>
<p><i>/proc/pid/ns/pid</i></p>
<p>the PID namespace</p>
<p><i>/proc/pid/ns/user</i></p>
<p>the user namespace</p>
<p><i>/proc/pid/ns/cgroup</i></p>
<p>the cgroup namespace</p>
<p><i>/proc/pid/ns/time</i></p>
<p>the time namespace</p>
<p><i>/proc/pid/root</i></p>
<p>the root directory</p>
<p><i>/proc/pid/cwd</i></p>
<p>the working directory respectively</p>
<p>Optionally, a process can be addressed with the format <i>PID</i><b>:</b><i>inode</i>. The <i>inode</i> identifies the unique process’s file descriptor. To retrieve a process’s inode number you can use the <b><a href="/docs/linux/man/1-getino/">getino</a></b>(1) utility.</p> <p><b>-m</b>, <b>--mount</b>[<b>=</b><i>file</i>|<b>=:</b><i>nsid</i>]</p>
<p>Enter the mount namespace. If no argument is specified, enter the mount namespace of the target process. If <i>file</i> or <b>:</b><i>nsid</i> is specified, enter the mount namespace specified by <i>file</i> or <i>nsid</i>.</p>
<p><b>-u</b>, <b>--uts</b>[<b>=</b><i>file</i>|<b>=:</b><i>nsid</i>]</p>
<p>Enter the UTS namespace. If no argument is specified, enter the UTS namespace of the target process. If <i>file</i> or <b>:</b><i>nsid</i> is specified, enter the UTS namespace specified by <i>file</i> or <i>nsid</i>.</p>
<p><b>-i</b>, <b>--ipc</b>[<b>=</b><i>file</i>|<b>=:</b><i>nsid</i>]</p>
<p>Enter the IPC namespace. If no argument is specified, enter the IPC namespace of the target process. If <i>file</i> or <b>:</b><i>nsid</i> is specified, enter the IPC namespace specified by <i>file</i> or <i>nsid</i>.</p>
<p><b>-n</b>, <b>--net</b>[<b>=</b><i>file</i>|<b>=:</b><i>nsid</i>]</p>
<p>Enter the network namespace. If no argument is specified, enter the network namespace of the target process. If <i>file</i> or <b>:</b><i>nsid</i> is specified, enter the network namespace specified by <i>file</i> or <i>nsid</i>.</p>
<p><b>-N</b>, <b>--net-socket</b> <i>fd</i></p>
<p>Enter the network namespace of the target process’s socket. It requires <b>--target</b> process specified. Supported since Linux 5.6.</p>
<p><b>-p</b>, <b>--pid</b>[<b>=</b><i>file</i>|<b>=:</b><i>nsid</i>]</p>
<p>Enter the PID namespace. If no argument is specified, enter the PID namespace of the target process. If <i>file</i> or <b>:</b><i>nsid</i> is specified, enter the PID namespace specified by <i>file</i> or <i>nsid</i>.</p>
<p><b>-U</b>, <b>--user</b>[<b>=</b><i>file</i>|<b>=:</b><i>nsid</i>]</p>
<p>Enter the user namespace. If no argument is specified, enter the user namespace of the target process. If <i>file</i> or <b>:</b><i>nsid</i> is specified, enter the user namespace specified by <i>file</i> or <i>nsid</i>. See also the <b>--setuid</b> and <b>--setgid</b> options.</p>
<p><b>--user-parent</b></p>
<p>Enter the parent user namespace. Parent user namespace will be acquired from any other enabled namespace. If combined with <b>--user</b> option the parent user namespace will be fetched from the user namespace and replace it.</p>
<p><b>-C</b>, <b>--cgroup</b>[<b>=</b><i>file</i>|<b>=:</b><i>nsid</i>]</p>
<p>Enter the cgroup namespace. If no argument is specified, enter the cgroup namespace of the target process. If <i>file</i> or <b>:</b><i>nsid</i> is specified, enter the cgroup namespace specified by <i>file</i> or <i>nsid</i>.</p>
<p><b>-T</b>, <b>--time</b>[<b>=</b><i>file</i>|<b>=:</b><i>nsid</i>]</p>
<p>Enter the time namespace. If no argument is specified, enter the time namespace of the target process. If <i>file</i> or <b>:</b><i>nsid</i> is specified, enter the time namespace specified by <i>file</i> or <i>nsid</i>.</p>
<p><b>-G</b>, <b>--setgid</b> <i>gid</i></p>
<p>Set the group ID which will be used in the entered namespace and drop supplementary groups. <b>nsenter</b> always sets GID for user namespaces, the default is 0. If the argument &quot;follow&quot; is specified the GID of the target process is used.</p>
<p><b>-S</b>, <b>--setuid</b> <i>uid</i></p>
<p>Set the user ID which will be used in the entered namespace. <b>nsenter</b> always sets UID for user namespaces, the default is 0. If the argument &quot;follow&quot; is specified the UID of the target process is used.</p>
<p><b>--keep-caps</b></p>
<p>When the <b>--user</b> option is given, ensure that capabilities granted in the user namespace are preserved in the child process.</p>
<p><b>--preserve-credentials</b></p>
<p>Don’t modify UID and GID when entering the user namespace. The default is to drop supplementary groups and set GID and UID to 0.</p>
<p><b>-r</b>, <b>--root</b>[<b>=</b><i>directory</i>]</p>
<p>Set the root directory. If no directory is specified, set the root directory to the root directory of the target process. If directory is specified, set the root directory to the specified directory. The specified <i>directory</i> is opened before switching to the requested namespaces.</p>
<p><b>-w</b>, <b>--wd</b>[<b>=</b><i>directory</i>]</p>
<p>Set the working directory. If no directory is specified, set the working directory to the working directory of the target process. If directory is specified, set the working directory to the specified directory. The specified <i>directory</i> is opened before switching to the requested namespaces, which means the specified directory works as a &quot;tunnel&quot; to the current namespace. See also <b>--wdns</b>.</p>
<p><b>-W</b>, <b>--wdns</b>[<b>=</b><i>directory</i>]</p>
<p>Set the working directory. The <i>directory</i> is opened after switching to the requested namespaces and after calling <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2). The options <b>--wd</b> and <b>--wdns</b> are mutually exclusive.</p>
<p><b>-e</b>, <b>--env</b></p>
<p>Pass environment variables from the target process to the new process being created. If this option is not provided, the environment variables will remain the same as in the current namespace.</p>
<p><b>-F</b>, <b>--no-fork</b></p>
<p>Do not fork before exec’ing the specified program. By default, when entering a PID namespace, <b>nsenter</b> calls <b>fork</b> before calling <b>exec</b> so that any children will also be in the newly entered PID namespace.</p>
<p><b>-Z</b>, <b>--follow-context</b></p>
<p>Set the SELinux security context used for executing a new process according to the already running process specified by <b>--target</b> PID. (The util-linux has to be compiled with SELinux support otherwise the option is unavailable.)</p>
<p><b>-c</b>, <b>--join-cgroup</b></p>
<p>Add the initiated process to the cgroup of the target process.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>NOTES</h2>
<p>The <b>--user-parent</b> option requires Linux 4.9 or higher, older kernels will raise inappropriate ioctl for device error.</p>
<p>Specifying namespaces by <i>nsid</i> requires Linux 6.19 or higher. If a namespace <i>file</i> name starts with a colon, prepend <b>./</b> for disambiguation.</p> <h2>AUTHORS</h2>
<p><i>Eric Biederman</i> &lt;biederm@xmission.com&gt;, <i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-unshare/">unshare</a></b>(1), <b><a href="/docs/linux/man/8-lsns/">lsns</a></b>(8), <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), <b><a href="/docs/linux/man/2-setns/">setns</a></b>(2), <b><a href="/docs/linux/man/7-namespaces/">namespaces</a></b>(7) <b><a href="/docs/linux/man/1-getino/">getino</a></b>(1)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>nsenter</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
