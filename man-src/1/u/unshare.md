---

title: "unshare(1)"
name: "unshare"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unshare/"
description: "unshare – run program in new namespaces"
---

<p>unshare – run program in new namespaces</p> <h2>SYNOPSIS</h2>
<pre><code>unshare [options] [program [arguments]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>unshare</b> command creates new namespaces (as specified by the command-line options described below) and then executes the specified <i>program</i>. If <i>program</i> is not given, then &quot;${SHELL}&quot; is run (default: <i>/bin/sh</i>).</p>
<p>By default, a new namespace persists only as long as it has member processes. A new namespace can be made persistent even when it has no member processes by bind mounting /proc/<i>pid</i>/ns/<i>type</i> files to a filesystem path. A namespace that has been made persistent in this way can subsequently be entered with <b><a href="/docs/linux/man/1-nsenter/">nsenter</a></b>(1) even after the <i>program</i> terminates (except PID namespaces where a permanently running init process is required). Once a persistent namespace is no longer needed, it can be unpersisted by using <b><a href="/docs/linux/man/8-umount/">umount</a></b>(8) to remove the bind mount. See the <b>EXAMPLES</b> section for more details.</p>
<p><b>unshare</b> since util-linux version 2.36 uses <i>/proc/[pid]/ns/pid_for_children</i> and <i>/proc/[pid]/ns/time_for_children</i> files for persistent PID and TIME namespaces. This change requires Linux kernel 4.17 or newer.</p>
<p>The following types of namespaces can be created with <b>unshare</b>:</p>
<p><b>mount namespace</b></p>
<p>Mounting and unmounting filesystems will not affect the rest of the system, except for filesystems which are explicitly marked as shared (with <b>mount --make-shared</b>; see <i>/proc/self/mountinfo</i> or <b>findmnt -o+PROPAGATION</b> for the <b>shared</b> flags). For further details, see <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7).</p><p><b>unshare</b> since util-linux version 2.27 automatically sets propagation to <b>private</b> in a new mount namespace to make sure that the new namespace is really unshared. It’s possible to disable this feature with option <b>--propagation unchanged</b>. Note that <b>private</b> is the kernel default.</p> <p><b>UTS namespace</b></p>
<p>Setting hostname or domainname will not affect the rest of the system. For further details, see <b><a href="/docs/linux/man/7-uts_namespaces/">uts_namespaces</a></b>(7).</p>
<p><b>IPC namespace</b></p>
<p>The process will have an independent namespace for POSIX message queues as well as System V message queues, semaphore sets and shared memory segments. For further details, see <b><a href="/docs/linux/man/7-ipc_namespaces/">ipc_namespaces</a></b>(7).</p>
<p><b>network namespace</b></p>
<p>The process will have independent IPv4 and IPv6 stacks, IP routing tables, firewall rules, the <i>/proc/net</i> and <i>/sys/class/net</i> directory trees, sockets, etc. For further details, see <b><a href="/docs/linux/man/7-network_namespaces/">network_namespaces</a></b>(7).</p>
<p><b>PID namespace</b></p>
<p>Children will have a distinct set of PID-to-process mappings from their parent. For further details, see <b><a href="/docs/linux/man/7-pid_namespaces/">pid_namespaces</a></b>(7).</p>
<p><b>cgroup namespace</b></p>
<p>The process will have a virtualized view of <i>/proc/self/cgroup</i>, and new cgroup mounts will be rooted at the namespace cgroup root. For further details, see <b><a href="/docs/linux/man/7-cgroup_namespaces/">cgroup_namespaces</a></b>(7).</p>
<p><b>user namespace</b></p>
<p>The process will have a distinct set of UIDs, GIDs and capabilities. For further details, see <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7).</p>
<p><b>time namespace</b></p>
<p>The process can have a distinct view of <b>CLOCK_MONOTONIC</b> and/or <b>CLOCK_BOOTTIME</b> which can be changed using <i>/proc/self/timens_offsets</i>. For further details, see <b><a href="/docs/linux/man/7-time_namespaces/">time_namespaces</a></b>(7).</p> <h2>OPTIONS</h2>
<p><b>-i</b>, <b>--ipc</b>[<b>=</b><i>file</i>]</p>
<p>Create a new IPC namespace. If <i>file</i> is specified, then the namespace is made persistent by creating a bind mount at <i>file</i>.</p>
<p><b>-m</b>, <b>--mount</b>[<b>=</b><i>file</i>]</p>
<p>Create a new mount namespace. If <i>file</i> is specified, then the namespace is made persistent by creating a bind mount at <i>file</i>. Note that <i>file</i> must be located on a mount whose propagation type is not <b>shared</b> (or an error results). Use the command <b>findmnt -o+PROPAGATION</b> when not sure about the current setting. See also the examples below.</p>
<p><b>-n</b>, <b>--net</b>[<b>=</b><i>file</i>]</p>
<p>Create a new network namespace. If <i>file</i> is specified, then the namespace is made persistent by creating a bind mount at <i>file</i>.</p>
<p><b>-p</b>, <b>--pid</b>[<b>=</b><i>file</i>]</p>
<p>Create a new PID namespace. If <i>file</i> is specified, then the namespace is made persistent by creating a bind mount at <i>file</i>. (Creation of a persistent PID namespace will fail if the <b>--fork</b> option is not also specified.)</p><p>See also the <b>--fork</b> and <b>--mount-proc</b> options.</p> <p><b>-u</b>, <b>--uts</b>[<b>=</b><i>file</i>]</p>
<p>Create a new UTS namespace. If <i>file</i> is specified, then the namespace is made persistent by creating a bind mount at <i>file</i>.</p>
<p><b>-U</b>, <b>--user</b>[<b>=</b><i>file</i>]</p>
<p>Create a new user namespace. If <i>file</i> is specified, then the namespace is made persistent by creating a bind mount at <i>file</i>.</p>
<p><b>-C</b>, <b>--cgroup</b>[<b>=</b><i>file</i>]</p>
<p>Create a new cgroup namespace. If <i>file</i> is specified, then the namespace is made persistent by creating a bind mount at <i>file</i>.</p>
<p><b>-T</b>, <b>--time</b>[<b>=</b><i>file</i>]</p>
<p>Create a new time namespace. If <i>file</i> is specified, then the namespace is made persistent by creating a bind mount at <i>file</i>. The <b>--monotonic</b> and <b>--boottime</b> options can be used to specify the corresponding offset in the time namespace.</p>
<p><b>-f</b>, <b>--fork</b></p>
<p>Fork the specified <i>program</i> as a child process of <b>unshare</b> rather than running it directly. This is useful when creating a new PID namespace. Note that when <b>unshare</b> is waiting for the child process, then it ignores <b>SIGINT</b> and <b>SIGTERM</b> and does not forward any signals to the child. It is necessary to send signals to the child process.</p>
<p><b>--forward-signals</b></p>
<p>Forward <b>SIGTERM</b> and <b>SIGINT</b> signals received by the parent <b>unshare</b> process to the child process. When this option is not specified, <b>unshare</b> ignores these signals while waiting for the child process to exit (the default behavior since util-linux 2.36). This allows the parent to remain alive while the child process handles the signals.</p><p>This option is useful when the parent <b>unshare</b> process will receive <b>SIGTERM</b> or <b>SIGINT</b> signals (for example, during system reboot or from a process manager), and you want the child process to be notified of graceful shutdown requests so it can perform cleanup operations. If your child process has signal handlers (such as shell trap handlers), enabling this option allows them to execute.</p>
<p>This option implies <b>--fork</b>.</p> <p><b>--keep-caps</b></p>
<p>When the <b>--user</b> option is given, ensure that capabilities granted in the user namespace are preserved in the child process.</p>
<p><b>--kill-child</b>[<b>=</b><i>signame</i>]</p>
<p>When <b>unshare</b> terminates, have <i>signame</i> be sent to the forked child process. Combined with <b>--pid</b> this allows for an easy and reliable killing of the entire process tree below <b>unshare</b>. If not given, <i>signame</i> defaults to <b>SIGKILL</b>. This option implies <b>--fork</b>.</p>
<p><b>--mount-proc</b>[<b>=</b><i>mountpoint</i>]</p>
<p>Just before running the program, mount the proc filesystem at <i>mountpoint</i> (default is <i>/proc</i>). This is useful when creating a new PID namespace. It also implies creating a new mount namespace since the <i>/proc</i> mount would otherwise mess up existing programs on the system. The new proc filesystem is explicitly mounted as private (with <b>MS_PRIVATE</b>|<b>MS_REC</b>).</p>
<p><b>--mount-binfmt</b>[<b>=</b><i>mountpoint</i>]</p>
<p>Just before running the program, mount the binfmt_misc filesystem at <i>mountpoint</i> (default is <i>/proc/sys/fs/binfmt_misc</i>). It also implies creating a new mount namespace since the binfmt_misc mount would otherwise mess up existing programs on the system. The new binfmt_misc filesystem is explicitly mounted as private (with <b>MS_PRIVATE</b>|<b>MS_REC</b>).</p>
<p><b>--map-user</b> <i>uid</i>|<i>name</i></p>
<p>Run the program only after the current effective user ID has been mapped to <i>uid</i>. If this option is specified multiple times, the last occurrence takes precedence. This option implies <b>--user</b>.</p>
<p><b>--map-users</b> <i>inneruid</i><b>:</b><i>outeruid</i><b>:</b><i>count</i>|<b>auto</b>|<b>subids</b>|<b>all</b></p>
<p>Run the program only after the block of user IDs of size <i>count</i> beginning at <i>outeruid</i> has been mapped to the block of user IDs beginning at <i>inneruid</i>. This mapping is created with <b><a href="/docs/linux/man/1-newuidmap/">newuidmap</a></b>(1) if <b>unshare</b> was run unprivileged. If the range of user IDs overlaps with the mapping specified by <b>--map-user</b>, then a &quot;hole&quot; will be removed from the mapping. This may result in the highest user ID of the mapping not being mapped. Use <b>--map-users</b> multiple times to map more than one block of user IDs. The special value <b>auto</b> will map the first block of user IDs owned by the effective user from <i>/etc/subuid</i> to a block starting at user ID 0. The special value <b>subids</b> will identity map the same block. The special value <b>all</b> will create a pass-through map for every user ID available in the parent namespace. This option implies <b>--user</b>.</p><p>Before util-linux version 2.39, this option expected a comma-separated argument of the form <i>outeruid</i><b>,</b><i>inneruid</i><b>,</b><i>count</i> but that format is now deprecated for consistency with the ordering used in <i>/proc/[pid]/uid_map</i> and the <i>X-mount.idmap</i> mount option.</p> <p><b>--map-group</b> <i>gid</i>|<i>name</i></p>
<p>Run the program only after the current effective group ID has been mapped to <i>gid</i>. If this option is specified multiple times, the last occurrence takes precedence. This option implies <b>--setgroups=deny</b> and <b>--user</b>.</p>
<p><b>--map-groups</b> <i>innergid</i><b>:</b><i>outergid</i><b>:</b><i>count</i>|<b>auto</b>|<b>subids</b>|<b>all</b></p>
<p>Run the program only after the block of group IDs of size <i>count</i> beginning at <i>outergid</i> has been mapped to the block of group IDs beginning at <i>innergid</i>. This mapping is created with <b><a href="/docs/linux/man/1-newgidmap/">newgidmap</a></b>(1) if <b>unshare</b> was run unprivileged. If the range of group IDs overlaps with the mapping specified by <b>--map-group</b>, then a &quot;hole&quot; will be removed from the mapping. This may result in the highest group ID of the mapping not being mapped. Use <b>--map-groups</b> multiple times to map more than one block of group IDs. The special value <b>auto</b> will map the first block of user IDs owned by the effective user from <i>/etc/subgid</i> to a block starting at group ID 0. The special value <b>subids</b> will identity map the same block. The special value <b>all</b> will create a pass-through map for every group ID available in the parent namespace. This option implies <b>--user</b>.</p><p>Before util-linux version 2.39, this option expected a comma-separated argument of the form <i>outergid</i><b>,</b><i>innergid</i><b>,</b><i>count</i> but that format is now deprecated for consistency with the ordering used in <i>/proc/[pid]/gid_map</i> and the <i>X-mount.idmap</i> mount option.</p> <p><b>--map-auto</b></p>
<p>Map the first block of user IDs owned by the effective user from <i>/etc/subuid</i> to a block starting at user ID 0. In the same manner, also map the first block of group IDs owned by the effective group from <i>/etc/subgid</i> to a block starting at group ID 0. This option is intended to handle the common case where the first block of subordinate user and group IDs can map the whole user and group ID space. This option is equivalent to specifying <b>--map-users=auto</b> and <b>--map-groups=auto</b>.</p>
<p><b>--map-subids</b></p>
<p>Identity map the first block of user IDs owned by the effective user from <i>/etc/subuid</i>. In the same manner, also identity map the first block of group IDs owned by the effective group from <i>/etc/subgid</i>. This option is equivalent to specifying <b>--map-users=subids</b> and <b>--map-groups=subids</b>.</p>
<p><b>-r</b>, <b>--map-root-user</b></p>
<p>Run the program only after the current effective user and group IDs have been mapped to the superuser UID and GID in the newly created user namespace. This makes it possible to conveniently gain capabilities needed to manage various aspects of the newly created namespaces (such as configuring interfaces in the network namespace or mounting filesystems in the mount namespace) even when run unprivileged. As a mere convenience feature, it does not support more sophisticated use cases, such as mapping multiple ranges of UIDs and GIDs. This option implies <b>--setgroups=deny</b> and <b>--user</b>. This option is equivalent to <b>--map-user=0 --map-group=0</b>.</p>
<p><b>-c</b>, <b>--map-current-user</b></p>
<p>Run the program only after the current effective user and group IDs have been mapped to the same UID and GID in the newly created user namespace. This option implies <b>--setgroups=deny</b> and <b>--user</b>. This option is equivalent to <b>--map-user=$(id -ru) --map-group=$(id -rg)</b>.</p>
<p><b>--owner</b> <i>uid</i><b>:</b><i>gid</i></p>
<p>Set the owner user and group when creating a user namespace. These determine which user in the parent namespace has CAP_SYS_ADMIN in the new child namespace and can <b><a href="/docs/linux/man/2-setns/">setns</a></b>(2) into it. This option allows a privileged user to create a namespace on behalf of an unprivileged one, using its privileges to map ids and/or bind mount the namespace into the filesystem. It implies <b>--user</b>.</p>
<p><b>--propagation</b> <b>private</b>|<b>shared</b>|<b>slave</b>|<b>unchanged</b></p>
<p>Recursively set the mount propagation flag in the new mount namespace. The default is to set the propagation to <i>private</i>. It is possible to disable this feature with the argument <b>unchanged</b>. The option is silently ignored when the mount namespace (<b>--mount</b>) is not requested.</p>
<p><b>--setgroups</b> <b>allow</b>|<b>deny</b></p>
<p>Allow or deny the <b><a href="/docs/linux/man/2-setgroups/">setgroups</a></b>(2) system call in a user namespace.</p><p>To be able to call <b><a href="/docs/linux/man/2-setgroups/">setgroups</a></b>(2), the calling process must at least have <b>CAP_SETGID</b>. But since Linux 3.19 a further restriction applies: the kernel gives permission to call <b><a href="/docs/linux/man/2-setgroups/">setgroups</a></b>(2) only after the GID map (<b>/proc/</b><i>pid</i>*/gid_map*) has been set. The GID map is writable by root when <b><a href="/docs/linux/man/2-setgroups/">setgroups</a></b>(2) is enabled (i.e., <b>allow</b>, the default), and the GID map becomes writable by unprivileged processes when <b><a href="/docs/linux/man/2-setgroups/">setgroups</a></b>(2) is permanently disabled (with <b>deny</b>).</p> <p><b>-R</b>, <b>--root</b> <i>dir</i></p>
<p>run the command with root directory set to <i>dir</i>.</p>
<p><b>-w</b>, <b>--wd</b> <i>dir</i></p>
<p>change working directory to <i>dir</i>.</p>
<p><b>-S</b>, <b>--setuid</b> <i>uid</i></p>
<p>Set the user ID which will be used in the entered namespace.</p>
<p><b>-G</b>, <b>--setgid</b> <i>gid</i></p>
<p>Set the group ID which will be used in the entered namespace and drop supplementary groups.</p>
<p><b>-l</b>, <b>--load-interp</b> <i>string</i></p>
<p>Load binfmt_misc definition in the namespace (implies <b>--mount-binfmt</b>). The <i>string</i> argument is :name:type:offset:magic:mask:interpreter:flags. For more details about new binary type registration see <i></i> &lt;https://www.kernel.org/doc/Documentation/admin-guide/binfmt-misc.rst&gt;. To manage the F flag in flags with <b>--root</b> parameter, binfmt_misc is mounted twice, once before the chroot to load the interpreter from the caller filesystem and once after to make it available from the chroot userspace.</p>
<p><b>--monotonic</b> <i>offset</i></p>
<p>Set the offset of <b>CLOCK_MONOTONIC</b> which will be used in the entered time namespace. This option requires unsharing a time namespace with <b>--time</b>.</p>
<p><b>--boottime</b> <i>offset</i></p>
<p>Set the offset of <b>CLOCK_BOOTTIME</b> which will be used in the entered time namespace. This option requires unsharing a time namespace with <b>--time</b>.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>NOTES</h2>
<p>The proc and sysfs filesystems mounting as root in a user namespace have to be restricted so that a less privileged user cannot get more access to sensitive files that a more privileged user made unavailable. In short the rule for proc and sysfs is as close to a bind mount as possible.</p> <h2>EXAMPLES</h2>
<p>The following command creates a PID namespace, using <b>--fork</b> to ensure that the executed command is performed in a child process that (being the first process in the namespace) has PID 1. The <b>--mount-proc</b> option ensures that a new mount namespace is also simultaneously created and that a new <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5) filesystem is mounted that contains information corresponding to the new PID namespace. When the <b><a href="/docs/linux/man/1-readlink/">readlink</a></b>(1) command terminates, the new namespaces are automatically torn down.</p>
 <pre># unshare --fork --pid --mount-proc readlink /proc/self
