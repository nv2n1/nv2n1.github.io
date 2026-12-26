---
title: "start-stop-daemon(8)"
name: "start-stop-daemon"
section: "8"
letter: "s"
url: "/docs/linux/man/8-start-stop-daemon/"
description: "start-stop-daemon – start and stop system daemon programs"
---

<p>start-stop-daemon – start and stop system daemon programs</p> <h2>SYNOPSIS</h2>
<pre><code>start-stop-daemon [option...] command</code></pre><h2>DESCRIPTION</h2>
<p><b>start-stop-daemon</b> is used to control the creation and termination of system-level processes. Using one of the matching options, <b>start-stop-daemon</b> can be configured to find existing instances of a running process.</p>
<p><b>Note</b>: Unless <b>--pid</b> or <b>--pidfile</b> are specified, <b>start-stop-daemon</b> behaves similar to <b><a href="/docs/linux/man/1-killall/">killall</a></b>(1). <b>start-stop-daemon</b> will scan the process table looking for any processes which match the process name, parent pid, uid, and/or gid (if specified). Any matching process will prevent <b>--start</b> from starting the daemon. All matching processes will be sent the TERM signal (or the one specified via <b>--signal</b> or <b>--retry</b>) if <b>--stop</b> is specified. For daemons which have long-lived children which need to live through a <b>--stop</b>, you must specify a pidfile.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>-S</b>, <b>--start</b> [<b>--</b>] <i>arguments</i></dt> 
<dd>Check for the existence of a specified process. If such a process exists, <b>start-stop-daemon</b> does nothing, and exits with error status 1 (0 if <b>--oknodo</b> is specified). If such a process does not exist, it starts an instance, using either the executable specified by <b>--exec</b> or, if specified, by <b>--startas</b>. Any arguments given after <b>--</b> on the command line are passed unmodified to the program being started.</dd> 
<dt><b>-K</b>, <b>--stop</b></dt> 
<dd>Checks for the existence of a specified process. If such a process exists, <b>start-stop-daemon</b> sends it the signal specified by <b>--signal</b>, and exits with error status 0. If such a process does not exist, <b>start-stop-daemon</b> exits with error status 1 (0 if <b>--oknodo</b> is specified). If <b>--retry</b> is specified, then <b>start-stop-daemon</b> will check that the process(es) have terminated.</dd> 
<dt><b>-T</b>, <b>--status</b></dt> 
<dd>Check for the existence of a specified process, and returns an exit status code, according to the LSB Init Script Actions (since version 1.16.1).</dd> 
<dt><b>-H</b>, <b>--help</b></dt> 
<dd>Show usage information and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show the program version and exit.</dd>
</dl> <h2>OPTIONS</h2> <h3>Matching options</h3>
<dl> 
<dt><b>--pid</b> <i>pid</i></dt> 
<dd>Check for a process with the specified <i>pid</i> (since version 1.17.6). The <i>pid</i> must be a number greater than 0.</dd> 
<dt><b>--ppid</b> <i>ppid</i></dt> 
<dd>Check for a process with the specified parent pid <i>ppid</i> (since version 1.17.7). The <i>ppid</i> must be a number greater than 0.</dd> 
<dt><b>-p</b>, <b>--pidfile</b> <i>pidfile</i></dt> 
<dd>Check whether a process has created the file <i>pidfile</i>. <p><b>Note</b>: Using this matching option alone might cause unintended processes to be acted on, if the old process terminated without being able to remove the <i>pidfile</i>.</p> <p><b>Warning</b>: Using this match option with a world-writable pidfile or using it alone with a daemon that writes the pidfile as an unprivileged (non-root) user will be refused with an error (since version 1.19.3) as this is a security risk, because either any user can write to it, or if the daemon gets compromised, the contents of the pidfile cannot be trusted, and then a privileged runner (such as an init script executed as root) would end up acting on any system process. Using <i>/dev/null</i> is exempt from these checks.</p> </dd> 
<dt><b>-x</b>, <b>--exec</b> <i>executable</i></dt> 
<dd>Check for processes that are instances of this <i>executable</i>. The <i>executable</i> argument should be an absolute pathname. <p><b>Note</b>: This might not work as intended with interpreted scripts, as the executable will point to the interpreter. Take into account processes running from inside a chroot will also be matched, so other match restrictions might be needed.</p> </dd> 
<dt><b>-n</b>, <b>--name</b> <i>process-name</i></dt> 
<dd>Check for processes with the name <i>process-name</i>. The <i>process-name</i> is usually the process filename, but it could have been changed by the process itself. <p><b>Note</b>: On most systems this information is retrieved from the process comm name from the kernel, which tends to have a relatively short length limit (assuming more than 15 characters is non-portable).</p> </dd> 
<dt><b>-u</b>, <b>--user</b> <i>username</i>|<i>uid</i></dt> 
<dd>Check for processes owned by the user specified by <i>username</i> or <i>uid</i>. <p><b>Note</b>: Using this matching option alone will cause all processes matching the user to be acted on.</p> </dd>
</dl> <h3>Generic options</h3>
<dl> 
<dt><b>-g</b>, <b>--group</b> <i>group</i>|<i>gid</i></dt> 
<dd>Change to <i>group</i> or <i>gid</i> when starting the process.</dd> 
<dt><b>-s</b>, <b>--signal</b> <i>signal</i></dt> 
<dd>With <b>--stop</b>, specifies the signal to send to processes being stopped (default TERM).</dd> 
<dt><b>-R</b>, <b>--retry</b> <i>timeout</i>|<i>schedule</i></dt> 
<dd>With <b>--stop</b>, specifies that <b>start-stop-daemon</b> is to check whether the process(es) do finish. It will check repeatedly whether any matching processes are running, until none are. If the processes do not exit it will then take further action as determined by the schedule. <p>If <i>timeout</i> is specified instead of <i>schedule</i>, then the schedule <i>signal</i><b>/</b><i>timeout</i><b>/KILL/</b><i>timeout</i> is used, where <i>signal</i> is the signal specified with <b>--signal</b>.</p> <p><i>schedule</i> is a list of at least two items separated by slashes (<b>/</b>); each item may be <b>-</b><i>signal-number</i> or [<b>-</b>]<i>signal-name</i>, which means to send that signal, or <i>timeout</i>, which means to wait that many seconds for processes to exit, or <b>forever</b>, which means to repeat the rest of the schedule forever if necessary.</p> <p>If the end of the schedule is reached and <b>forever</b> is not specified, then <b>start-stop-daemon</b> exits with error status 2. If a schedule is specified, then any signal specified with <b>--signal</b> is ignored.</p> </dd> 
<dt><b>-a</b>, <b>--startas</b> <i>pathname</i></dt> 
<dd>With <b>--start</b>, start the process specified by <i>pathname</i>. If not specified, defaults to the argument given to <b>--exec</b>.</dd> 
<dt><b>-t</b>, <b>--test</b></dt> 
<dd>Print actions that would be taken and set appropriate return value, but take no action.</dd> 
<dt><b>-o</b>, <b>--oknodo</b></dt> 
<dd>Return exit status 0 instead of 1 if no actions are (would be) taken.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Do not print informational messages; only display error messages.</dd> 
<dt><b>-c</b>, <b>--chuid</b> <i>username</i>|<i>uid</i>[<b>:</b><i>group</i>|<i>gid</i>]</dt> 
<dd>Change to this username/uid before starting the process. You can also specify a group by appending a <b>:</b>, then the group or gid in the same way as you would for the <b><a href="/docs/linux/man/1-chown/">chown</a></b>(1) command (<i>user</i><b>:</b><i>group</i>). If a user is specified without a group, the primary GID for that user is used. When using this option you must realize that the primary and supplemental groups are set as well, even if the <b>--group</b> option is not specified. The <b>--group</b> option is only for groups that the user isn't normally a member of (like adding per process group membership for generic users like <b>nobody</b>).</dd> 
<dt><b>-r</b>, <b>--chroot</b> <i>root</i></dt> 
<dd>Change directory and chroot to <i>root</i> before starting the process. Please note that the pidfile is also written after the chroot.</dd> 
<dt><b>-d</b>, <b>--chdir</b> <i>path</i></dt> 
<dd>Change directory to <i>path</i> before starting the process. This is done after the chroot if the <b>-r</b>|<b>--chroot</b> option is set. When not specified, <b>start-stop-daemon</b> will change directory to the root directory before starting the process.</dd> 
<dt><b>-b</b>, <b>--background</b></dt> 
<dd>Typically used with programs that don't detach on their own. This option will force <b>start-stop-daemon</b> to fork before starting the process, and force it into the background. <p><b>Note</b>: The exit status from a late unexpected failure during the process initialization cannot be checked, unless the <b>--notify-await</b> option is used. It is intended for use with programs that either make no sense daemonizing on their own, or where it is not feasible or desired to add the daemonizing and notification code for them to do this themselves.</p> </dd> 
<dt><b>--notify-await</b></dt> 
<dd>Wait for the background process to send a readiness notification before considering the service started (since version 1.19.3). This option can only be used with <b>--background</b>. <p>This implements parts of the systemd readiness protocol, as specified in the <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3) manual page. The following variables are supported:</p> </dd>
</dl> <dl> 
<dt><b>READY=1</b></dt> 
<dd>The program is ready to give service, so we can exit safely.</dd> 
<dt><b>EXTEND_TIMEOUT_USEC=</b><i>number</i></dt> 
<dd>The program requests to extend the timeout by <i>number</i> microseconds. This will reset the current timeout to the specified value.</dd> 
<dt><b>ERRNO=</b><i>number</i></dt> 
<dd>The program is exiting with an error. Do the same and print the user-friendly string for the <b>errno</b> value.</dd>
</dl> 
<dl> 
<dt><b>--notify-timeout</b> <i>timeout</i></dt> 
<dd>Set a timeout for the <b>--notify-await</b> option (since version 1.19.3). When the timeout is reached, <b>start-stop-daemon</b> will exit with an error code, and no readiness notification will be awaited. The default is <b>60</b> seconds.</dd> 
<dt><b>-C</b>, <b>--no-close</b></dt> 
<dd>Do not close any file descriptor when forcing the daemon into the background (since version 1.16.5). Used for debugging purposes to see the process output, or to redirect file descriptors to log the process output. Only relevant when using <b>--background</b>.</dd> 
<dt><b>-O</b>, <b>--output</b> <i>pathname</i></dt> 
<dd>Redirect <b>stdout</b> and <b>stderr</b> to <i>pathname</i> when forcing the daemon into the background (since version 1.20.6). Only relevant when using <b>--background</b>.</dd> 
<dt><b>-N</b>, <b>--nicelevel</b> <i>int</i></dt> 
<dd>This alters the priority of the process before starting it.</dd> 
<dt><b>-P</b>, <b>--procsched</b> <i>policy</i><b>:</b><i>priority</i></dt> 
<dd>This alters the process scheduler policy and priority of the process before starting it (since version 1.15.0). The priority can be optionally specified by appending a <b>:</b> followed by the value. The default <i>priority</i> is 0. The currently supported policy values are <b>other</b>, <b>fifo</b> and <b>rr</b>. <p>This option might do nothing on some systems, where POSIX process scheduling is not supported.</p> </dd> 
<dt><b>-I</b>, <b>--iosched</b> <i>class</i><b>:</b><i>priority</i></dt> 
<dd>This alters the IO scheduler class and priority of the process before starting it (since version 1.15.0). The priority can be optionally specified by appending a <b>:</b> followed by the value. The default <i>priority</i> is 4, unless <i>class</i> is <b>idle</b>, then <i>priority</i> will always be 7. The currently supported values for <i>class</i> are <b>idle</b>, <b>best-effort</b> and <b>real-time</b>. <p>This option might do nothing on some systems, where Linux IO scheduling is not supported.</p> </dd> 
<dt><b>-k</b>, <b>--umask</b> <i>mask</i></dt> 
<dd>This sets the umask of the process before starting it (since version 1.13.22).</dd> 
<dt><b>-m</b>, <b>--make-pidfile</b></dt> 
<dd>Used when starting a program that does not create its own pid file. This option will make <b>start-stop-daemon</b> create the file referenced with <b>--pidfile</b> and place the pid into it just before executing the process. Note, the file will only be removed when stopping the program if <b>--remove-pidfile</b> is used. <p><b>Note</b>: This feature may not work in all cases. Most notably when the program being executed forks from its main process. Because of this, it is usually only useful when combined with the <b>--background</b> option.</p> </dd> 
<dt><b>--remove-pidfile</b></dt> 
<dd>Used when stopping a program that does not remove its own pid file (since version 1.17.19). This option will make <b>start-stop-daemon</b> remove the file referenced with <b>--pidfile</b> after terminating the process.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print verbose informational messages.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>The requested action was performed. If <b>--oknodo</b> was specified, it's also possible that nothing had to be done. This can happen when <b>--start</b> was specified and a matching process was already running, or when <b>--stop</b> was specified and there were no matching processes.</dd> 
<dt><b>1</b></dt> 
<dd>If <b>--oknodo</b> was not specified and nothing was done.</dd> 
<dt><b>2</b></dt> 
<dd>If <b>--stop</b> and <b>--retry</b> were specified, but the end of the schedule was reached and the processes were still running.</dd> 
<dt><b>3</b></dt> 
<dd>Any other error.</dd>
</dl>
<p>When using the <b>--status</b> command, the following status codes are returned:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Program is running.</dd> 
<dt><b>1</b></dt> 
<dd>Program is not running and the pid file exists.</dd> 
<dt><b>3</b></dt> 
<dd>Program is not running.</dd> 
<dt><b>4</b></dt> 
<dd>Unable to determine program status.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Start the <b>food</b> daemon, unless one is already running (a process named food, running as user food, with pid in food.pid):</p>

<pre> start-stop-daemon --start --oknodo --user food --name food \
   --pidfile /run/food.pid --startas /usr/sbin/food \
   --chuid food -- --daemon
</pre>
<p>Send <b>SIGTERM</b> to <b>food</b> and wait up to 5 seconds for it to stop:</p>

<pre> start-stop-daemon --stop --oknodo --user food --name food \
   --pidfile /run/food.pid --retry 5
</pre>
<p>Demonstration of a custom schedule for stopping <b>food</b>:</p>

<pre> start-stop-daemon --stop --oknodo --user food --name food \
   --pidfile /run/food.pid --retry=TERM/30/KILL/5
</pre>
