---

title: "systemd-notify(1)"
name: "systemd-notify"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-notify/"
description: "systemd-notify – Notify service manager about start-up completion and other daemon status changes"
---

<p>systemd-notify – Notify service manager about start-up completion and other daemon status changes</p> <h2>SYNOPSIS</h2>
<p>systemd-notify [OPTIONS...] [VARIABLE=VALUE...]</p><p>systemd-notify --exec [OPTIONS...] [VARIABLE=VALUE...] ; -- {CMDLINE...}</p><p>systemd-notify --fork [OPTIONS...] -- {CMDLINE...}</p><h2>DESCRIPTION</h2>
<p><b>systemd-notify</b> may be called by service scripts to notify the invoking service manager about status changes. It can be used to send arbitrary information, encoded in an environment-block-like list of strings. Most importantly, it can be used for start-up completion notification.</p>
<p>This is mostly just a wrapper around <b>sd_notify()</b> and makes this functionality available to shell scripts. For details see <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3).</p>
<p>The command line may carry a list of environment variables to send as part of the status update.</p>
<p>Note that systemd will refuse reception of status updates from this command unless <i>NotifyAccess=</i> is appropriately set for the service unit this command is called from. See <b>systemd.service</b>(5) for details.</p>
<p>Note that <b>sd_notify()</b> notifications may be attributed to units correctly only if either the sending process is still around at the time the service manager processes the message, or if the sending process is explicitly runtime-tracked by the service manager. The latter is the case if the service manager originally forked off the process, i.e. on all processes that match <i>NotifyAccess=</i><b>main</b> or <i>NotifyAccess=</i><b>exec</b>. Conversely, if an auxiliary process of the unit sends an <b>sd_notify()</b> message and immediately exits, the service manager might not be able to properly attribute the message to the unit, and thus will ignore it, even if <i>NotifyAccess=</i><b>all</b> is set for it. To address this <b>systemd-notify</b> will wait until the notification message has been processed by the service manager. When <b>--no-block</b> is used, this synchronization for reception of notifications is disabled, and hence the aforementioned race may occur if the invoking process is not the service manager or spawned by the service manager.</p>
<p><b>systemd-notify</b> will first attempt to invoke <b>sd_notify()</b> pretending to have the PID of the parent process of <b>systemd-notify</b> (i.e. the invoking process). This will only succeed when invoked with sufficient privileges. On failure, it will then fall back to invoking it under its own PID. This behaviour is useful in order that when the tool is invoked from a shell script the shell process — and not the <b>systemd-notify</b> process — appears as sender of the message, which in turn is helpful if the shell process is the main process of a service, due to the limitations of <i>NotifyAccess=</i><b>all</b>. Use the <b>--pid=</b> switch to tweak this behaviour.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--ready</b></p>
<p>Inform the invoking service manager about service start-up or configuration reload completion. This is equivalent to <b>systemd-notify READY=1</b>. For details about the semantics of this option see <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3).</p>
<p><b>--reloading</b></p>
<p>Inform the invoking service manager about the beginning of a configuration reload cycle. This is equivalent to <b>systemd-notify RELOADING=1</b> (but implicitly also sets a <i>MONOTONIC_USEC=</i> field as required for <i>Type=notify-reload</i> services, see <b>systemd.service</b>(5) for details). For details about the semantics of this option see <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3).</p><p>Added in version 253.</p> <p><b>--stopping</b></p>
<p>Inform the invoking service manager about the beginning of the shutdown phase of the service. This is equivalent to <b>systemd-notify STOPPING=1</b>. For details about the semantics of this option see <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3).</p><p>Added in version 253.</p> <p><b>--pid=</b></p>
<p>Inform the service manager about the main PID of the service. Takes a PID as argument. If the argument is specified as &quot;auto&quot; or omitted, the PID of the process that invoked <b>systemd-notify</b> is used, except if that's the service manager. If the argument is specified as &quot;self&quot;, the PID of the <b>systemd-notify</b> command itself is used, and if &quot;parent&quot; is specified the calling process' PID is used — even if it is the service manager. <b>--pid=auto</b> is equivalent to <b>systemd-notify --pid=$PID</b>. For details about the semantics of this option see <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3).</p><p><b>systemd-notify</b> will first attempt to invoke <b>sd_notify()</b> pretending to have the PID specified with <b>--pid=</b>. This will only succeed when invoked with sufficient privileges. On failure, it will then fall back to invoking it under its own PID. Effectively, this means that a privileged invocation of <b>systemd-notify --pid=</b> may circumvent <i>NotifyAccess=main</i> or <i>NotifyAccess=exec</i> restrictions enforced for a service.</p>
<p>If this switch is used in an unprivileged <b>systemd-notify</b> invocation from a process that shall become the new main process of a service — and which is not the process forked off by the service manager (or the current main process) —, then it is essential to set <i>NotifyAccess=all</i> in the service unit file, or otherwise the notification will be ignored for security reasons. See <b>systemd.service</b>(5) for details.</p> <p><b>--uid=</b><b></b><i>USER</i></p>
<p>Set the user ID to send the notification from. Takes a UNIX user name or numeric UID. When specified the notification message will be sent with the specified UID as sender, in place of the user the command was invoked as. This option requires sufficient privileges in order to be able manipulate the user identity of the process.</p><p>Added in version 237.</p> <p><b>--status=</b></p>
<p>Send a free-form human-readable status string for the daemon to the service manager. This option takes the status string as argument. This is equivalent to <b>systemd-notify STATUS=...</b>. For details about the semantics of this option see <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3). This information is shown in <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1)'s <b>status</b> output, among other places.</p>
<p><b>--booted</b></p>
<p>Returns 0 if the system was booted up with systemd, non-zero otherwise. If this option is passed, no message is sent. This option is hence unrelated to the other options. For details about the semantics of this option, see <b><a href="/docs/linux/man/3-sd_booted/">sd_booted</a></b>(3). An alternate way to check for this state is to call <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1) with the <b>is-system-running</b> command. It will output &quot;offline&quot; if the system was not booted with systemd, though the return value has a different meaning.</p>
<p><b>--no-block</b></p>
<p>Do not synchronously wait for the requested operation to finish. Use of this option is only recommended when <b>systemd-notify</b> is spawned by the service manager, or when the invoking process is directly spawned by the service manager and has enough privileges to allow <b>systemd-notify</b> to send the notification on its behalf. Sending notifications with this option set is prone to race conditions in all other cases.</p><p>Added in version 246.</p> <p><b>--exec</b></p>
<p>If specified <b>systemd-notify</b> will execute another command line after it completed its operation, replacing its own process. If used, the list of assignments to include in the message sent must be followed by a &quot;;&quot; character (as separate argument), followed by the command line to execute. This permits &quot;chaining&quot; of commands, i.e. issuing one operation, followed immediately by another, without changing PIDs.</p><p>Note that many shells interpret &quot;;&quot; as their own separator for command lines, hence when <b>systemd-notify</b> is invoked from a shell the semicolon must usually be escaped as &quot;\;&quot;.</p>
<p>Added in version 254.</p> <p><b>--fd=</b></p>
<p>Send a file descriptor along with the notification message. This is useful when invoked in services that have the <i>FileDescriptorStoreMax=</i> setting enabled, see <b>systemd.service</b>(5) for details. The specified file descriptor must be passed to <b>systemd-notify</b> when invoked. This option may be used multiple times to pass multiple file descriptors in a single notification message.</p><p>To use this functionality from a <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1) shell, use an expression like the following:</p>
 <pre>systemd-notify --fd=4 --fd=5 4&lt;/some/file 5&lt;/some/other/file</pre> <p>Added in version 254.</p> <p><b>--fdname=</b></p>