1</pre> <p>As an unprivileged user, create a new user namespace where the user’s credentials are mapped to the root IDs inside the namespace:</p>
 <pre>$ id -u; id -g
1000
1000
$ unshare --user --map-root-user \
        sh -c 'whoami; cat /proc/self/uid_map /proc/self/gid_map'
root
         0       1000          1
         0       1000          1</pre> <p>As an unprivileged user, create a user namespace where the first 65536 IDs are all mapped, and the user’s credentials are mapped to the root IDs inside the namespace. The map is determined by the subordinate IDs assigned in <b><a href="/docs/linux/man/5-subuid/">subuid</a></b>(5) and <b><a href="/docs/linux/man/5-subgid/">subgid</a></b>(5). Demonstrate this mapping by creating a file with user ID 1 and group ID 1. For brevity, only the user ID mappings are shown:</p>
 <pre>$ id -u
1000
$ cat /etc/subuid
1000:100000:65536
$ unshare --user --map-auto --map-root-user
# id -u
0
# cat /proc/self/uid_map
         0       1000          1
         1     100000      65535
# touch file; chown 1:1 file
# ls -ln --time-style=+ file
-rw-r--r-- 1 1 1 0  file
# exit
$ ls -ln --time-style=+ file
-rw-r--r-- 1 100000 100000 0  file</pre> <p>The first of the following commands creates a new persistent UTS namespace and modifies the hostname as seen in that namespace. The namespace is then entered with <b><a href="/docs/linux/man/1-nsenter/">nsenter</a></b>(1) in order to display the modified hostname; this step demonstrates that the UTS namespace continues to exist even though the namespace had no member processes after the <b>unshare</b> command terminated. The namespace is then destroyed by removing the bind mount.</p>
 <pre># touch /root/uts-ns
