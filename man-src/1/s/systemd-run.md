---

title: "systemd-run(1)"
name: "systemd-run"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-run/"
description: "systemd-run – Run programs in transient scope units, service units, or path-, socket-, or timer-triggered service units"
---

<p>systemd-run – Run programs in transient scope units, service units, or path-, socket-, or timer-triggered service units</p> <h2>SYNOPSIS</h2>
<p>systemd-run [OPTIONS...] COMMAND [ARGS...]</p><p>systemd-run [OPTIONS...] [PATH OPTIONS...] {COMMAND [ARGS...]}</p><p>systemd-run [OPTIONS...] [SOCKET OPTIONS...] {COMMAND [ARGS...]}</p><p>systemd-run [OPTIONS...] [TIMER OPTIONS...] {COMMAND [ARGS...]}</p><h2>DESCRIPTION</h2>
<p><b>systemd-run</b> may be used to create and start a transient .service or .scope unit and run the specified <i>COMMAND</i> in it. It may also be used to create and start a transient .path, .socket, or .timer unit, that activates a .service unit when elapsing.</p>
<p>If a command is run as transient service unit, it will be started and managed by the service manager like any other service, and thus shows up in the output of <b>systemctl list-units</b> like any other unit. It will run in a clean and detached execution environment, with the service manager as its parent process. In this mode, <b>systemd-run</b> will start the service asynchronously in the background and return after the command has begun execution (unless <b>--no-block</b>, <b>--wait</b>, <b>--pipe</b>, or <b>--pty</b> are specified, see below).</p>
<p>If a command is run as transient scope unit, it will be executed by <b>systemd-run</b> itself as parent process and will thus inherit the execution environment of the caller. However, the processes of the command are managed by the service manager similarly to normal services, and will show up in the output of <b>systemctl list-units</b>. Execution in this case is synchronous, and will return only when the command finishes. This mode is enabled via the <b>--scope</b> switch (see below).</p>
<p>If a command is run with path, socket, or timer options such as <b>--on-calendar=</b> (see below), a transient path, socket, or timer unit is created alongside the service unit for the specified command. Only the transient path, socket, or timer unit is started immediately, the transient service unit will be triggered by the path, socket, or timer unit. If the <b>--unit=</b> option is specified, the <i>COMMAND</i> may be omitted. In this case, <b>systemd-run</b> creates only a .path, .socket, or .timer unit that triggers the specified unit.</p>
<p>By default, services created with <b>systemd-run</b> default to the <b>simple</b> type, see the description of <i>Type=</i> in <b>systemd.service</b>(5) for details. Note that when this type is used, the service manager (and thus the <b>systemd-run</b> command) considers service start-up successful as soon as the <b>fork()</b> for the main service process succeeded, i.e. before the <b>execve()</b> is invoked, and thus even if the specified command cannot be started. Consider using the <b>exec</b> service type (i.e. <b>--property=Type=exec</b>) to ensure that <b>systemd-run</b> returns successfully only if the specified command line has been successfully started.</p>
<p>After <b>systemd-run</b> passes the command to the service manager, the manager performs variable expansion. This means that dollar characters (&quot;$&quot;) which should not be expanded need to be escaped as &quot;$$&quot;. Expansion can also be disabled using <i>--expand-environment=no</i>.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--scope</b></p>
<p>Create a transient .scope unit instead of the default transient .service unit (see above).</p><p>Added in version 206.</p> <p><b>--unit=</b>, <b>-u</b></p>
<p>Use this unit name instead of an automatically generated one.</p><p>Added in version 206.</p> <p><b>--property=</b>, <b>-p</b></p>
<p>Sets a property on the scope or service unit that is created. This option takes an assignment in the same format as <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1)'s <b>set-property</b> command.</p><p>Added in version 211.</p> <p><b>--description=</b></p>
<p>Provide a description for the service, scope, path, socket, or timer unit. If not specified, the command itself will be used as a description. See <i>Description=</i> in <b>systemd.unit</b>(5).</p><p>Added in version 206.</p> <p><b>--slice=</b></p>
<p>Make the new .service or .scope unit part of the specified slice, instead of system.slice (when running in <b>--system</b> mode) or the root slice (when running in <b>--user</b> mode).</p><p>Added in version 206.</p> <p><b>--slice-inherit</b></p>
<p>Make the new .service or .scope unit part of the slice the <b>systemd-run</b> itself has been invoked in. This option may be combined with <b>--slice=</b>, in which case the slice specified via <b>--slice=</b> is placed within the slice the <b>systemd-run</b> command is invoked in.</p><p>Example: consider <b>systemd-run</b> being invoked in the slice foo.slice, and the <b>--slice=</b> argument is bar. The unit will then be placed under foo-bar.slice.</p>
<p>Added in version 246.</p> <p><b>--expand-environment=</b><b></b><i>BOOL</i></p>
<p>Expand environment variables in command arguments. If enabled (the default), environment variables specified as &quot;${<i>VARIABLE</i>}&quot; will be expanded in the same way as in commands specified via <i>ExecStart=</i> in units. With <i>--scope</i>, this expansion is performed by <b>systemd-run</b> itself, and in other cases by the service manager that spawns the command. Note that this is similar to, but not the same as variable expansion in <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1) and other shells.</p><p>See <b>systemd.service</b>(5) for a description of variable expansion. Disabling variable expansion is useful if the specified command includes or may include a &quot;$&quot; sign.</p>
<p>Added in version 254.</p> <p><b>-r</b>, <b>--remain-after-exit</b></p>
<p>After the service process has terminated, keep the service around until it is explicitly stopped. This is useful to collect runtime information about the service after it finished running. Also see <i>RemainAfterExit=</i> in <b>systemd.service</b>(5). This option may not be combined with <b>--wait</b>, <b>--scope</b>, <b>--pty</b>, <b>--pty-late</b>, or <b>--pipe</b>.</p><p>Added in version 207.</p> <p><b>--send-sighup</b></p>
<p>When terminating the scope or service unit, send a SIGHUP immediately after SIGTERM. This is useful to indicate to shells and shell-like processes that the connection has been severed. Also see <i>SendSIGHUP=</i> in <b>systemd.kill</b>(5).</p><p>Added in version 207.</p> <p><b>--service-type=</b></p>
<p>Sets the service type. Also see <i>Type=</i> in <b>systemd.service</b>(5). This option has no effect in conjunction with <b>--scope</b>. Defaults to <b>simple</b>.</p><p>Added in version 211.</p> <p><b>--uid=</b>, <b>--gid=</b></p>
<p>Runs the service process under the specified UNIX user and group. Also see <i>User=</i> and <i>Group=</i> in <b>systemd.exec</b>(5).</p><p>Added in version 211.</p> <p><b>--nice=</b></p>
<p>Runs the service process with the specified nice level. Also see <i>Nice=</i> in <b>systemd.exec</b>(5).</p><p>Added in version 211.</p> <p><b>--working-directory=</b></p>
<p>Runs the service process with the specified working directory. Also see <i>WorkingDirectory=</i> in <b>systemd.exec</b>(5).</p><p>Added in version 240.</p> <p><b>--same-dir</b>, <b>-d</b></p>
<p>Similar to <b>--working-directory=</b>, but uses the current working directory of the caller for the service to execute.</p><p>Added in version 240.</p> <p><b>--root-directory=</b></p>
<p>Runs the service process with the specified root directory. Also see <i>RootDirectory=</i> in <b>systemd.exec</b>(5).</p><p>Note that the path is looked up inside the file system namespace that systemd-run is running in, which might be different that the file system namespace the manager process is running in. Use the <i>RootDirectory=</i> property directly if you want the path to be looked up in the manager process's file system namespace.</p>
<p>Added in version 259.</p> <p><b>--same-root-dir</b>, <b>-R</b></p>
<p>Similar to <b>--root-directory=</b>, but uses the root directory of the systemd-run process as the root directory to execute the service in.</p><p>Added in version 259.</p> <p><b>-E </b><b></b><i>NAME</i><b>[=</b><b></b><i>VALUE</i><b>]</b>, <b>--setenv=</b><b></b><i>NAME</i><b>[=</b><b></b><i>VALUE</i><b>]</b></p>
<p>Runs the service process with the specified environment variable set. This parameter may be used more than once to set multiple variables. When &quot;=&quot; and <i>VALUE</i> are omitted, the value of the variable with the same name in the program environment will be used.</p><p>Also see <i>Environment=</i> in <b>systemd.exec</b>(5).</p>
<p>Added in version 211.</p> <p><b>--pty</b>, <b>-t</b></p>
<p>When invoking the command, the transient service connects its standard input, output and error to the terminal <b>systemd-run</b> is invoked on, via a pseudo TTY device. This allows running programs that expect interactive user input/output as services, such as interactive command shells.</p><p>This option will result in <b>systemd-run</b> synchronously waiting for the transient service to terminate, similar to specifying <b>--wait</b>. If specified along with <b>--wait</b>, <b>systemd-run</b> will not exit when manually disconnecting from the pseudo TTY device.</p>
<p>Note that <b><a href="/docs/linux/man/1-machinectl/">machinectl</a></b>(1)'s <b>shell</b> command is usually a better alternative for requesting a new, interactive login session on the local host or a local container.</p>
<p>See below for details on how this switch combines with <b>--pipe</b>.</p>
<p>Added in version 219.</p> <p><b>--pty-late</b>, <b>-T</b></p>
<p>Much like <b>--pty</b>, but the PTY communication only begins once the unit start is complete. This effectively means PTY input during <i>ExecStartPre=</i> of a service is not available while using <b>--pty-late</b>, while it is available using <b>--pty</b>, for most service types. However, if this option is used, access to the invoking TTY is available for password queries (see <b>--no-ask-password</b> below) during unit start-up.</p><p>Added in version 258.</p> <p><b>--pipe</b>, <b>-P</b></p>
<p>If specified, standard input, output, and error of the transient service are inherited from the <b>systemd-run</b> command itself. This allows <b>systemd-run</b> to be used within shell pipelines.</p><p>Note that this mode is not suitable for interactive command shells and similar, as the service process will not become a TTY controller when invoked on a terminal. Use <b>--pty</b> instead in that case.</p>
<p>When both <b>--pipe</b> and <b>--pty</b> are used in combination the more appropriate option is automatically determined and used. Specifically, when invoked with standard input, output and error connected to a TTY <b>--pty</b> is used, and otherwise <b>--pipe</b>.</p>
<p>This option will result in <b>systemd-run</b> synchronously waiting for the transient service to terminate, similar to specifying <b>--wait</b>.</p>
<p>When this option is used the original file descriptors <b>systemd-run</b> receives are passed to the service processes as-is. If the service runs with different privileges than <b>systemd-run</b>, this means the service might not be able to reopen the passed file descriptors, due to normal file descriptor access restrictions. If the invoked process is a shell script that uses the <b>echo &quot;hello&quot; &gt;/dev/stderr</b> construct for writing messages to stderr, this might cause problems, as this only works if stderr can be reopened. To mitigate this use the construct <b>echo &quot;hello&quot; &gt;&amp;2</b> instead, which is mostly equivalent and avoids this pitfall.</p>
<p>Added in version 235.</p> <p><b>--shell</b>, <b>-S</b></p>
<p>A shortcut for &quot;--pty --same-dir --wait --collect --service-type=exec $SHELL&quot;, i.e. requests an interactive shell in the current working directory, running in service context, accessible with a single switch.</p><p>Added in version 240.</p> <p><b>--quiet</b>, <b>-q</b></p>
<p>Suppresses additional informational output while running. This is particularly useful in combination with <b>--pty</b> when it will suppress the initial message explaining how to terminate the TTY connection.</p><p>Added in version 219.</p> <p><b>-v</b>, <b>--verbose</b></p>
<p>Display unit log output while running.</p><p>Added in version 258.</p> <p><b>--output=</b></p>
<p>Controls the formatting of verbose unit log output, see <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1) for possible values.</p><p>Added in version 261.</p> <p><b>--on-active=</b>, <b>--on-boot=</b>, <b>--on-startup=</b>, <b>--on-unit-active=</b>, <b>--on-unit-inactive=</b></p>
<p>Defines a monotonic timer relative to different starting points for starting the specified command. See <i>OnActiveSec=</i>, <i>OnBootSec=</i>, <i>OnStartupSec=</i>, <i>OnUnitActiveSec=</i> and <i>OnUnitInactiveSec=</i> in <b>systemd.timer</b>(5) for details. These options are shortcuts for <b>--timer-property=</b> with the relevant properties. These options may not be combined with <b>--scope</b> or <b>--pty</b>.</p><p>Added in version 218.</p> <p><b>--on-calendar=</b></p>
<p>Defines a calendar timer for starting the specified command. See <i>OnCalendar=</i> in <b>systemd.timer</b>(5). This option is a shortcut for <b>--timer-property=OnCalendar=</b>. This option may not be combined with <b>--scope</b> or <b>--pty</b>.</p><p>Added in version 218.</p> <p><b>--on-clock-change</b>, <b>--on-timezone-change</b></p>
<p>Defines a trigger based on system clock jumps or timezone changes for starting the specified command. See <i>OnClockChange=</i> and <i>OnTimezoneChange=</i> in <b>systemd.timer</b>(5). These options are shortcuts for <b>--timer-property=OnClockChange=yes</b> and <b>--timer-property=OnTimezoneChange=yes</b>. These options may not be combined with <b>--scope</b> or <b>--pty</b>.</p><p>Added in version 242.</p> <p><b>--path-property=</b>, <b>--socket-property=</b>, <b>--timer-property=</b></p>
<p>Sets a property on the path, socket, or timer unit that is created. This option is similar to <b>--property=</b>, but applies to the transient path, socket, or timer unit rather than the transient service unit created. This option takes an assignment in the same format as <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1)'s <b>set-property</b> command. These options may not be combined with <b>--scope</b> or <b>--pty</b>.</p><p>Added in version 218.</p> <p><b>--no-block</b></p>
<p>Do not synchronously wait for the unit start operation to finish. If this option is not specified, the start request for the transient unit will be verified, enqueued and <b>systemd-run</b> will wait until the unit's start-up is completed. By passing this argument, it is only verified and enqueued. This option may not be combined with <b>--wait</b> or <b>--scope</b>.</p><p>Added in version 220.</p> <p><b>--wait</b></p>
<p>Synchronously wait for the transient service to terminate. If this option is specified, the start request for the transient unit is verified, enqueued, and waited for. Subsequently the invoked unit is monitored, and it is waited until it is deactivated again (most likely because the specified command completed). On exit, terse information about the unit's runtime is shown, including total runtime (as well as CPU, memory, IO, and IP accounting data, if the corresponding cgroup accounting settings are enabled) and the exit code and status of the main process. This output may be suppressed with <b>--quiet</b>. This option may not be combined with <b>--no-block</b>, <b>--remain-after-exit</b>, <b>--scope</b> or the various path, socket, or timer options.</p><p>Added in version 232.</p> <p><b>-G</b>, <b>--collect</b></p>
<p>Unload the transient unit after it completed, even if it failed. Normally, without this option, all units that ran and failed are kept in memory until the user explicitly resets their failure state with <b>systemctl reset-failed</b> or an equivalent command. On the other hand, units that ran successfully are unloaded immediately. If this option is turned on the &quot;garbage collection&quot; of units is more aggressive, and unloads units regardless of whether they exited successfully or failed. This option is a shortcut for <b>--property=CollectMode=inactive-or-failed</b>, see the explanation for <i>CollectMode=</i> in <b>systemd.unit</b>(5) for further information.</p><p>Added in version 236.</p> <p><b>--job-mode=</b><b></b><i>MODE</i></p>
<p>When queuing a new job, this option controls how to deal with already queued jobs.</p><p>The option takes the same mode values as <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1)'s <b>--job-mode=</b> option. The default job mode is &quot;fail&quot;.</p>
<p>Running <b>--job-mode=help</b> shows a list of available job modes.</p>
<p>Added in version 258.</p> <p><b>--ignore-failure</b></p>
<p>By default, if the specified command fails the invoked unit will be marked failed (though possibly still unloaded, see <b>--collect=</b>, above), and this is reported in the logs. If this switch is specified this is suppressed and any non-success exit status/code of the command is treated as success. This option is not supported in <b>--scope</b> mode.</p><p>Added in version 256.</p> <p><b>--background=</b><b></b><i>COLOR</i></p>
<p>Change the terminal background color to the specified ANSI color as long as the session lasts. The color specified should be an ANSI X3.64 SGR background color, i.e. strings such as &quot;40&quot;, &quot;41&quot;, ..., &quot;47&quot;, &quot;48;2;...&quot;, &quot;48;5;...&quot;. See <b>ANSI Escape Code (Wikipedia)</b>[1] for details.</p><p>Added in version 256.</p> <p><b>--user</b></p>
<p>Talk to the service manager of the calling user, rather than the service manager of the system.</p>
<p><b>--system</b></p>
<p>Talk to the service manager of the system. This is the implied default.</p>
<p><b>-H</b>, <b>--host=</b></p>
<p>Execute the operation remotely. Specify a hostname, or a username and hostname separated by &quot;@&quot;, to connect to. The hostname may optionally be suffixed by a port ssh is listening on, separated by &quot;:&quot;, and then a container name, separated by &quot;/&quot;, which connects directly to a specific container on the specified host. This will use SSH to talk to the remote machine manager instance. Container names may be enumerated with <b>machinectl -H </b><b></b><i>HOST</i>. Put IPv6 addresses in brackets.</p>
<p><b>-M</b>, <b>--machine=</b></p>
<p>Execute operation on a local container. Specify a container name to connect to, optionally prefixed by a user name to connect as and a separating &quot;@&quot; character. If the special string &quot;.host&quot; is used in place of the container name, a connection to the local system is made (which is useful to connect to a specific user's user bus: &quot;--user --machine=lennart@.host&quot;). If the &quot;@&quot; syntax is not used, the connection is made as root user. If the &quot;@&quot; syntax is used either the left hand side or the right hand side may be omitted (but not both) in which case the local user name and &quot;.host&quot; are implied.</p>
<p><b>-C</b>, <b>--capsule=</b></p>
<p>Execute operation on a capsule. Specify a capsule name to connect to. See <b>capsule@.service</b>(5) for details about capsules.</p><p>Added in version 256.</p> <p><b>--no-ask-password</b></p>
<p>Do not query the user for authentication for privileged operations.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p>
<p><b>--json=</b><b></b><i>MODE</i></p>
<p>Shows output formatted as JSON. Expects one of &quot;short&quot; (for the shortest possible output without any redundant whitespace or line breaks), &quot;pretty&quot; (for a pretty version of the same, with indentation and line breaks) or &quot;off&quot; (to turn off JSON output, the default).</p>
<p><b>--no-pager</b></p>
<p>Do not pipe output into a pager. This currently only applies to <b>--help</b>. (The pager is not started during normal operation.)</p><p>Added in version 258.</p> <p><b>--json=</b> may not be combined with <b>--scope</b>, <b>--pty</b>, <b>--pty-late</b>, <b>--pipe</b>, <b>--verbose</b>, or path, socket, or timer options.</p>
<p>All command line arguments after the first non-option argument become part of the command line of the launched process.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned. If <b>systemd-run</b> failed to start the service, a non-zero return value will be returned. If <b>systemd-run</b> waits for the service to terminate, the return value will be propagated from the service. 0 will be returned on success, including all the cases where systemd considers a service to have exited cleanly, see the discussion of <i>SuccessExitStatus=</i> in <b>systemd.service</b>(5).</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Logging environment variables provided by systemd to services</b></p>
 <pre># systemd-run env
Running as unit: run-19945.service
# journalctl -u run-19945.service
Sep 08 07:37:21 bupkis systemd[1]: Starting /usr/bin/env...
Sep 08 07:37:21 bupkis systemd[1]: Started /usr/bin/env.
Sep 08 07:37:21 bupkis env[19948]: PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin
Sep 08 07:37:21 bupkis env[19948]: LANG=en_US.UTF-8
Sep 08 07:37:21 bupkis env[19948]: BOOT_IMAGE=/vmlinuz-3.11.0-0.rc5.git6.2.fc20.x86_64</pre> <p><b>Example 2. Limiting resources available to a command</b></p>
 <pre># systemd-run -p IOWeight=10 updatedb</pre> <p>This command invokes the <b><a href="/docs/linux/man/8-updatedb/">updatedb</a></b>(8) tool, but lowers the block I/O weight for it to 10. See <b>systemd.resource-control</b>(5) for more information on the <i>IOWeight=</i> property.</p>
<p><b>Example 3. Running commands at a specified time</b></p>
<p>The following command will touch a file after 30 seconds.</p>
 <pre># date; systemd-run --on-active=30 --timer-property=AccuracySec=100ms /bin/touch /tmp/foo
Mon Dec  8 20:44:24 KST 2014
Running as unit: run-71.timer
Will run service as unit: run-71.service
# journalctl -b -u run-71.timer
-- Journal begins at Fri 2014-12-05 19:09:21 KST, ends at Mon 2014-12-08 20:44:54 KST. --
Dec 08 20:44:38 container systemd[1]: Starting /bin/touch /tmp/foo.
Dec 08 20:44:38 container systemd[1]: Started /bin/touch /tmp/foo.
# journalctl -b -u run-71.service
-- Journal begins at Fri 2014-12-05 19:09:21 KST, ends at Mon 2014-12-08 20:44:54 KST. --
Dec 08 20:44:48 container systemd[1]: Starting /bin/touch /tmp/foo...
Dec 08 20:44:48 container systemd[1]: Started /bin/touch /tmp/foo.</pre> <p><b>Example 4. Allowing access to the tty</b></p>
<p>The following command invokes <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1) as a service passing its standard input, output and error to the calling TTY.</p>
 <pre># systemd-run -t --send-sighup bash</pre> <p><b>Example 5. Start screen as a user service</b></p>
 <pre>$ systemd-run --scope --user screen
