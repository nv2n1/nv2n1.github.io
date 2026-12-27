---
title: "lxc-unpriv-attach(1)"
name: "lxc-unpriv-attach"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxc-unpriv-attach/"
description: "lxc-attach – start a process inside a running container."
---

<p>lxc-attach – start a process inside a running container.</p> <h2>SYNOPSIS</h2>
<pre><code>lxc-attach
{-n, --name name} [-f, --rcfile config_file] [-a, --arch arch] [-e, --elevated-privileges privileges] [-s, --namespaces namespaces] [-R, --remount-sys-proc] [--keep-env] [--clear-env] [-v, --set-var variable] [--keep-var variable] [-u, --uid uid] [-g, --gid gid] [-- command]</code></pre><h2>DESCRIPTION</h2>
<p><b>lxc-attach</b> runs the specified <i>command</i> inside the container specified by <i>name</i>. The container has to be running already.</p>
<p>If no <i>command</i> is specified, the current default shell of the user running <b>lxc-attach</b> will be looked up inside the container and executed. This will fail if no such user exists inside the container or the container does not have a working nsswitch mechanism.</p>
<p>Previous versions of <b>lxc-attach</b> simply attached to the specified namespaces of a container and ran a shell or the specified command without first allocating a pseudo terminal. This made them vulnerable to input faking via a TIOCSTI <b>ioctl</b> call after switching between userspace execution contexts with different privilege levels. Newer versions of <b>lxc-attach</b> will try to allocate a pseudo terminal file descriptor pair on the host and attach any standard file descriptors which refer to a terminal to the container side of the pseudo terminal before executing a shell or command. Note, that if none of the standard file descriptors refer to a terminal <b>lxc-attach</b> will not try to allocate a pseudo terminal. Instead it will simply attach to the containers namespaces and run a shell or the specified command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f, --rcfile </b><i>config_file</i></dt> 
<dd>Specify the configuration file to configure the virtualization and isolation functionalities for the container. <p>This configuration file if present will be used even if there is already a configuration file present in the previously created container (via lxc-create).</p> </dd> 
<dt><b>-a, --arch </b><i>arch</i></dt> 
<dd>Specify the architecture which the kernel should appear to be running as to the command executed. This option will accept the same settings as the <b>lxc.arch</b> option in container configuration files, see <b></b><i><a href="/docs/linux/man/5-lxc-conf/">lxc.conf</a></i>(5). By default, the current architecture of the running container will be used.</dd> 
<dt><b>-e, --elevated-privileges </b><i>privileges</i><b> </b></dt> 
<dd>Do not drop privileges when running <i>command</i> inside the container. If this option is specified, the new process will <i>not</i> be added to the container's cgroup(s) and it will not drop its capabilities before executing. <p>You may specify privileges, in case you do not want to elevate all of them, as a pipe-separated list, e.g. <i>CGROUP|LSM</i>. Allowed values are <i>CGROUP</i>, <i>CAP</i> and <i>LSM</i> representing cgroup, capabilities and restriction privileges respectively. (The pipe symbol needs to be escaped, e.g. <i>CGROUP\|LSM</i> or quoted, e.g. <i>&quot;CGROUP|LSM&quot;</i>.)</p> <p><i>Warning:</i> This may leak privileges into the container if the command starts subprocesses that remain active after the main process that was attached is terminated. The (re-)starting of daemons inside the container is problematic, especially if the daemon starts a lot of subprocesses such as <b>cron</b> or <b>sshd</b>. <i>Use with great care.</i></p> </dd> 
<dt><b>-s, --namespaces </b><i>namespaces</i></dt> 
<dd>Specify the namespaces to attach to, as a pipe-separated list, e.g. <i>NETWORK|IPC</i>. Allowed values are <i>MOUNT</i>, <i>PID</i>, <i>UTSNAME</i>, <i>IPC</i>, <i>USER </i>and <i>NETWORK</i>. This allows one to change the context of the process to e.g. the network namespace of the container while retaining the other namespaces as those of the host. (The pipe symbol needs to be escaped, e.g. <i>MOUNT\|PID</i> or quoted, e.g. <i>&quot;MOUNT|PID&quot;</i>.) <p><i>Important:</i> This option implies <b>-e</b>.</p> </dd> 
<dt><b>-R, --remount-sys-proc</b></dt> 
<dd>When using <b>-s</b> and the mount namespace is not included, this flag will cause <b>lxc-attach</b> to remount <i>/proc</i> and <i>/sys</i> to reflect the current other namespace contexts. <p>Please see the <i>Notes</i> section for more details.</p> <p>This option will be ignored if one tries to attach to the mount namespace anyway.</p> </dd> 
<dt><b>--keep-env</b></dt> 
<dd>Keep the current environment for attached programs. This is the current default behaviour (as of version 0.9), but is is likely to change in the future, since this may leak undesirable information into the container. If you rely on the environment being available for the attached program, please use this option to be future-proof. In addition to current environment variables, container=lxc will be set.</dd> 
<dt><b>--clear-env</b></dt> 
<dd>Clear the environment before attaching, so no undesired environment variables leak into the container. The variable container=lxc will be the only environment with which the attached program starts.</dd> 
<dt><b>-v, --set-var </b><i>variable</i></dt> 
<dd>Set an additional environment variable that is seen by the attached program in the container. It is specified in the form of &quot;VAR=VALUE&quot;, and can be specified multiple times.</dd> 
<dt><b>--keep-var </b><i>variable</i></dt> 
<dd>Keep a specified environment variable. It can only be specified in conjunction with <i>--clear-env</i>, and can be specified multiple times.</dd> 
<dt><b>-u, --uid </b><i>uid</i></dt> 
<dd>Executes the <i>command</i> with user ID (use numerical value) <i>uid</i> inside the container.</dd> 
<dt><b>--g, --gid </b><i>gid</i></dt> 
<dd>Executes the <i>command</i> with group ID (use numerical value) <i>gid</i> inside the container.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<p>These options are common to most of lxc commands.</p>
<dl> 
<dt><b>-?, -h, --help</b></dt> 
<dd>Print a longer usage message than normal.</dd> 
<dt><b>--usage</b></dt> 
<dd>Give the usage message</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>mute on</dd> 
<dt><b>-P, --lxcpath=</b><i>PATH</i></dt> 
<dd>Use an alternate container path. The default is /var/lib/lxc.</dd> 
<dt><b>-o, --logfile=</b><i>FILE</i></dt> 
<dd>Output to an alternate log <i>FILE</i>. The default is no log.</dd> 
<dt><b>-l, --logpriority=</b><i>LEVEL</i></dt> 
<dd>Set log priority to <i>LEVEL</i>. The default log priority is ERROR. Possible values are : FATAL, ALERT, CRIT, WARN, ERROR, NOTICE, INFO, DEBUG, TRACE. <p>Note that this option is setting the priority of the events log in the alternate log file. It do not have effect on the ERROR events log on stderr.</p> </dd> 
<dt><b>-n, --name=</b><i>NAME</i></dt> 
<dd>Use container identifier <i>NAME</i>. The container identifier format is an alphanumeric string.</dd> 
<dt><b>--rcfile=</b><i>FILE</i></dt> 
<dd>Specify the configuration file to configure the virtualization and isolation functionalities for the container. <p>This configuration file if present will be used even if there is already a configuration file present in the previously created container (via lxc-create).</p> </dd> 
<dt><b>--version</b></dt> 
<dd>Show the version number.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To spawn a new shell running inside an existing container, use</p>