# unshare --uts=/root/uts-ns hostname FOO
# nsenter --uts=/root/uts-ns hostname
FOO
# umount /root/uts-ns</pre> <p>The following commands establish a persistent mount namespace referenced by the bind mount <i>/root/namespaces/mnt</i>. In order to ensure that the creation of that bind mount succeeds, the parent directory (<i>/root/namespaces</i>) is made a bind mount whose propagation type is not <b>shared</b>.</p>
 <pre># mount --bind /root/namespaces /root/namespaces
# mount --make-private /root/namespaces
# touch /root/namespaces/mnt
# unshare --mount=/root/namespaces/mnt</pre> <p>The following commands demonstrate the use of the <b>--kill-child</b> option when creating a PID namespace, in order to ensure that when <b>unshare</b> is killed, all of the processes within the PID namespace are killed.</p>
 <pre># set +m                # Don't print job status messages
# unshare --pid --fork --mount-proc --kill-child -- \
       bash --norc -c '(sleep 555 &amp;) &amp;&amp; (ps a &amp;) &amp;&amp; sleep 999' &amp;
[1] 53456
#     PID TTY      STAT   TIME COMMAND
      1 pts/3    S+     0:00 sleep 999
      3 pts/3    S+     0:00 sleep 555
      5 pts/3    R+     0:00 ps a
