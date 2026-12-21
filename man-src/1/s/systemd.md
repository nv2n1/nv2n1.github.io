---

title: "systemd(1)"
name: "systemd"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd/"
description: "systemd, init – systemd system and service manager"
---

<p>systemd, init – systemd system and service manager</p> <h2>SYNOPSIS</h2>
<p>/usr/lib/systemd/systemd [OPTIONS...]</p><p>init [OPTIONS...]</p><h2>DESCRIPTION</h2>
<p>systemd is a system and service manager for Linux operating systems. When run as first process on boot (as PID 1), it acts as init system that brings up and maintains userspace services. Separate instances are started for logged-in users to start their services.</p>
<p><b>systemd</b> is usually not invoked directly by the user, but is installed as the /sbin/init symlink and started during early boot. The user manager instances are started automatically through the <b>user@.service</b>(5) service.</p>
<p>When run as a system instance, systemd interprets the configuration file system.conf and the files in system.conf.d directories; when run as a user instance, systemd interprets the configuration file user.conf and the files in user.conf.d directories. See <b>systemd-system.conf</b>(5) for more information.</p>
<p><b>systemd</b> contains native implementations of various tasks that need to be executed as part of the boot process. For example, it sets the hostname or configures the loopback network device. It also sets up and mounts various API file systems, such as /sys/, /proc/, and /dev/.</p>
<p><b>systemd</b> will also reset the system clock during early boot if it appears to be set incorrectly. See &quot;System clock epoch&quot; section below.</p>
<p>Note that some but not all interfaces provided by systemd are covered by the <b>Interface Portability and Stability Promise</b>[1].</p>
<p>The D-Bus API of <b>systemd</b> is described in <b>org.freedesktop.systemd1</b>(5) and <b>org.freedesktop.LogControl1</b>(5).</p>
<p>Systems which invoke systemd in a container or initrd environment should implement the <b>Container Interface</b>[2] or <b>initrd Interface</b>[3] specifications, respectively.</p> <h2>UNITS</h2>
<p>systemd provides a dependency system between various entities called &quot;units&quot; of 11 different types. Units encapsulate various objects that are relevant for system boot-up and maintenance. The majority of units are configured in unit configuration files, whose syntax and basic set of options is described in <b>systemd.unit</b>(5), however some are created automatically from other configuration files, dynamically from system state or programmatically at runtime. Units may be in a number of states, described in the following table. Note that the various unit types may have a number of additional substates, which are mapped to the generalized unit states described here.</p>
<p><b>Table 1. Unit ACTIVE states</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>State</b></td> <td><b>Description</b></td> </tr> <tr> <td><i>active</i></td> <td>Started, bound, plugged in, ..., depending on the unit type.</td> </tr> <tr> <td><i>inactive</i></td> <td>Stopped, unbound, unplugged, ..., depending on the unit type.</td> </tr> <tr> <td><i>failed</i></td> <td>Similar to <b>inactive</b>, but the unit failed in some way (process returned error code on exit, crashed, an operation timed out, or after too many restarts).</td> </tr> <tr> <td><i>activating</i></td> <td>Changing from <b>inactive</b> to <b>active</b>.</td> </tr> <tr> <td><i>deactivating</i></td> <td>Changing from <b>active</b> to <b>inactive</b>.</td> </tr> <tr> <td><i>maintenance</i></td> <td>Unit is <b>inactive</b> and a maintenance operation is in progress.</td> </tr> <tr> <td><i>reloading</i></td> <td>Unit is <b>active</b> and it is reloading its configuration.</td> </tr> <tr> <td><i>refreshing</i></td> <td>Unit is <b>active</b> and a new mount is being activated in its namespace.</td> </tr>
</table>

<p>The following unit types are available:</p>

<p>1.Service units, which start and control daemons and the processes they consist of. For details, see <b>systemd.service</b>(5).</p>

<p>2.Socket units, which encapsulate local IPC or network sockets in the system, useful for socket-based activation. For details about socket units, see <b>systemd.socket</b>(5), for details on socket-based activation and other forms of activation, see <b><a href="/docs/linux/man/7-daemon/">daemon</a></b>(7).</p>

<p>3.Target units are useful to group units, or provide well-known synchronization points during boot-up, see <b>systemd.target</b>(5).</p>

<p>4.Device units expose kernel devices in systemd and may be used to implement device-based activation. For details, see <b>systemd.device</b>(5).</p>

<p>5.Mount units control mount points in the file system, for details see <b>systemd.mount</b>(5).</p>

<p>6.Automount units provide automount capabilities, for on-demand mounting of file systems as well as parallelized boot-up. See <b>systemd.automount</b>(5).</p>

<p>7.Timer units are useful for triggering activation of other units based on timers. You may find details in <b>systemd.timer</b>(5).</p>

<p>8.Swap units are very similar to mount units and encapsulate memory swap partitions or files of the operating system. They are described in <b>systemd.swap</b>(5).</p>

<p>9.Path units may be used to activate other services when file system objects change or are modified. See <b>systemd.path</b>(5).</p>

<p>10.Slice units may be used to group units which manage system processes (such as service and scope units) in a hierarchical tree for resource management purposes. See <b>systemd.slice</b>(5).</p>

<p>11.Scope units are similar to service units, but manage foreign processes instead of starting them as well. See <b>systemd.scope</b>(5).</p>
<p>Units are named as their configuration files. Some units have special semantics. A detailed list is available in <b>systemd.special</b>(7).</p>
<p>systemd knows various kinds of dependencies, including positive and negative requirement dependencies (i.e. <i>Requires=</i> and <i>Conflicts=</i>) as well as ordering dependencies (<i>After=</i> and <i>Before=</i>). NB: ordering and requirement dependencies are orthogonal. If only a requirement dependency exists between two units (e.g. foo.service requires bar.service), but no ordering dependency (e.g. foo.service after bar.service) and both are requested to start, they will be started in parallel. It is a common pattern that both requirement and ordering dependencies are placed between two units. Also note that the majority of dependencies are implicitly created and maintained by systemd. In most cases, it should be unnecessary to declare additional dependencies manually, however it is possible to do this.</p>
<p>Application programs and units (via dependencies) may request state changes of units. In systemd, these requests are encapsulated as 'jobs' and maintained in a job queue. Jobs may succeed or can fail, their execution is ordered based on the ordering dependencies of the units they have been scheduled for.</p>
<p>On boot systemd activates the target unit default.target whose job is to activate on-boot services and other on-boot units by pulling them in via dependencies. Usually, the unit name is just an alias (symlink) for either graphical.target (for fully-featured boots into the UI) or multi-user.target (for limited console-only boots for use in embedded or server environments, or similar; a subset of graphical.target). However, it is at the discretion of the administrator to configure it as an alias to any other target unit. See <b>systemd.special</b>(7) for details about these target units.</p>
<p>On first boot, <b>systemd</b> will enable or disable units according to preset policy. See <b>systemd.preset</b>(5) and &quot;First Boot Semantics&quot; in <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5).</p>
<p>systemd only keeps a minimal set of units loaded into memory. Specifically, the only units that are kept loaded into memory are those for which at least one of the following conditions is true:</p>