Running scope as unit run-r14b0047ab6df45bfb45e7786cc839e76.scope.
$ screen -ls
There is a screen on:
        492..laptop     (Detached)
1 Socket in /var/run/screen/S-fatima.</pre> <p>This starts the <b>screen</b> process as a child of the <b>systemd --user</b> process that was started by user@.service, in a scope unit. A <b>systemd.scope</b>(5) unit is used instead of a <b>systemd.service</b>(5) unit, because <b>screen</b> will exit when detaching from the terminal, and a service unit would be terminated. Running <b>screen</b> as a user unit has the advantage that it is not part of the session scope. If <i>KillUserProcesses=yes</i> is configured in <b>logind.conf</b>(5) (defaults to &quot;no&quot;), the session scope will be terminated when the user logs out of that session.</p>
<p>The user@.service is started automatically when the user first logs in, and stays around as long as at least one login session is open. After the user logs out of the last session, user@.service and all services underneath it are terminated. This behavior is the default, when &quot;lingering&quot; is not enabled for that user. Enabling lingering means that user@.service is started automatically during boot, even if the user is not logged in, and that the service is not terminated when the user logs out.</p>
<p>Enabling lingering allows the user to run processes without being logged in, for example to allow <b>screen</b> to persist after the user logs out, even if the session scope is terminated. In the default configuration, users can enable lingering for themselves:</p>
 <pre>$ loginctl enable-linger</pre> <p><b>Example 6. Variable expansion by the manager</b></p>
 <pre>$ systemd-run -t echo &quot;&lt;${INVOCATION_ID}&gt;&quot; '&lt;${INVOCATION_ID}&gt;'
      &lt;&gt; &lt;5d0149bfa2c34b79bccb13074001eb20&gt;</pre> <p>The first argument is expanded by the shell (double quotes), but the second one is not expanded by the shell (single quotes). <b><a href="/docs/linux/man/1-echo/">echo</a></b>(1) is called with [&quot;/usr/bin/echo&quot;, &quot;&lt;&gt;&quot;, &quot;&lt;${INVOCATION_ID}&gt;&quot;] as the argument array, and then <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) generates <i>${INVOCATION_ID}</i> and substitutes it in the command-line. This substitution could not be done on the client side, because the target ID that will be set for the service is not known before the call is made.</p>