# ps h -o 'comm' $!     # Show that background job is unshare(1)
unshare
# kill $!               # Kill unshare(1)
# pidof sleep</pre> <p>The <b><a href="/docs/linux/man/1-pidof/">pidof</a></b>(1) command prints no output, because the <b>sleep</b> processes have been killed. More precisely, when the <b>sleep</b> process that has PID 1 in the namespace (i.e., the namespace’s init process) was killed, this caused all other processes in the namespace to be killed. By contrast, a similar series of commands where the <b>--kill-child</b> option is not used shows that when <b>unshare</b> terminates, the processes in the PID namespace are not killed:</p>
 <pre># unshare --pid --fork --mount-proc -- \
       bash --norc -c '(sleep 555 &amp;) &amp;&amp; (ps a &amp;) &amp;&amp; sleep 999' &amp;
[1] 53479
#     PID TTY      STAT   TIME COMMAND
      1 pts/3    S+     0:00 sleep 999
      3 pts/3    S+     0:00 sleep 555
      5 pts/3    R+     0:00 ps a
# kill $!
# pidof sleep
53482 53480</pre> <p>The following example demonstrates the creation of a time namespace where the boottime clock is set to a point several years in the past:</p>
 <pre># uptime -p             # Show uptime in initial time namespace
up 21 hours, 30 minutes
# unshare --time --fork --boottime 300000000 uptime -p
up 9 years, 28 weeks, 1 day, 2 hours, 50 minutes</pre> <p>The following example executes a chroot into the directory <i>/chroot/powerpc/jessie</i> and installs the interpreter <i>/bin/qemu-ppc-static</i> to execute the powerpc binaries.</p>
 <pre>$  unshare --map-root-user --fork --pid --load-interp=&quot;:qemu-ppc:M::\\x7fELF\x01\\x02\\x01\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x02\\x00\\x14:\\xff\\xff\\xff\\xff\\xff\\xff\\xff\\x00\\xff\\xff\\xff\\xff\\xff\\xff\\xff\\xff\\xff\\xfe\\xff\\xff:/bin/qemu-ppc-static:OCF&quot; --root=/chroot/powerpc/jessie /bin/bash -l</pre> <p>The load-interp parameter can be read as following</p> <p>qemu-ppc</p>
