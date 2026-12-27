---
title: "lxc-unpriv-start(1)"
name: "lxc-unpriv-start"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxc-unpriv-start/"
description: "lxc-start – run an application inside a container."
---

<p>lxc-start – run an application inside a container.</p> <h2>SYNOPSIS</h2>
<pre><code>lxc-start
{-n name} [-f config_file] [-c console_device] [-L console_logfile] [-d] [-F] [-p pid_file] [-s KEY=VAL] [-C] [--share-[net|ipc|uts] name|pid] [command]</code></pre><h2>DESCRIPTION</h2>
<p><b>lxc-start</b> runs the specified <i>command</i> inside the container specified by <i>name</i>.</p>
<p>It will setup the container according to the configuration previously defined with the lxc-create command or with the configuration file parameter. If no configuration is defined, the default isolation is used.</p>
<p>If no command is specified, <b>lxc-start</b> will use the command defined in lxc.init.cmd or if not set, the default <b>&quot;/sbin/init&quot;</b> command to run a system container.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d, --daemon</b></dt> 
<dd>Run the container as a daemon. As the container has no more tty, if an error occurs nothing will be displayed, the log file can be used to check the error. (This is the default mode)</dd> 
<dt><b>-F, --foreground</b></dt> 
<dd>Run the container in the foreground. In this mode, the container console will be attached to the current tty and signals will be routed directly to the container.</dd> 
<dt><b>-p, --pidfile </b><i>pid_file</i></dt> 
<dd>Create a file with the process id.</dd> 
<dt><b>-f, --rcfile </b><i>config_file</i></dt> 
<dd>Specify the configuration file to configure the virtualization and isolation functionalities for the container. <p>This configuration file if present will be used even if there is already a configuration file present in the previously created container (via lxc-create).</p> </dd> 
<dt><b>-c, --console </b><i>console_device</i></dt> 
<dd>Specify a device to use for the container's console, for example /dev/tty8. If this option is not specified the current terminal will be used unless <b>-d</b> is specified.</dd> 
<dt><b>-L, --console-log </b><i>console_logfile</i></dt> 
<dd>Specify a file to log the container's console output to.</dd> 
<dt><b>-s, --define </b><i>KEY=VAL</i></dt> 
<dd>Assign value <i>VAL</i> to configuration variable <i>KEY</i>. This overrides any assignment done in <i>config_file</i>.</dd> 
<dt><b>-C, --close-all-fds</b></dt> 
<dd>If any file descriptors are inherited, close them. If this option is not specified, then <b>lxc-start</b> will exit with failure instead. Note: <i>--daemon</i> implies <i>--close-all-fds</i>.</dd> 
<dt><b>--share-net </b><i>name|pid</i></dt> 
<dd>Inherit a network namespace from a <i>name</i> container or a <i>pid</i>. The network namespace will continue to be managed by the original owner. The network configuration of the starting container is ignored and the up/down scripts won't be executed.</dd> 
<dt><b>--share-ipc </b><i>name|pid</i></dt> 
<dd>Inherit an IPC namespace from a <i>name</i> container or a <i>pid</i>.</dd> 
<dt><b>--share-uts </b><i>name|pid</i></dt> 
<dd>Inherit a UTS namespace from a <i>name</i> container or a <i>pid</i>. The starting LXC will not set the hostname, but the container OS may do it anyway.</dd>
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
</dl> <h2>DIAGNOSTIC</h2>
<dl> 
<dt>The container is busy</dt> 
<dd>The specified container is already running an application. You should stop it before reuse this container or create a new one.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-lxc/">lxc</a></b>(7), <b><a href="/docs/linux/man/1-lxc-create/">lxc-create</a></b>(1), <b>lxc-copy</b>(1), <b><a href="/docs/linux/man/1-lxc-destroy/">lxc-destroy</a></b>(1), <b><a href="/docs/linux/man/1-lxc-start/">lxc-start</a></b>(1), <b><a href="/docs/linux/man/1-lxc-stop/">lxc-stop</a></b>(1), <b><a href="/docs/linux/man/1-lxc-execute/">lxc-execute</a></b>(1), <b><a href="/docs/linux/man/1-lxc-console/">lxc-console</a></b>(1), <b><a href="/docs/linux/man/1-lxc-monitor/">lxc-monitor</a></b>(1), <b><a href="/docs/linux/man/1-lxc-wait/">lxc-wait</a></b>(1), <b><a href="/docs/linux/man/1-lxc-cgroup/">lxc-cgroup</a></b>(1), <b><a href="/docs/linux/man/1-lxc-ls/">lxc-ls</a></b>(1), <b><a href="/docs/linux/man/1-lxc-info/">lxc-info</a></b>(1), <b><a href="/docs/linux/man/1-lxc-freeze/">lxc-freeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-unfreeze/">lxc-unfreeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-attach/">lxc-attach</a></b>(1), <b><a href="/docs/linux/man/5-lxc-conf/">lxc.conf</a></b>(5)</p>