<pre>          lxc-attach -n container
        </pre>
<p>To restart the cron service of a running Debian container, use</p>

<pre>          lxc-attach -n container -- /etc/init.d/cron restart
        </pre>
<p>To deactivate the network link eth1 of a running container that does not have the NET_ADMIN capability, use either the <b>-e</b> option to use increased capabilities, assuming the <b>ip</b> tool is installed:</p>

<pre>          lxc-attach -n container -e -- /sbin/ip link delete eth1
        </pre>
<p>Or, alternatively, use the <b>-s</b> to use the tools installed on the host outside the container:</p>

<pre>          lxc-attach -n container -s NETWORK -- /sbin/ip link delete eth1
        </pre> <h2>COMPATIBILITY</h2>
<p>Attaching completely (including the pid and mount namespaces) to a container requires a kernel of version 3.8 or higher, or a patched kernel, please see the lxc website for details. <b>lxc-attach</b> will fail in that case if used with an unpatched kernel of version 3.7 and prior.</p>
<p>Nevertheless, it will succeed on an unpatched kernel of version 3.0 or higher if the <b>-s</b> option is used to restrict the namespaces that the process is to be attached to to one or more of <i>NETWORK</i>, <i>IPC</i> and <i>UTSNAME</i>.</p>
<p>Attaching to user namespaces is supported by kernel 3.8 or higher with enabling user namespace.</p> <h2>NOTES</h2>
<p>The Linux <i>/proc</i> and <i>/sys</i> filesystems contain information about some quantities that are affected by namespaces, such as the directories named after process ids in <i>/proc</i> or the network interface information in <i>/sys/class/net</i>. The namespace of the process mounting the pseudo-filesystems determines what information is shown, <i>not</i> the namespace of the process accessing <i>/proc</i> or <i>/sys</i>.</p>
<p>If one uses the <b>-s</b> option to only attach to the pid namespace of a container, but not its mount namespace (which will contain the <i>/proc</i> of the container and not the host), the contents of <b>/proc</b> will reflect that of the host and not the container. Analogously, the same issue occurs when reading the contents of <i>/sys/class/net</i> and attaching to just the network namespace.</p>
<p>To work around this problem, the <b>-R</b> flag provides the option to remount <i>/proc</i> and <i>/sys</i> in order for them to reflect the network/pid namespace context of the attached process. In order not to interfere with the host's actual filesystem, the mount namespace will be unshared (like <b>lxc-unshare</b> does) before this is done, essentially giving the process a new mount namespace, which is identical to the hosts's mount namespace except for the <i>/proc</i> and <i>/sys</i> filesystems.</p>
<p>Previous versions of <b>lxc-attach</b> suffered a bug whereby a user could attach to a containers namespace without being placed in a writeable cgroup for some critical subsystems. Newer versions of <b>lxc-attach</b> will check whether a user is in a writeable cgroup for those critical subsystems. <b>lxc-attach</b> might thus fail unexpectedly for some users (E.g. on systems where an unprivileged user is not placed in a writeable cgroup in critical subsystems on login.). However, this behavior is correct and more secure.</p> <h2>SECURITY</h2>
<p>The <b>-e</b> and <b>-s</b> options should be used with care, as it may break the isolation of the containers if used improperly.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-lxc/">lxc</a></b>(7), <b><a href="/docs/linux/man/1-lxc-create/">lxc-create</a></b>(1), <b>lxc-copy</b>(1), <b><a href="/docs/linux/man/1-lxc-destroy/">lxc-destroy</a></b>(1), <b><a href="/docs/linux/man/1-lxc-start/">lxc-start</a></b>(1), <b><a href="/docs/linux/man/1-lxc-stop/">lxc-stop</a></b>(1), <b><a href="/docs/linux/man/1-lxc-execute/">lxc-execute</a></b>(1), <b><a href="/docs/linux/man/1-lxc-console/">lxc-console</a></b>(1), <b><a href="/docs/linux/man/1-lxc-monitor/">lxc-monitor</a></b>(1), <b><a href="/docs/linux/man/1-lxc-wait/">lxc-wait</a></b>(1), <b><a href="/docs/linux/man/1-lxc-cgroup/">lxc-cgroup</a></b>(1), <b><a href="/docs/linux/man/1-lxc-ls/">lxc-ls</a></b>(1), <b><a href="/docs/linux/man/1-lxc-info/">lxc-info</a></b>(1), <b><a href="/docs/linux/man/1-lxc-freeze/">lxc-freeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-unfreeze/">lxc-unfreeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-attach/">lxc-attach</a></b>(1), <b><a href="/docs/linux/man/5-lxc-conf/">lxc.conf</a></b>(5)</p>