<p>Set a name to assign to the file descriptors passed via <b>--fd=</b> (see above). This controls the &quot;FDNAME=&quot; field. This setting may only be specified once, and applies to all file descriptors passed. Invoke this tool multiple times in case multiple file descriptors with different file descriptor names shall be submitted.</p><p>Added in version 254.</p> <p><b>--fork</b></p>
<p>Instead of sending a notification message, fork off a command line and wait until a &quot;READY=1&quot; message is received from it. In other words: this makes <b>systemd-notify</b> the receiver of notification messages instead of the sender, swapping roles. This is useful to quickly fork off a process that implements the <b>sd_notify()</b> protocol from a shell script. The invoked command line will have standard input and standard output connected to /dev/null, but standard error will be inherited from the invoking process. The numeric process ID is written to standard output by <b>systemd-notify</b> (unless <b>--quiet</b> is specified), which may be used to later terminate the forked off process.</p><p>Note that processes forked off like this will likely remain running after <b>systemd-notify</b> already returned, which hence will result in them being reparented to the closest process reaper process, i.e. typically the per-user or system service manager.</p>
<p>Note that this option should not be used to invoke full services ad-hoc, use <b>systemd-run</b> for that.</p>
<p>Also note that when invoked with this switch <b>systemd-notify</b> will exit successfully under two distinction conditions:</p>

<p>1.<b>systemd-notify</b> received a &quot;READY=1&quot; notification from the child it just forked off.</p>

<p>2.The child process exited cleanly (with exit status zero) before sending &quot;READY=1&quot;.</p>
<p>Example use:</p>
 <pre># PID=$(systemd-notify --fork -- mycommand)
...
kill &quot;$PID&quot;
unset PID</pre> <p>Added in version 258.</p> <p><b>--quiet</b>, <b>-q</b></p>
<p>Turn off output of the numeric process ID when <b>--fork</b> is used.</p><p>Added in version 258.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>EXAMPLE</h2>
<p><b>Example 1. Start-up Notification and Status Updates</b></p>
<p>A simple shell daemon that sends start-up notifications after having set up its communication channel. During runtime it sends further status updates to the init system:</p>
 <pre>#!/bin/sh
mkfifo /tmp/waldo
systemd-notify --ready --status=&quot;Waiting for data...&quot;
while : ; do
        read -r a &lt; /tmp/waldo
        systemd-notify --status=&quot;Processing $a&quot;
        # Do something with $a ...
        systemd-notify --status=&quot;Waiting for data...&quot;
done</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1), <b>systemd.unit</b>(5), <b>systemd.service</b>(5), <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3), <b><a href="/docs/linux/man/3-sd_booted/">sd_booted</a></b>(3)</p>