<p>1.It is in an active, activating, deactivating or failed state (i.e. in any unit state except for &quot;inactive&quot;)</p>

<p>2.It has a job queued for it</p>

<p>3.It is a dependency of at least one other unit that is loaded into memory</p>

<p>4.It has some form of resource still allocated (e.g. a service unit that is inactive but for which a process is still lingering that ignored the request to be terminated)</p>

<p>5.It has been pinned into memory programmatically by a D-Bus call</p>
<p>systemd will automatically and implicitly load units from disk — if they are not loaded yet — as soon as operations are requested for them. Thus, in many respects, the fact whether a unit is loaded or not is invisible to clients. Use <b>systemctl list-units --all</b> to comprehensively list all units currently loaded. Any unit for which none of the conditions above applies is promptly unloaded. Note that when a unit is unloaded from memory its accounting data is flushed out too. However, this data is generally not lost, as a journal log record is generated declaring the consumed resources whenever a unit shuts down.</p>
<p>Processes systemd spawns are placed in individual Linux control groups named after the unit which they belong to in the private systemd hierarchy. (see <b>Control Groups v2</b>[4] for more information about control groups, or short &quot;cgroups&quot;). systemd uses this to effectively keep track of processes. Control group information is maintained in the kernel, and is accessible via the file system hierarchy (beneath /sys/fs/cgroup/), or in tools such as <b><a href="/docs/linux/man/1-systemd-cgls/">systemd-cgls</a></b>(1) or <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1) (<b>ps xawf -eo pid,user,cgroup,args</b> is particularly useful to list all processes and the systemd units they belong to.).</p>
<p>systemd is compatible with various established Unix functionality such as /etc/fstab or the utmp database.</p>
<p>systemd has a minimal transaction system: if a unit is requested to start up or shut down it will add it and all its dependencies to a temporary transaction. Then, it will verify if the transaction is consistent (i.e. whether the ordering of all units is cycle-free). If it is not, systemd will try to fix it up, and removes non-essential jobs from the transaction that might remove the loop. Also, systemd tries to suppress non-essential jobs in the transaction that would stop a running service. Finally it is checked whether the jobs of the transaction contradict jobs that have already been queued, and optionally the transaction is aborted then. If all worked out and the transaction is consistent and minimized in its impact it is merged with all already outstanding jobs and added to the run queue. Effectively this means that before executing a requested operation, systemd will verify that it makes sense, fixing it if possible, and only failing if it really cannot work.</p>
<p>Note that transactions are generated independently of a unit's state at runtime, hence, for example, if a start job is requested on an already started unit, it will still generate a transaction and wake up any inactive dependencies (and cause propagation of other jobs as per the defined relationships). This is because the enqueued job is at the time of execution compared to the target unit's state and is marked successful and complete when both satisfy. However, this job also pulls in other dependencies due to the defined relationships and thus leads to, in our example, start jobs for any of those inactive units getting queued as well.</p>
<p>Units may be generated dynamically at boot and system manager reload time, for example based on other configuration files or parameters passed on the kernel command line. For details, see <b>systemd.generator</b>(7).</p> <h2>DIRECTORIES</h2>
<p>System unit directories</p>
<p>The systemd system manager reads unit configuration from various directories. Packages that want to install unit files shall place them in the directory returned by <b>pkg-config systemd --variable=systemdsystemunitdir</b>. Other directories checked are /usr/local/lib/systemd/system and /usr/lib/systemd/system. User configuration always takes precedence. <b>pkg-config systemd --variable=systemdsystemconfdir</b> returns the path of the system configuration directory. Packages should alter the content of these directories only with the <b>enable</b> and <b>disable</b> commands of the <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1) tool. Full list of directories is provided in <b>systemd.unit</b>(5).</p>
<p>User unit directories</p>
<p>Similar rules apply for the user unit directories. However, here the <b>XDG Base Directory specification</b>[5] is followed to find units. Applications should place their unit files in the directory returned by <b>pkg-config systemd --variable=systemduserunitdir</b>. Global configuration is done in the directory reported by <b>pkg-config systemd --variable=systemduserconfdir</b>. The <b>enable</b> and <b>disable</b> commands of the <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1) tool can handle both global (i.e. for all users) and private (for one user) enabling/disabling of units. Full list of directories is provided in <b>systemd.unit</b>(5).</p> <h2>SIGNALS</h2>
<p>The service listens to various UNIX process signals that can be used to request various actions asynchronously. The signal handling is enabled very early during boot, before any further processes are invoked. However, a supervising container manager or similar that intends to request these operations via this mechanism must take into consideration that this functionality is not available during the earliest initialization phase. An <b>sd_notify()</b> notification message carrying the <i>X_SYSTEMD_SIGNALS_LEVEL=2</i> field is emitted once the signal handlers are enabled, see below. This may be used to schedule submission of these signals correctly.</p>
<p><b>SIGTERM</b></p>
<p>Upon receiving this signal the systemd system manager serializes its state, reexecutes itself and deserializes the saved state again. This is mostly equivalent to <b>systemctl daemon-reexec</b>.</p><p>systemd user managers will start the exit.target unit when this signal is received. This is mostly equivalent to <b>systemctl --user start exit.target --job-mode=replace-irreversibly</b>.</p> <p><b>SIGINT</b></p>
<p>Upon receiving this signal the systemd system manager will start the ctrl-alt-del.target unit. This is mostly equivalent to <b>systemctl start ctrl-alt-del.target --job-mode=replace-irreversibly</b>. If this signal is received more than 7 times per 2s, an immediate reboot is triggered. Note that pressing Ctrl+Alt+Del on the console will trigger this signal. Hence, if a reboot is hanging, pressing Ctrl+Alt+Del more than 7 times in 2 seconds is a relatively safe way to trigger an immediate reboot.</p><p>systemd user managers treat this signal the same way as <b>SIGTERM</b>.</p> <p><b>SIGWINCH</b></p>
<p>When this signal is received the systemd system manager will start the kbrequest.target unit. This is mostly equivalent to <b>systemctl start kbrequest.target</b>.</p><p>This signal is ignored by systemd user managers.</p> <p><b>SIGPWR</b></p>
<p>When this signal is received the systemd manager will start the sigpwr.target unit. This is mostly equivalent to <b>systemctl start sigpwr.target</b>.</p>
<p><b>SIGUSR1</b></p>
<p>When this signal is received the systemd manager will try to reconnect to the D-Bus bus.</p>
<p><b>SIGUSR2</b></p>
<p>When this signal is received the systemd manager will log its complete state in human-readable form. The data logged is the same as printed by <b>systemd-analyze dump</b>.</p>
<p><b>SIGHUP</b></p>
<p>Reloads the complete daemon configuration. This is mostly equivalent to <b>systemctl daemon-reload</b>.</p>
<p><b>SIGRTMIN+0</b></p>
<p>Enters default mode, starts the default.target unit. This is mostly equivalent to <b>systemctl isolate default.target</b>.</p>
<p><b>SIGRTMIN+1</b></p>
<p>Enters rescue mode, starts the rescue.target unit. This is mostly equivalent to <b>systemctl isolate rescue.target</b>.</p>
<p><b>SIGRTMIN+2</b></p>
<p>Enters emergency mode, starts the emergency.service unit. This is mostly equivalent to <b>systemctl isolate emergency.service</b>.</p>
<p><b>SIGRTMIN+3</b></p>
<p>Halts the machine, starts the halt.target unit. This is mostly equivalent to <b>systemctl start halt.target --job-mode=replace-irreversibly</b>.</p>
<p><b>SIGRTMIN+4</b></p>
<p>Powers off the machine, starts the poweroff.target unit. This is mostly equivalent to <b>systemctl start poweroff.target --job-mode=replace-irreversibly</b>.</p>
<p><b>SIGRTMIN+5</b></p>
<p>Reboots the machine, starts the reboot.target unit. This is mostly equivalent to <b>systemctl start reboot.target --job-mode=replace-irreversibly</b>.</p>
<p><b>SIGRTMIN+6</b></p>
<p>Reboots the machine via kexec, starts the kexec.target unit. This is mostly equivalent to <b>systemctl start kexec.target --job-mode=replace-irreversibly</b>.</p>
<p><b>SIGRTMIN+7</b></p>
<p>Reboots userspace, starts the soft-reboot.target unit. This is mostly equivalent to <b>systemctl start soft-reboot.target --job-mode=replace-irreversibly</b>.</p><p>Added in version 254.</p> <p><b>SIGRTMIN+13</b></p>
<p>Immediately halts the machine.</p>
<p><b>SIGRTMIN+14</b></p>
<p>Immediately powers off the machine.</p>
<p><b>SIGRTMIN+15</b></p>
<p>Immediately reboots the machine.</p>
<p><b>SIGRTMIN+16</b></p>
<p>Immediately reboots the machine with kexec.</p>
<p><b>SIGRTMIN+17</b></p>
<p>Immediately reboots the userspace.</p><p>Added in version 254.</p> <p><b>SIGRTMIN+20</b></p>
<p>Enables display of status messages on the console, as controlled via <i>systemd.show_status=1</i> on the kernel command line.</p><p>You may want to use <b>SetShowStatus()</b> instead of <b>SIGRTMIN+20</b> in order to prevent race conditions. See <b>org.freedesktop.systemd1</b>(5).</p> <p><b>SIGRTMIN+21</b></p>
<p>Disables display of status messages on the console, as controlled via <i>systemd.show_status=0</i> on the kernel command line.</p><p>You may want to use <b>SetShowStatus()</b> instead of <b>SIGRTMIN+21</b> in order to prevent race conditions. See <b>org.freedesktop.systemd1</b>(5).</p> <p><b>SIGRTMIN+22</b></p>
<p>Sets the service manager's log level to &quot;debug&quot;, in a fashion equivalent to <i>systemd.log_level=debug</i> on the kernel command line.</p>
<p><b>SIGRTMIN+23</b></p>
<p>Restores the log level to its configured value. The configured value is derived from – in order of priority – the value specified with <i>systemd.log-level=</i> on the kernel command line, or the value specified with <b>LogLevel=</b> in the configuration file, or the built-in default of &quot;info&quot;.</p><p>Added in version 239.</p> <p><b>SIGRTMIN+24</b></p>
<p>Immediately exits the manager (only available for --user instances).</p><p>Added in version 195.</p> <p><b>SIGRTMIN+25</b></p>
<p>Upon receiving this signal the systemd manager will reexecute itself. This is mostly equivalent to <b>systemctl daemon-reexec</b> except that it will be done asynchronously.</p><p>The systemd system manager treats this signal the same way as <b>SIGTERM</b>.</p>
<p>Added in version 250.</p> <p><b>SIGRTMIN+26</b></p>
<p>Restores the log target to its configured value. The configured value is derived from – in order of priority – the value specified with <i>systemd.log-target=</i> on the kernel command line, or the value specified with <b>LogTarget=</b> in the configuration file, or the built-in default.</p><p>Added in version 239.</p> <p><b>SIGRTMIN+27</b>, <b>SIGRTMIN+28</b></p>
<p>Sets the log target to &quot;console&quot; on <b>SIGRTMIN+27</b> (or &quot;kmsg&quot; on <b>SIGRTMIN+28</b>), in a fashion equivalent to <i>systemd.log_target=console</i> (or <i>systemd.log_target=kmsg</i> on <b>SIGRTMIN+28</b>) on the kernel command line.</p><p>Added in version 239.</p> <h2>ENVIRONMENT</h2>
<p>The environment block for the system manager is initially set by the kernel. (In particular, &quot;key=value&quot; assignments on the kernel command line are turned into environment variables for PID 1). For the user manager, the system manager sets the environment as described in the &quot;Environment Variables in Spawned Processes&quot; section of <b>systemd.exec</b>(5). The <i>DefaultEnvironment=</i> setting in the system manager applies to all services including user@.service. Additional entries may be configured (as for any other service) through the <i>Environment=</i> and <i>EnvironmentFile=</i> settings for user@.service (see <b>systemd.exec</b>(5)). Also, additional environment variables may be set through the <i>ManagerEnvironment=</i> setting in <b>systemd-system.conf</b>(5) and <b>systemd-user.conf</b>(5).</p>
<p>Some of the variables understood by <b>systemd</b>:</p>
<p><i>$SYSTEMD_LOG_LEVEL</i></p>
<p>The maximum log level of emitted messages (messages with a higher log level, i.e. less important ones, will be suppressed). Takes a comma-separated list of values. A value may be either one of (in order of decreasing importance) <b>emerg</b>, <b>alert</b>, <b>crit</b>, <b>err</b>, <b>warning</b>, <b>notice</b>, <b>info</b>, <b>debug</b>, or an integer in the range 0...7. See <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) for more information. Each value may optionally be prefixed with one of <b>console</b>, <b>syslog</b>, <b>kmsg</b> or <b>journal</b> followed by a colon to set the maximum log level for that specific log target (e.g. <b>SYSTEMD_LOG_LEVEL=debug,console:info</b> specifies to log at debug level except when logging to the console which should be at info level). Note that the global maximum log level takes priority over any per target maximum log levels.</p><p>This can be overridden with <b>--log-level=</b>.</p> <p><i>$SYSTEMD_LOG_COLOR</i></p>
<p>A boolean. If true, messages written to the tty will be colored according to priority.</p><p>This can be overridden with <b>--log-color=</b>.</p> <p><i>$SYSTEMD_LOG_TIME</i></p>
<p>A boolean. If true, console log messages will be prefixed with a timestamp.</p><p>This can be overridden with <b>--log-time=</b>.</p>
<p>Added in version 246.</p> <p><i>$SYSTEMD_LOG_LOCATION</i></p>
<p>A boolean. If true, messages will be prefixed with a filename and line number in the source code where the message originates.</p><p>This can be overridden with <b>--log-location=</b>.</p> <p><i>$SYSTEMD_LOG_TID</i></p>
<p>A boolean. If true, messages will be prefixed with the current numerical thread ID (TID).</p><p>Added in version 247.</p> <p><i>$SYSTEMD_LOG_TARGET</i></p>
<p>The destination for log messages. One of <b>console</b> (log to the attached tty), <b>console-prefixed</b> (log to the attached tty but with prefixes encoding the log level and &quot;facility&quot;, see <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3), <b>kmsg</b> (log to the kernel circular log buffer), <b>journal</b> (log to the journal), <b>journal-or-kmsg</b> (log to the journal if available, and to kmsg otherwise), <b>auto</b> (determine the appropriate log target automatically, the default), <b>null</b> (disable log output).</p><p>This can be overridden with <b>--log-target=</b>.</p> <p><i>$SYSTEMD_LOG_RATELIMIT_KMSG</i></p>
<p>Whether to ratelimit kmsg or not. Takes a boolean. Defaults to &quot;true&quot;. If disabled, systemd will not ratelimit messages written to kmsg.</p><p>Added in version 254.</p> <p><i>$XDG_CONFIG_HOME</i>, <i>$XDG_CONFIG_DIRS</i>, <i>$XDG_DATA_HOME</i>, <i>$XDG_DATA_DIRS</i></p>
<p>The systemd user manager uses these variables in accordance to the <b>XDG Base Directory specification</b>[5] to find its configuration.</p>
<p><i>$SYSTEMD_UNIT_PATH</i>, <i>$SYSTEMD_GENERATOR_PATH</i>, <i>$SYSTEMD_ENVIRONMENT_GENERATOR_PATH</i></p>
<p>Controls where systemd looks for unit files and generators.</p><p>These variables may contain a list of paths, separated by colons (&quot;:&quot;). When set, if the list ends with an empty component (&quot;...:&quot;), this list is prepended to the usual set of paths. Otherwise, the specified list replaces the usual set of paths.</p> <p><i>$SYSTEMD_PAGER</i>, <i>$PAGER</i></p>
<p>Pager to use when <b>--no-pager</b> is not given. <i>$SYSTEMD_PAGER</i> is used if set; otherwise <i>$PAGER</i> is used. If neither <i>$SYSTEMD_PAGER</i> nor <i>$PAGER</i> are set, a set of well-known pager implementations is tried in turn, including <b><a href="/docs/linux/man/1-less/">less</a></b>(1) and <b><a href="/docs/linux/man/1-more/">more</a></b>(1), until one is found. If no pager implementation is discovered, no pager is invoked. Setting those environment variables to an empty string or the value &quot;cat&quot; is equivalent to passing <b>--no-pager</b>.</p><p>Note: if <i>$SYSTEMD_PAGERSECURE</i> is not set, <i>$SYSTEMD_PAGER</i> and <i>$PAGER</i> can only be used to disable the pager (with &quot;cat&quot; or &quot;&quot;), and are otherwise ignored.</p> <p><i>$SYSTEMD_LESS</i></p>
<p>Override the options passed to <b>less</b> (by default &quot;FRSXMK&quot;).</p><p>Users might want to change two options in particular:</p>
<p><b>K</b></p>
<p>This option instructs the pager to exit immediately when Ctrl+C is pressed. To allow <b>less</b> to handle Ctrl+C itself to switch back to the pager command prompt, unset this option.</p><p>If the value of <i>$SYSTEMD_LESS</i> does not include &quot;K&quot;, and the pager that is invoked is <b>less</b>, Ctrl+C will be ignored by the executable, and needs to be handled by the pager.</p> <p><b>X</b></p>
<p>This option instructs the pager to not send termcap initialization and deinitialization strings to the terminal. It is set by default to allow command output to remain visible in the terminal even after the pager exits. Nevertheless, this prevents some pager functionality from working, in particular paged output cannot be scrolled with the mouse.</p>
<p>Note that setting the regular <i>$LESS</i> environment variable has no effect for <b>less</b> invocations by systemd tools.</p>
<p>See <b><a href="/docs/linux/man/1-less/">less</a></b>(1) for more discussion.</p> <p><i>$SYSTEMD_LESSCHARSET</i></p>
<p>Override the charset passed to <b>less</b> (by default &quot;utf-8&quot;, if the invoking terminal is determined to be UTF-8 compatible).</p><p>Note that setting the regular <i>$LESSCHARSET</i> environment variable has no effect for <b>less</b> invocations by systemd tools.</p> <p><i>$SYSTEMD_PAGERSECURE</i></p>
<p>Common pager commands like <b><a href="/docs/linux/man/1-less/">less</a></b>(1), in addition to &quot;paging&quot;, i.e. scrolling through the output, support opening of or writing to other files and running arbitrary shell commands. When commands are invoked with elevated privileges, for example under <b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8) or <b><a href="/docs/linux/man/1-pkexec/">pkexec</a></b>(1), the pager becomes a security boundary. Care must be taken that only programs with strictly limited functionality are used as pagers, and unintended interactive features like opening or creation of new files or starting of subprocesses are not allowed. &quot;Secure mode&quot; for the pager may be enabled as described below, <i>if the pager supports that</i> (most pagers are not written in a way that takes this into consideration). It is recommended to either explicitly enable &quot;secure mode&quot; or to completely disable the pager using <b>--no-pager</b> or <i>PAGER=cat</i> when allowing untrusted users to execute commands with elevated privileges.</p><p>This option takes a boolean argument. When set to true, the &quot;secure mode&quot; of the pager is enabled. In &quot;secure mode&quot;, <b>LESSSECURE=1</b> will be set when invoking the pager, which instructs the pager to disable commands that open or create new files or start new subprocesses. Currently only <b><a href="/docs/linux/man/1-less/">less</a></b>(1) is known to understand this variable and implement &quot;secure mode&quot;.</p>
<p>When set to false, no limitation is placed on the pager. Setting <i>SYSTEMD_PAGERSECURE=0</i> or not removing it from the inherited environment may allow the user to invoke arbitrary commands.</p>
<p>When <i>$SYSTEMD_PAGERSECURE</i> is not set, systemd tools attempt to automatically figure out if &quot;secure mode&quot; should be enabled and whether the pager supports it. &quot;Secure mode&quot; is enabled if the effective UID is not the same as the owner of the login session, see <b><a href="/docs/linux/man/2-geteuid/">geteuid</a></b>(2) and <b><a href="/docs/linux/man/3-sd_pid_get_owner_uid/">sd_pid_get_owner_uid</a></b>(3), or when running under <b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8) or similar tools (<i>$SUDO_UID</i> is set [6]). In those cases, <i>SYSTEMD_PAGERSECURE=1</i> will be set and pagers which are not known to implement &quot;secure mode&quot; will not be used at all. Note that this autodetection only covers the most common mechanisms to elevate privileges and is intended as convenience. It is recommended to explicitly set <i>$SYSTEMD_PAGERSECURE</i> or disable the pager.</p>
<p>Note that if the <i>$SYSTEMD_PAGER</i> or <i>$PAGER</i> variables are to be honoured, other than to disable the pager, <i>$SYSTEMD_PAGERSECURE</i> must be set too.</p> <p><i>$SYSTEMD_COLORS</i></p>
<p>Takes a boolean argument, or a special value. By default (unset), <b>systemd</b> and related utilities will use colors in their output if possible. If <i>$COLORTERM</i> is set to &quot;truecolor&quot; or &quot;24bit&quot;, 24-bit colors will be enabled, 256 colors otherwise, unless <i>$NO_COLOR</i> or <i>$TERM</i> indicates colors are disabled.</p><p><b>true</b></p>
<p>Same as unset, except that <i>$NO_COLOR</i> is ignored.</p>
<p><b>false</b></p>
<p>The output will be monochrome.</p>
<p>&quot;16&quot;, &quot;256&quot;, &quot;24bit&quot;</p>
<p>Always use the base 16 ANSI colors, 256 colors, or 24 bit color, respectively.</p>
<p>&quot;auto-16&quot;, &quot;auto-256&quot;, &quot;auto-24bit&quot;</p>
<p>Use the given quantity of colours, subject to <i>$TERM</i>, and what the console is connected to.</p> <p><i>$SYSTEMD_URLIFY</i></p>
<p>The value must be a boolean. Controls whether clickable links should be generated in the output for terminal emulators supporting this. This can be specified to override the decision that <b>systemd</b> makes based on <i>$TERM</i> and other conditions.</p>
<p><i>$LISTEN_PID</i>, <i>$LISTEN_PIDFDID</i>, <i>$LISTEN_FDS</i>, <i>$LISTEN_FDNAMES</i></p>
<p>Set by systemd for supervised processes during socket-based activation. See <b><a href="/docs/linux/man/3-sd_listen_fds/">sd_listen_fds</a></b>(3) for more information.</p>
<p><i>$NOTIFY_SOCKET</i></p>
<p>Set by service manager for its services for status and readiness notifications. Also consumed by service manager for notifying supervising container managers or service managers up the stack about its own progress. See <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3) and the relevant section below for more information.</p>
<p>For further environment variables understood by systemd and its various components, see <b>Known Environment Variables</b>[7].</p> <h2>KERNEL COMMAND LINE</h2>
<p>When run as the system instance, systemd parses a number of options listed below. They can be specified as kernel command line arguments which are parsed from a number of sources depending on the environment in which systemd is executed. If run inside a Linux container, these options are parsed from the command line arguments passed to systemd itself, next to any of the command line options listed in the Options section above. If run outside of Linux containers, these arguments are parsed from /proc/cmdline instead.</p>
<p>The following variables are understood:</p>
<p><i>systemd.unit=</i>, <i>rd.systemd.unit=</i></p>
<p>Overrides the unit to activate on boot. Defaults to default.target. This may be used to temporarily boot into a different boot unit, for example rescue.target or emergency.service. See <b>systemd.special</b>(7) for details about these units. The option prefixed with &quot;rd.&quot; is honored only in the initrd, while the one that is not prefixed only in the main system.</p>
<p><i>systemd.dump_core</i></p>
<p>Takes a boolean argument or enables the option if specified without an argument. If enabled, the systemd manager (PID 1) dumps core when it crashes. Otherwise, no core dump is created. Defaults to enabled.</p><p>Added in version 233.</p> <p><i>systemd.crash_chvt</i></p>
<p>Takes a positive integer, or a boolean argument. Can be also specified without an argument, with the same effect as a positive boolean. If a positive integer (in the range 1–63) is specified, the system manager (PID 1) will activate the specified virtual terminal when it crashes. Defaults to disabled, meaning that no such switch is attempted. If set to enabled, the virtual terminal the kernel messages are written to is used instead.</p><p>Added in version 233.</p> <p><i>systemd.crash_shell</i></p>
<p>Takes a boolean argument or enables the option if specified without an argument. If enabled, the system manager (PID 1) spawns a shell when it crashes. Otherwise, no shell is spawned. Defaults to disabled, for security reasons, as the shell is not protected by password authentication.</p><p>Added in version 233.</p> <p><i>systemd.crash_action=</i></p>
<p>Takes one of &quot;freeze&quot;, &quot;reboot&quot; or &quot;poweroff&quot;. Defaults to &quot;freeze&quot;. If set to &quot;freeze&quot;, the system will hang indefinitely when the system manager (PID 1) crashes. If set to &quot;reboot&quot;, the system manager (PID 1) will reboot the machine automatically when it crashes, after a 10s delay. If set to &quot;poweroff&quot;, the system manager (PID 1) will power off the machine immediately when it crashes. If combined with <i>systemd.crash_shell</i>, the configured crash action is executed after the shell exits.</p><p>Added in version 256.</p> <p><i>systemd.confirm_spawn</i></p>
<p>Takes a boolean argument or a path to the virtual console where the confirmation messages should be emitted. Can be also specified without an argument, with the same effect as a positive boolean. If enabled, the system manager (PID 1) asks for confirmation when spawning processes using <b>/dev/console</b>. If a path or a console name (such as &quot;ttyS0&quot;) is provided, the virtual console pointed to by this path or described by the give name will be used instead. Defaults to disabled.</p><p>Added in version 233.</p> <p><i>systemd.service_watchdogs=</i></p>
<p>Takes a boolean argument. If disabled, all service runtime watchdogs (<b>WatchdogSec=</b>) and emergency actions (e.g. <b>OnFailure=</b> or <b>StartLimitAction=</b>) are ignored by the system manager (PID 1); see <b>systemd.service</b>(5). Defaults to enabled, i.e. watchdogs and failure actions are processed normally. The hardware watchdog is not affected by this option.</p><p>Added in version 237.</p> <p><i>systemd.show_status</i></p>
<p>Takes a boolean argument or the constants <b>error</b> and <b>auto</b>. Can be also specified without an argument, with the same effect as a positive boolean. If enabled, the systemd manager (PID 1) shows terse service status updates on the console during bootup. With <b>error</b>, only messages about failures are shown, but boot is otherwise quiet. <b>auto</b> behaves like <b>false</b> until there is a significant delay in boot. Defaults to enabled, unless <b>quiet</b> is passed as kernel command line option, in which case it defaults to <b>error</b>. If specified overrides the system manager configuration file option <b>ShowStatus=</b>, see <b>systemd-system.conf</b>(5).</p><p>Added in version 233.</p> <p><i>systemd.status_unit_format=</i></p>
<p>Takes <b>name</b>, <b>description</b> or <b>combined</b> as the value. If <b>name</b>, the system manager will use unit names in status messages. If <b>combined</b>, the system manager will use unit names and description in status messages. When specified, overrides the system manager configuration file option <b>StatusUnitFormat=</b>, see <b>systemd-system.conf</b>(5).</p><p>Added in version 243.</p> <p><i>systemd.log_color</i>, <i>systemd.log_level=</i>, <i>systemd.log_location</i>, <i>systemd.log_target=</i>, <i>systemd.log_time</i>, <i>systemd.log_tid</i>, <i>systemd.log_ratelimit_kmsg</i></p>
<p>Controls log output, with the same effect as the <i>$SYSTEMD_LOG_COLOR</i>, <i>$SYSTEMD_LOG_LEVEL</i>, <i>$SYSTEMD_LOG_LOCATION</i>, <i>$SYSTEMD_LOG_TARGET</i>, <i>$SYSTEMD_LOG_TIME</i>, <i>$SYSTEMD_LOG_TID</i> and <i>$SYSTEMD_LOG_RATELIMIT_KMSG</i> environment variables described above. <i>systemd.log_color</i>, <i>systemd.log_location</i>, <i>systemd.log_time</i>, <i>systemd.log_tid</i> and <i>systemd.log_ratelimit_kmsg</i> can be specified without an argument, with the same effect as a positive boolean.</p>
<p><i>systemd.default_standard_output=</i>, <i>systemd.default_standard_error=</i></p>
<p>Controls default standard output and error output for services and sockets. That is, controls the default for <b>StandardOutput=</b> and <b>StandardError=</b> (see <b>systemd.exec</b>(5) for details). Takes one of <b>inherit</b>, <b>null</b>, <b>tty</b>, <b>journal</b>, <b>journal+console</b>, <b>kmsg</b>, <b>kmsg+console</b>. If the argument is omitted <i>systemd.default-standard-output=</i> defaults to <b>journal</b> and <i>systemd.default-standard-error=</i> to <b>inherit</b>.</p>
<p><i>systemd.setenv=</i></p>
<p>Takes a string argument in the form VARIABLE=VALUE. May be used to set default environment variables to add to forked child processes. May be used more than once to set multiple variables.</p>
<p><i>systemd.machine_id=</i></p>
<p>Takes a 32 character hex value to be used for setting the machine-id. Intended mostly for network booting where the same machine-id is desired for every boot.</p><p>Added in version 229.</p> <p><i>systemd.set_credential=</i>, <i>systemd.set_credential_binary=</i></p>
<p>Sets a system credential, which can then be propagated to system services using the <i>ImportCredential=</i> or <i>LoadCredential=</i> setting, see <b>systemd.exec</b>(5) for details. Takes a pair of credential name and value, separated by a colon. The <i>systemd.set_credential=</i> parameter expects the credential value in literal text form, the <i>systemd.set_credential_binary=</i> parameter takes binary data encoded in Base64. Note that the kernel command line is typically accessible by unprivileged programs in /proc/cmdline. Thus, this mechanism is not suitable for transferring sensitive data. Use it only for data that is not sensitive (e.g. public keys/certificates, rather than private keys), or in testing/debugging environments.</p><p>For further information see <b>System and Service Credentials</b>[8] documentation.</p>
<p>Added in version 251.</p> <p><i>systemd.import_credentials=</i></p>
<p>Takes a boolean argument. If false disables importing credentials from the kernel command line, the DMI/SMBIOS OEM string table, the qemu_fw_cfg subsystem or the EFI kernel stub.</p><p>Added in version 251.</p> <p><i>quiet</i></p>
<p>Turn off status output at boot, much like <i>systemd.show_status=no</i> would. Note that this option is also read by the kernel itself and disables kernel log output. Passing this option hence turns off the usual output from both the system manager and the kernel.</p><p>Added in version 186.</p> <p><i>debug</i></p>
<p>Turn on debugging output. This is equivalent to <i>systemd.log_level=debug</i>. Note that this option is also read by the kernel itself and enables kernel debug output. Passing this option hence turns on the debug output from both the system manager and the kernel.</p><p>Added in version 205.</p> <p><i>emergency</i>, <i>rd.emergency</i></p>
<p>Boot into emergency mode. Those options are equivalent to <i>systemd.unit=emergency.target</i> or <i>rd.systemd.unit=emergency.target</i>, respectively. They were initially provided for compatibility with SysV, but are retained as convenient shortcuts.</p><p>Added in version 186.</p> <p><i>rescue</i>, <i>rd.rescue</i>, <i>single</i>, <i>1</i></p>
<p>Boot into rescue mode. Those options are equivalent to either <i>systemd.unit=rescue.target</i> or <i>rd.systemd.unit=rescue.target</i>. They were initially provided for compatibility with SysV, but are retained as convenient shortcuts.</p><p>Added in version 186.</p> <p><i>3</i>, <i>5</i></p>
<p>Shortcuts to boot into specific targets: <i>3</i> is equivalent to <i>systemd.unit=multi-user.target</i> and <i>5</i> is equivalent to <i>systemd.unit=graphical.target</i>. Those options were initially provided for compatibility with SysV, but are retained as convenient shortcuts.</p><p>Added in version 186.</p> <p><i>locale.LANG=</i>, <i>locale.LANGUAGE=</i>, <i>locale.LC_CTYPE=</i>, <i>locale.LC_NUMERIC=</i>, <i>locale.LC_TIME=</i>, <i>locale.LC_COLLATE=</i>, <i>locale.LC_MONETARY=</i>, <i>locale.LC_MESSAGES=</i>, <i>locale.LC_PAPER=</i>, <i>locale.LC_NAME=</i>, <i>locale.LC_ADDRESS=</i>, <i>locale.LC_TELEPHONE=</i>, <i>locale.LC_MEASUREMENT=</i>, <i>locale.LC_IDENTIFICATION=</i></p>
<p>Set the system locale to use. This overrides the settings in /etc/locale.conf. For more information, see <b>locale.conf</b>(5) and <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7).</p><p>Added in version 186.</p> <p><i>systemd.minimum_uptime_sec=</i></p>
<p>Takes a time in seconds. Specifies the minimum uptime of the system before the system shuts down. For more information see the <i>MinimumUptimeSec=</i> setting described in <b>systemd-system.conf</b>(5).</p><p>Added in version 261.</p> <p>For other kernel command line parameters understood by components of the core OS, please refer to <b><a href="/docs/linux/man/7-kernel-command-line/">kernel-command-line</a></b>(7).</p> <h2>SYSTEM CREDENTIALS</h2>
<p>During initialization the service manager will import credentials from various sources into the system's set of credentials, which can then be propagated into services and consumed by generators:</p>