<p>is the name of the new file created below /proc/sys/fs/binfmt_misc to register the interpreter</p>
<p>M</p>
<p>defines the interpreter for a given type of magic number</p>
<p>\\x7fELF\x01\\x02\\x01\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x02\\x00\\x1</p>
<p>is the magic number to recognize the file to interpret (in this case, the ELF header for PPC32)</p>
<p>\\xff\\xff\\xff\\xff\\xff\\xff\\xff\\x00\\xff\\xff\\xff\\xff\\xff\\xff\\xff\\xff\\xff\\xfe\\xff\\xff</p>
<p>the mask to apply to the magic number</p>
<p>/bin/qemu-ppc-static</p>
<p>the interpreter to use with the file</p>
<p>OCF</p>
<p>the file is open by the kernel with credential and security tokens of the file itself and loaded as soon as we register it.</p> <h2>AUTHORS</h2>
<p><i>Mikhail Gusarov</i> &lt;dottedmag@dottedmag.net&gt;, <i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-newuidmap/">newuidmap</a></b>(1), <b><a href="/docs/linux/man/1-newgidmap/">newgidmap</a></b>(1), <b><a href="/docs/linux/man/1-nsenter/">nsenter</a></b>(1), <b><a href="/docs/linux/man/8-lsns/">lsns</a></b>(8), <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), <b><a href="/docs/linux/man/2-unshare/">unshare</a></b>(2), <b><a href="/docs/linux/man/7-namespaces/">namespaces</a></b>(7), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>unshare</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