<p><b>Example 7. Variable expansion and output redirection using a shell</b></p>
<p>Variable expansion by <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) can be disabled with <i>--expand-environment=no</i>.</p>
<p>Disabling variable expansion can be useful if the command to execute contains dollar characters and escaping them would be inconvenient. For example, when a shell is used:</p>
 <pre>$ systemd-run --expand-environment=no -t bash \
      -c 'echo $SHELL $$ &gt;/dev/stdout'
/bin/bash 12345</pre> <p>The last argument is passed verbatim to the <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1) shell which is started by the service unit. The shell expands &quot;$SHELL&quot; to the path of the shell, and &quot;$$&quot; to its process number, and then those strings are passed to the <b>echo</b> built-in and printed to standard output (which, in this case, is connected to the calling terminal).</p>
<p><b>Example 8. Return value</b></p>
 <pre>$ systemd-run --user --wait true
$ systemd-run --user --wait -p SuccessExitStatus=11 bash -c 'exit 11'
$ systemd-run --user --wait -p SuccessExitStatus=SIGUSR1 --expand-environment=no \
      bash -c 'kill -SIGUSR1 $$'</pre> <p>Those three invocations will succeed, i.e. terminate with an exit code of 0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1), <b>systemd.unit</b>(5), <b>systemd.service</b>(5), <b>systemd.scope</b>(5), <b>systemd.slice</b>(5), <b>systemd.exec</b>(5), <b>systemd.resource-control</b>(5), <b>systemd.timer</b>(5), <b><a href="/docs/linux/man/1-systemd-mount/">systemd-mount</a></b>(1), <b><a href="/docs/linux/man/1-machinectl/">machinectl</a></b>(1), <b><a href="/docs/linux/man/1-run0/">run0</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>ANSI Escape Code (Wikipedia)</dd>
</dl>
<p>https://en.wikipedia.org/wiki/ANSI_escape_code#SGR_(Select_Graphic_Rendition)_parameters</p>