<p>•When the service manager first initializes it will read system credentials from SMBIOS Type 11 vendor strings <i>io.systemd.credential:</i><i></i><i>name</i><i>=</i><i></i><i>value</i>, and <i>io.systemd.credential.binary:</i><i></i><i>name</i><i>=</i><i></i><i>value</i>.</p>

<p>•At the same time it will import credentials from QEMU &quot;fw_cfg&quot;. (Note that the SMBIOS mechanism is generally preferred, because it is faster and generic.)</p>

<p>•Credentials may be passed via the kernel command line, using the <i>systemd.set-credential=</i> parameter, see above.</p>

<p>•Credentials may be passed from the UEFI environment via <b>systemd-stub</b>(7).</p>

<p>•When the service manager is invoked during the initrd → host transition it will import all files in /run/credentials/@initrd/ as system credentials.</p>
<p>Invoke <b><a href="/docs/linux/man/1-systemd-creds/">systemd-creds</a></b>(1) as follows to see the list of credentials passed into the system:</p>
 <pre># systemd-creds --system list</pre> <p>For further information see <b>System and Service Credentials</b>[8] documentation.</p>
<p>The service manager when run as PID 1 consumes the following system credentials:</p>
<p><i>vmm.notify_socket</i></p>
<p>Contains a <b>AF_VSOCK</b> or <b>AF_UNIX</b> address where to send a <b>READY=1</b> notification message when the service manager has completed booting. See <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3) and the next section for more information. Note that in case the hypervisor does not support <b>SOCK_DGRAM</b> over <b>AF_VSOCK</b>, <b>SOCK_SEQPACKET</b> will be tried instead. The credential payload for <b>AF_VSOCK</b> should be a string in the form &quot;vsock:CID:PORT&quot;. &quot;vsock-stream&quot;, &quot;vsock-dgram&quot; and &quot;vsock-seqpacket&quot; can be used instead of &quot;vsock&quot; to force usage of the corresponding socket type.</p><p>This feature is useful for machine managers or other processes on the host to receive a notification via VSOCK when a virtual machine has finished booting.</p>
<p>Added in version 254.</p> <p><i>system.machine_id</i></p>
<p>Takes a 128bit hexadecimal ID to initialize /etc/machine-id from, if the file is not set up yet. See <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5) for details.</p><p>Added in version 254.</p> <p>For a list of system credentials various other components of systemd consume, see <b>systemd.system-credentials</b>(7).</p> <h2>READINESS PROTOCOL</h2>
<p>The service manager implements a readiness notification protocol both between the manager and its services (i.e. down the stack), and between the manager and a potential supervisor further up the stack (the latter could be a machine or container manager, or in case of a per-user service manager the system service manager instance). The basic protocol (and the suggested API for it) is described in <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3).</p>
<p>The notification socket the service manager (including PID 1) uses for reporting readiness to its own supervisor is set via the usual <i>$NOTIFY_SOCKET</i> environment variable (see above). Since this is directly settable only for container managers and for the per-user instance of the service manager, an additional mechanism to configure this is available, in particular intended for use in VM environments: the <i>vmm.notify_socket</i> system credential (see above) may be set to a suitable socket (typically an <b>AF_VSOCK</b> one) via SMBIOS Type 11 vendor strings. For details see above.</p>
<p>The notification protocol from the service manager up the stack towards a supervisor supports a number of extension fields that allow a supervisor to learn about specific properties of the system and track its boot progress. Specifically the following fields are sent:</p>

<p>•An <i>X_SYSTEMD_HOSTNAME=...</i> message will be sent out once the initial hostname for the system has been determined. Note that during later runtime the hostname might be changed again programmatically, and (currently) no further notifications are sent out in that case.</p><p>Added in version 256.</p> 
<p>•An <i>X_SYSTEMD_MACHINE_ID=...</i> message will be sent out once the machine ID of the system has been determined. See <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5) for details.</p><p>Added in version 256.</p> 
<p>•An <i>X_SYSTEMD_SIGNALS_LEVEL=...</i> message will be sent out once the service manager installed the various UNIX process signal handlers described above. The field's value is an unsigned integer formatted as decimal string, and indicates the supported UNIX process signal feature level of the service manager. Currently, only a single feature level is defined:</p>
<p>•<i>X_SYSTEMD_SIGNALS_LEVEL=2</i> covers the various UNIX process signals documented above – which are a superset of those supported by the historical SysV init system.</p>
<p>Signals sent to PID 1 before this message is sent might not be handled correctly yet. A consumer of these messages should parse the value as an unsigned integer that indicates the level of support. For now only the mentioned level 2 is defined, but later on additional levels might be defined with higher integers, that will implement a superset of the currently defined behaviour.</p>
<p>Added in version 256.</p> 
<p>•<i>X_SYSTEMD_UNIT_ACTIVE=...</i> and <i>X_SYSTEMD_UNIT_INACTIVE=...</i> messages will be sent out for each target unit as it becomes active or stops being active. This is useful to track boot progress and functionality. For example, once the ssh-access.target unit is reported started SSH access is typically available, see <b>systemd.special</b>(7) for details.</p><p>Added in version 256.</p> 
<p>•An <i>X_SYSTEMD_SHUTDOWN=...</i> message will be sent out very shortly before the system shuts down. The value is one of the strings &quot;reboot&quot;, &quot;halt&quot;, &quot;poweroff&quot;, &quot;kexec&quot; and indicates which kind of shutdown is being executed.</p><p>Added in version 256.</p> 
<p>•An <i>X_SYSTEMD_REBOOT_PARAMETER=...</i> message will also be sent out very shortly before the system shuts down. Its value is the reboot argument as configured with <b>systemctl --reboot-argument=...</b>.</p><p>Added in version 256.</p> <p>Note that these extension fields are sent in addition to the regular &quot;READY=1&quot; and &quot;RELOADING=1&quot; notifications.</p> <h2>OPTIONS</h2>
<p><b>systemd</b> is only very rarely invoked directly, since it is started early and is already running by the time users may interact with it. Normally, tools like <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1) are used to give commands to the manager. Since <b>systemd</b> is usually not invoked directly, the options listed below are mostly useful for debugging and special purposes.</p> <h3>Introspection and debugging options</h3>
<p>Those options are used for testing and introspection, and <b>systemd</b> may be invoked with them at any time:</p>
<p><b>--dump-configuration-items</b></p>
<p>Dump understood unit configuration items. This outputs a terse but complete list of configuration items understood in unit definition files.</p>
<p><b>--dump-bus-properties</b></p>
<p>Dump exposed bus properties. This outputs a terse but complete list of properties exposed on D-Bus.</p><p>Added in version 239.</p> <p><b>--test</b></p>
<p>Determine the initial start-up transaction (i.e. the list of jobs enqueued at start-up), dump it and exit — without actually executing any of the determined jobs. This option is useful for debugging only. Note that during regular service manager start-up additional units not shown by this operation may be started, because hardware, socket, bus or other kinds of activation might add additional jobs as the transaction is executed. Use <b>--system</b> to request the initial transaction of the system service manager (this is also the implied default), combine with <b>--user</b> to request the initial transaction of the per-user service manager instead.</p>
<p><b>--system</b>, <b>--user</b></p>
<p>When used in conjunction with <b>--test</b>, selects whether to calculate the initial transaction for the system instance or for a per-user instance. These options have no effect when invoked without <b>--test</b>, as during regular (i.e. non-<b>--test</b>) invocations the service manager will automatically detect whether it shall operate in system or per-user mode, by checking whether the PID it is run as is 1 or not. Note that it is not supported booting and maintaining a system with the service manager running in <b>--system</b> mode but with a PID other than 1.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h3>Options that duplicate kernel command line settings</h3>
<p>Those options correspond directly to options listed above in &quot;Kernel Command Line&quot;. Both forms may be used equivalently for the system manager, but it is recommended to use the forms listed above in this context, because they are properly namespaced. When an option is specified both on the kernel command line and as a normal command line argument, the latter has higher precedence.</p>
<p>When <b>systemd</b> is used as a user manager, the kernel command line is ignored and only the options described below are understood. Nevertheless, <b>systemd</b> is usually started in this mode through the <b>user@.service</b>(5) service, which is shared between all users. It may be more convenient to use configuration files to modify settings (see <b>systemd-user.conf</b>(5)), or environment variables. See the &quot;Environment&quot; section above for a discussion of how the environment block is set.</p>
<p><b>--unit=</b></p>
<p>Set default unit to activate on startup. If not specified, defaults to default.target. See <i>systemd.unit=</i> above.</p>
<p><b>--dump-core</b></p>
<p>Enable core dumping on crash. This switch has no effect when running as user instance. Same as <i>systemd.dump_core=</i> above.</p>
<p><b>--crash-vt=</b><b></b><i>VT</i></p>
<p>Switch to a specific virtual console (VT) on crash. This switch has no effect when running as user instance. Same as <i>systemd.crash_chvt=</i> above (but not the different spelling!).</p><p>Added in version 227.</p> <p><b>--crash-shell</b></p>
<p>Run a shell on crash. This switch has no effect when running as user instance. See <i>systemd.crash_shell=</i> above.</p>
<p><b>--crash-action=</b></p>
<p>Specify what to do when the system manager (PID 1) crashes. This switch has no effect when <b>systemd</b> is running as user instance. See <i>systemd.crash_action=</i> above.</p><p>Added in version 256.</p> <p><b>--confirm-spawn</b></p>
<p>Ask for confirmation when spawning processes. This switch has no effect when run as user instance. See <i>systemd.confirm_spawn</i> above.</p>
<p><b>--show-status</b></p>
<p>Show terse unit status information on the console during boot-up and shutdown. See <i>systemd.show_status</i> above.</p><p>Added in version 244.</p> <p><b>--log-color</b></p>
<p>Highlight important log messages. See <i>systemd.log_color</i> above.</p><p>Added in version 244.</p> <p><b>--log-level=</b></p>
<p>Set log level. See <i>systemd.log_level</i> above.</p>
<p><b>--log-location</b></p>
<p>Include code location in log messages. See <i>systemd.log_location</i> above.</p><p>Added in version 244.</p> <p><b>--log-target=</b></p>
<p>Set log target. See <i>systemd.log_target</i> above.</p>
<p><b>--log-time=</b></p>
<p>Prefix console messages with timestamp. See <i>systemd.log_time</i> above.</p><p>Added in version 246.</p> <p><b>--machine-id=</b></p>
<p>Override the machine-id set on the hard drive. See <i>systemd.machine_id=</i> above.</p><p>Added in version 229.</p> <p><b>--service-watchdogs</b></p>
<p>Globally enable/disable all service watchdog timeouts and emergency actions. See <i>systemd.service_watchdogs</i> above.</p><p>Added in version 237.</p> <p><b>--default-standard-output=</b>, <b>--default-standard-error=</b></p>
<p>Sets the default output or error output for all services and sockets, respectively. See <i>systemd.default_standard_output=</i> and <i>systemd.default_standard_error=</i> above.</p> <h2>SYSTEM CLOCK EPOCH</h2>
<p>When <b>systemd</b> is started or restarted, it may set the system clock to the &quot;epoch&quot;. This mechanism is used to ensure that the system clock remains somewhat reasonably initialized and roughly monotonic across reboots, in case no battery-backed local RTC is available or it does not work correctly.</p>
<p>The epoch is the lowest date above which the system clock time is assumed to be set correctly. When initializing, the local clock is <i>advanced</i> to the epoch if it was set to a lower value. As a special case, if the local clock is sufficiently far in the future (by default 15 years, but this can be configured at build time), the hardware clock is assumed to be broken, and the system clock is <i>rewound</i> to the epoch.</p>
<p>The epoch is set to the highest of: the build time of systemd, the modification time (&quot;mtime&quot;) of /usr/lib/clock-epoch, and the modification time of /var/lib/systemd/timesync/clock.</p> <h2>FILES</h2>
<p>/run/systemd/notify</p>
<p>Daemon status notification socket. This is an <b>AF_UNIX</b> datagram socket and is used to implement the daemon notification logic as implemented by <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3).</p>
<p>/run/systemd/private</p>
<p>Used internally as communication channel between <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1) and the systemd process. This is an <b>AF_UNIX</b> stream socket. This interface is private to systemd and should not be used in external projects.</p>
<p>/usr/lib/clock-epoch</p>
<p>The modification time (&quot;mtime&quot;) of this file is used for the time epoch, see previous section.</p><p>Added in version 247.</p> <p>/var/lib/systemd/timesync/clock</p>
<p>The modification time (&quot;mtime&quot;) of this file is updated by <b>systemd-timesyncd.service</b>(8). If present, the modification time of file is used for the epoch, see previous section.</p><p>Added in version 257.</p> <h2>HISTORY</h2>
<p>systemd 252</p>
<p>Kernel command-line arguments <i>systemd.unified_cgroup_hierarchy</i> and <i>systemd.legacy_systemd_cgroup_controller</i> were deprecated. Please switch to the unified cgroup hierarchy.</p> <h2>SEE ALSO</h2>
<p>The <b>systemd Homepage</b>[9], <b>systemd-system.conf</b>(5), <b>locale.conf</b>(5), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1), <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1), <b><a href="/docs/linux/man/1-systemd-notify/">systemd-notify</a></b>(1), <b><a href="/docs/linux/man/7-daemon/">daemon</a></b>(7), <b><a href="/docs/linux/man/3-sd-daemon/">sd-daemon</a></b>(3), <b>org.freedesktop.systemd1</b>(5), <b>systemd.unit</b>(5), <b>systemd.special</b>(7), <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1), <b><a href="/docs/linux/man/7-kernel-command-line/">kernel-command-line</a></b>(7), <b><a href="/docs/linux/man/7-bootup/">bootup</a></b>(7), <b>systemd.directives</b>(7), <b>org.freedesktop.systemd1</b>(5)</p>
<p>For more information about the concepts and ideas behind systemd, please refer to the <b>Original Design Document</b>[10].</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Interface Portability and Stability Promise</dd>
</dl>
<p>https://systemd.io/PORTABILITY_AND_STABILITY/</p>
<dl> 
<dt> 2.</dt> 
<dd>Container Interface</dd>
</dl>
<p>https://systemd.io/CONTAINER_INTERFACE</p>
<dl> 
<dt> 3.</dt> 
<dd>initrd Interface</dd>
</dl>
<p>https://systemd.io/INITRD_INTERFACE/</p>
<dl> 
<dt> 4.</dt> 
<dd>Control Groups v2</dd>
</dl>
<p>https://docs.kernel.org/admin-guide/cgroup-v2.html</p>
<dl> 
<dt> 5.</dt> 
<dd>XDG Base Directory specification</dd>
</dl>
<p>https://standards.freedesktop.org/basedir-spec/basedir-spec-latest.html</p>
<dl> 
<dt> 6.</dt> 
<dd>It is recommended for other tools to set and check <i>$SUDO_UID</i> as appropriate, treating it is a common interface.</dd> 
<dt> 7.</dt> 
<dd>Known Environment Variables</dd>
</dl>
<p>https://systemd.io/ENVIRONMENT</p>
<dl> 
<dt> 8.</dt> 
<dd>System and Service Credentials</dd>
</dl>
<p>https://systemd.io/CREDENTIALS</p>
<dl> 
<dt> 9.</dt> 
<dd>systemd Homepage</dd>
</dl>
<p>https://systemd.io/</p>
<dl> 
<dt>10.</dt> 
<dd>Original Design Document</dd>
</dl>
<p>https://0pointer.de/blog/projects/systemd.html</p>
