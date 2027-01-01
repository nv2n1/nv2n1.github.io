---
title: "finit.conf(5)"
name: "finit-conf"
section: "5"
letter: "f"
url: "/docs/linux/man/5-finit-conf/"
description: "finit.conf – Finit configuration file format"
---

<p><code>finit.conf</code> – Finit configuration file format</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>/etc/finit.conf</code></td> <td></td> </tr>
</table><table> <tr> <td><code>/etc/finit.d/*.conf</code></td> <td></td> </tr>
</table><table> <tr> <td><code>/etc/finit.d/available/*.conf</code></td> <td></td> </tr>
</table><table> <tr> <td><code>/etc/finit.d/enabled/*.conf</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>Finit</code> based systems can be set up with a single file: /etc/finit.conf. This is the traditional way of doing it which can be ideal for some setups since it gives a great overview of the system configuration.</p>
<p>More comprehensive setups, however, require more careful planning. The recommendation is per-package <code>*.conf</code> files in /etc/finit.d/available/. This allows end users to enable and disable parts of the system configuration at runtime. Finit tracks which tasks and services belong to a given file, so that when the user calls <code>initctl reload</code> to activate the changes they have made, only the affected tasks and services are stopped, started, or restarted. Hence, this approach is useful for modern package-based Linux distributions.</p>
<p>The following sections describe the more of this in detail, starting with files, the file format, and available directives. Remember to also visit the other manual pages (references at the bottom).</p> <h2>FILES</h2>
<dl> 
<dt>/etc/finit.conf</dt> 
<dd>Main configuration file, optional</dd> 
<dt>/etc/finit.d/*.conf</dt> 
<dd>Static (system) service definitions</dd> 
<dt>/etc/finit.d/available/*.conf</dt> 
<dd>Available (installed) services</dd> 
<dt>/etc/finit.d/enabled/*.conf</dt> 
<dd>Enabled services (symlink back)</dd>
</dl>
<p>Static services, <code>.conf</code> files in /etc/finit.d/, cannot be enabled or disabled using <code>initctl [enable</code> | <code>disable] service[.conf]</code>. An enabled service is a symlink back to the corresponding <code>../available/</code> service <code>.conf</code> file. Please use the <code>initctl</code> tool to manage these symlinks to ensure proper operation.</p>
<p><b>NOTE:</b> Previous versions of <code>Finit</code> created symlinks in /etc/finit.d/ if /etc/finit.d/enabled/ was missing, this is as of v4.4 not supported.</p> <h2>FILE FORMAT</h2>
<p>The file format is line based, empty lines and comments, lines starting with `#', are ignored. A configuration directive starts with a keyword followed by a space and the rest of the line is treated as the value.</p>
<p>As of Finit v4.4, configuration directives can be broken up in multiple lines using the continuation character `\', and trailing comments are also allowed. Example:</p> <pre># Escape \# chars if you want them literal in, e.g., descriptions
service name:sysklogd [S123456789]   \
    env:-/etc/default/sysklogd       \
    syslogd -F $SYSLOGD_ARGS         \
    -- System log daemon \# 1   # Comments allowed now</pre> <h2>DIRECTIVES</h2>
<p>This section lists all supported configuration directives. There also exist deprecated directives, see the Markdown documentation for details on these.</p>
<dl> 
<dt><code>rlimit</code> [hard|soft] <var>RESOURCE</var> ⟨LIMIT | unlimited⟩</dt> 
<dd> <p>Set the hard or soft limit for a resource, or both if that argument is omitted. <var>RESOURCE</var> is the lower-case <code>RLIMIT_</code> string constants from <a href="/docs/linux/man/2-setrlimit/">setrlimit</a>(2), without prefix. E.g. to set <code>RLIMIT_CPU</code>, use <code>cpu</code>.</p> <p><var>LIMIT</var> is an integer that depends on the resource being modified, see the man page, or the kernel /proc/PID/limits file, for details. Finit versions before v3.1 used <code>infinity</code> for <code>unlimited</code>, which is still supported, albeit deprecated.</p> <pre># No process is allowed more than 8MB of address space
rlimit hard as 8388608

# Core dumps may be arbitrarily large
rlimit soft core infinity

# CPU limit for all services, soft &amp; hard = 10 sec
rlimit cpu 10</pre> <p><code>rlimit</code> can be set globally, in /etc/finit.conf, or locally per each /etc/finit.d/*.conf read. I.e., a set of task/run/service stanzas can share the same rlimits if they are in the same .conf.</p> </dd> 
<dt><code>runlevel</code> ⟨N⟩</dt> 
<dd>The system runlevel to go to after bootstrap (S) has completed. <code>N</code> is the runlevel number 0-9, where 6 is reserved for reboot and 0 for halt. All other can be used by operating system administrators. Default: 2 <p>It s recommended to keep runlevel 1 as single-user mode, because <code>finit.conf</code> disables networking in this mode.</p> <p><b>Note:</b> only read and executed in runlevel S (bootstrap).</p> </dd> 
<dt><code>run</code> [LVLS] ⟨COND⟩ <var>/path/to/cmd ARGS</var> [-- Optional description]</dt> 
<dd>One-shot command to run in sequence when entering a runlevel, with optional arguments and description. <p><code>run</code> commands are guaranteed to be completed before running the next command. Highly useful if true serialization is needed. Usually only used in the bootstrap (S) runlevel.</p> <p>⟨COND⟩ conditions are described in finit(8), see also the Examples section below.</p> </dd> 
<dt><code>task</code> [LVLS] ⟨COND⟩ <var>/path/to/cmd ARGS</var> [-- Optional description]</dt> 
<dd>One-shot like <code>run</code>, but starts in parallel with the next command. <p>Both <code>run</code> and <code>task</code> commands are run in a shell, so pipes and redirects can be freely used:</p> <pre>task [s] echo &quot;foo&quot; | cat &gt;/tmp/bar</pre> </dd> 
<dt><code>sysv</code> [LVLS] ⟨COND⟩ <var>/path/to/script ARGS</var> [-- Optional description]</dt> 
<dd>Similar to <code>service</code> is the <code>sysv</code> directive, which can be used to call SysV style start/stop scripts. The primary intention for this command is to be able to re-use traditional SysV init scripts in Linux distributions. <p>When entering an allowed runlevel, Finit calls <code>init-script start</code>, when entering a disallowed runlevel, Finit calls <code>init-script stop</code>, and if the Finit .conf, where the <code>sysv</code> stanza is declared, is modified, Finit calls <code>init-script restart</code> on <code>initctl reload</code>. Similar to how <code>service</code> directives work.</p> <p>Forking services started with <code>sysv</code> scripts can be monitored by Finit by declaring the PID file to look for:</p> <pre>sysv pid:!/path/to/pidfile.pid /path/to/script ...</pre> <p>The leading '!' is to prevent Finit from managing the PID file, which is the default behavior for the <code>pid:</code> command modifier.</p> </dd> 
<dt><code>service</code> [LVLS] ⟨COND⟩ <var>/path/to/daemon ARGS</var> [-- Optional description]</dt> 
<dd>Service, or daemon, to be monitored and automatically restarted if it exits prematurely. Finit tries to restart services that die, by default 10 times, before giving up and marking them as <i>crashed</i>. After which they have to be restarted manually using <code>initctl restart NAME</code>. The number of restarts, the delay between each restart, and more is configurable, see the options below. <p><b>Tip:</b> to allow endless restarts, see below option <code>respawn</code></p> <p>For daemons that support it, we recommend appending <code>--foreground</code>, <code>--no-background</code>, <code>-n</code>, <code>-F</code>, or similar command line argument to prevent them from forking off a sub-process in the background. This is the most reliable way to monitor a service.</p> <p>However, not all daemons support running in the foreground, or they may start logging to the foreground as well, these are called forking services and are supported using the same syntax as forking <code>sysv</code> services, using the <code>pid:!/path/to/pidfile.pid</code> command modifier syntax. There is an alternative syntax that may be more intuitive, where Finit can also guess the PID file based on the daemon's command name:</p> <pre>service type:forking ntpd -- NTP daemon</pre> <p>Here we let BusyBox <code>ntpd</code> daemonize itself. Finit uses the basename of the binary to guess the PID file to watch for the PID: /var/run/ntpd.pid. If Finit guesses wrong, you have to submit the full <code>pid:!/path/to/file.pid</code> option to your service stanza.</p> <p><b>Example: in the case of</b> <code>ospfd</code> (below), we omit the <code>-d</code> flag (daemonize) to prevent it from forking to the background:</p> <pre>service [2345] &lt;pid/zebra&gt; /sbin/ospfd -- OSPF daemon</pre> <p><code>[2345]</code> denote the runlevels <code>ospfd</code> is allowed to run in, they are optional and default to runlevel 2-5 if omitted.</p> <p><code>&lt;pid/zebra&gt;</code> is the condition for starting <code>ospfd</code>. In this example Finit waits for another service, <code>zebra</code>, to have created its PID file in /var/run/quagga/zebra.pid before starting <code>ospfd</code>. Finit watches *all* files in /var/run, for each file named <code>*.pid</code>, <code>*/pid</code>, Finit opens it and find the matching <code>NAME:ID</code> using the PID.</p> <p>Some services do not maintain a PID file and rather than patching each application Finit provides a workaround. A <code>pid</code> modifier keyword can be set to have Finit automatically create (when starting) and later remove (when stopping) the PID file. The file is created in the /var/run directory using the <a href="/docs/linux/man/3-basename/">basename</a>(3) of the service. The full syntax of the <code>pid</code> modifier is:</p> <pre>pid[:[!][/path/to/]filename[.pid]]</pre> <p>For example, by adding <code>pid:/run/foo.pid</code> to the service <code>/sbin/bar</code>, that PID file will, not only be created and removed automatically, but also be used by the Finit condition subsystem. So a service/run/task can depend on the <code>&lt;pid/bar&gt;</code> condition.</p> <p>As an alternative &quot;readiness&quot; notification, Finit supports both systemd and s6 style notification. This can be enabled by using the `notify` option:</p> <dl> 
<dt><code>notify:systemd</code></dt> 
<dd>tells Finit the service uses the <code>sd_notify()</code> API to signal PID 1 when it has completed its startup and is ready to service events. This API expects the environment variable <code>NOTIFY_SOCKET</code> to be set to the socket where the application can send <code>READY=10</code> when it is starting up or has processed a <code>SIGHUP</code>. For details, see: <p><a href="https://www.freedesktop.org/software/systemd/man/sd_notify.html">https://www.freedesktop.org/software/systemd/man/sd_notify.html</a></p> </dd> 
<dt><code>notify:s6</code></dt> 
<dd>puts Finit in s6 compatibility mode. Compared to the systemd notification, s6 expect compliant daemons to send <code></code> and then close their socket. For details, see: <p><a href="https://skarnet.org/software/s6/notifywhenup.html">https://skarnet.org/software/s6/notifywhenup.html</a></p> <p>Finit takes care of &quot;hard-wiring&quot; the READY state as long as the application is running, events across any `SIGHUP`. Since s6 can give its applications the descriptor number (must be &gt;3) on then command line, Finit provides the following syntax ( <code>%n</code> is replaced by Finit with then descriptor number):</p> <pre>service notify:s6 mdevd -C -O 4 -D %n</pre> <p>When a service is ready, either by Finit detecting its PID file, or their respective readiness mechanism has been triggered, Finit creates then service's ready condition which other services can depend on:</p> <pre>$ initctl -v cond get service/mdevd/ready
on</pre> </dd> </dl> <p>If a service should not be automatically started, it can be configured as manual with the <code>manual:yes</code> command modifier. The service can then be started at any time by running <code>initctl start NAME</code></p> <p>The name of a service, shown by the <code>initctl</code> tool, defaults to the basename of the service executable. It can be changed with the <code>name:foo</code> command modifier.</p> <p>As mentioned previously, services are automatically restarted should they crash, this is configurable with the following options:</p> <dl> 
<dt><code>restart:NUM</code></dt> 
<dd>number of times Finit tries to restart a crashing service, default: 10. When this limit is reached the service is marked <i>crashed</i> and must be restarted manually with <a href="/docs/linux/man/8-initctl/">initctl</a>(8).</dd> 
<dt><code>restart_sec:SEC</code></dt> 
<dd>number of seconds before Finit tries to restart a crashing service, default: 2 seconds for the first five retries, then back-off to 5 seconds. The maximum of this configured value and the above (2 and 5) will be used</dd> 
<dt><code>restart:always</code></dt> 
<dd>no upper limit on the number of times Finit tries to restart a crashing service. Same as <code>restart:-1</code></dd> 
<dt><code>norestart</code></dt> 
<dd>dont restart on failures, same as <code>restart:0</code></dd> 
<dt><code>respawn</code></dt> 
<dd>bypasses the <code>restart</code> mechanism completely, allows endless restarts. Useful in many use-cases, but not what <code>service</code> was originally designed for so not the default behavior.</dd> 
<dt><code>oncrash:reboot</code></dt> 
<dd>when all retries have failed, and the service has <i>crashed</i>, if this option is set the system is rebooted.</dd> 
<dt><code>oncrash:script</code></dt> 
<dd>Similar to <code>oncrash:reboot</code>, but instead of rebooting this action calls the <code>post:script</code> (see below) to let the operator decide the best course of action. If the post:script option is not set, this is a no-op. <p>The post:script is called with the same environment variables <b>except</b> for the <code>EXIT_CODE</code> variable which is set to <code>crashed</code></p> </dd> 
<dt><code>reload:'script [args]'</code></dt> 
<dd>some services do not support SIGHUP but may have other ways to update the configuration of a running daemon. When <code>reload:script</code> is defined it is preferred over SIGHUP. Like systemd, <code>finit</code> sets <code>$MAINPID</code> as a convenience to scripts, which in effect also allow <code>reload:'kill -HUP $MAINPID'</code></dd> 
<dt><code>stop:'script [args]'</code></dt> 
<dd>Some services may require alternate methods to be stopped. When <code>stop:script</code> is defined it is preferred over SIGTERM and stop, for <code>service</code> and <code>sysv</code> directives, respectively. Similar to <code>reload:script</code>, <code>finit</code> sets <code>$MAINPID</code>.</dd> </dl> <p>When stopping a service (run/task/sysv/service), either manually or when moving to another runlevel, Finit starts by sending SIGTERM, to allow the process to shut down gracefully. If the process has not been collected within 3 seconds, Finit sends SIGKILL. To halt the process using a different signal, use the command modifier <code>halt:SIGNAL</code>, e.g., <code>halt:SIGPWR</code>. To change the delay between your halt signal and KILL, use the command modifier <code>kill:SEC</code>, e.g., <code>kill:10</code> to wait 10 seconds before sending SIGKILL.</p> <p>Services, including the <code>sysv</code> variant, support pre/post/ready and cleanup scripts:</p> <dl> 
<dt><code>pre:[0-3600,]script</code></dt> 
<dd>called before the sysv/service is stated</dd> 
<dt><code>post:[0-3600,]script</code></dt> 
<dd>called after the sysv/service has stopped</dd> 
<dt><code>ready:[0-3600,]script</code></dt> 
<dd>called when the sysv/service is ready</dd> 
<dt><code>cleanup:[0-3600,]script</code></dt> 
<dd>called when run/task/sysv/service is removed</dd> </dl> <p>The optional number (0-3600) is the timeout before Finit kills the script, it defaults to the kill delay value and can be disabled by setting it to zero. These scripts run as the same <code>@USER:GROUP</code> as the service itself, with any <code>env:file</code> sourced. The scripts must use an absolute path, but are executed from the <code>$HOME</code> of the given user. The scripts are not called with any argument, but both get a set of environment variables:</p>  <dl> 
<dt><code>SERVICE_IDENT=foo:1</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>SERVICE_NAME=foo</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>SERVICE_ID=1</code></dt> <dd style="width: auto;"> </dd> </dl> <p>The <code>post:script</code> is called with an additional set of environment variables, and yes the naming looks like it should be swapped:</p> <dl> 
<dt><code>EXIT_CODE=[exited,signal,crashed]</code></dt> 
<dd>set to one of <code>exited</code>, <code>signal</code>, or <code>crashed</code> (see above).</dd> 
<dt><code>EXIT_STATUS=[num,SIGNAME]</code></dt> 
<dd>set to one of exit status code from the program, if it exited normally, or the signal name (HUP, TERM, etc.) if it exited due to signal</dd> </dl> <p>When a run/task/sys/service is removed (disable + reload) it is first stopped and then removed from the runlevel. The <code>post:script</code> always runs when the process has stopped, and the <code>cleanup:script</code> runs when the the stanza has been removed from the runlevel.</p> </dd> 
<dt><code>runparts</code> ⟨DIR⟩</dt> 
<dd>Call <a href="/docs/linux/man/8-run-parts/">run-parts</a>(8) on <code>DIR</code> to run start scripts. All executable files, or scripts, in the directory are called, in alphabetic order. The scripts in this directory are executed at the very end of bootstrap, runlevel S. <p>It can be beneficial to use <code>S01name</code>, <code>S02othername</code>, etc. if there is a dependency order between the scripts. Symlinks to existing daemons can talso be used, but make sure they daemonize by default.</p> <p>Similar to the /etc/rc.local shell script, make sure that all your services and programs either terminate or start in the background or you will block Finit. <b>Note:</b> only read and executed in runlevel S (bootstrap).</p> </dd> 
<dt><code>include</code> ⟨CONF⟩</dt> 
<dd>Include another configuration file. Absolute path required.</dd> 
<dt><code>log size:BYTES count:NUM</code></dt> 
<dd>Log rotation for run/task/services using the <code>log</code> command modifier with redirection to a log file. Global setting, applies to all services. <p>The size can be given as bytes, without a specifier, or in `k`, `M`, or `G`, e.g. <code>size:10M</code>, or <code>size:3G</code>. A value of <code>size:0</code> disables log rotation. The default is <code>size:200k</code>.</p> <p>The count value is recommended to be between 1-5, with a default 5. Setting count to 0 means the logfile will be truncated when the MAX size limit is reached.</p> </dd> 
<dt><code>tty</code> [LVLS] ⟨COND⟩ <var>DEV</var> [BAUD] [noclear] [nowait] [nologin] [TERM]</dt> 
<dd>This form of the <code>tty</code> directive uses the built-in getty on the given TTY device <var>DEV</var>, in the given runlevels. <var>DEV may be the special keyword</var> <code>@console</code>, or `console`, which is expanded from `/sys/class/tty/console/active`, useful on embedded systems. <p>The default baud rate is 0, i.e., keep kernel default.</p> <p>The `tty` directive inherits runlevel, condition (and other feature) parsing from the `service` directive. So TTYs can run in one or many runlevels and depend on any condition supported by Finit. This is useful e.g. to depend on `&lt;pid/elogind&gt;` before starting a TTY.</p> <pre>tty [12345] /dev/ttyAMA0 115200 noclear vt220</pre> </dd> 
<dt><code>tty</code> [LVLS] ⟨COND⟩ <var>CMD DEV</var> [noclear] [nowait]</dt> 
<dd>This form of the <code>tty</code> directive is for using an external getty, like agetty or the BusyBox getty. <p>By default, these first two syntax variants <i>clear</i> the TTY and <i>wait</i> for the user to press enter before starting getty.</p> <pre>tty [12345] /sbin/getty  -L 115200 /dev/ttyAMA0 vt100
tty [12345] /sbin/agetty -L ttyAMA0 115200 vt100 nowait</pre> <p>The <code>noclear</code> option disables clearing the TTY after each session. Clearing the TTY when a user logs out is usually preferable.</p> <p>The <code>nowait</code> option disables the <code>Please press Enter to activate console</code> message before actually starting the getty program. On small and embedded systems running multiple unused getty wastes both memory and CPU cycles, so `wait` is the preferred default.</p> <p>The <code>nologin</code> option disables getty and /bin/login, and gives the user a root (login) shell on the given TTY <code>DEV</code> immediately. Needless to say, this is a rather insecure option, but can be very useful for developer builds, during board bringup, or similar.</p> <p>Notice the ordering, the <code>TERM</code> option to the built-in getty must be the last argument.</p> <p>Embedded systems may want to enable automatic `DEV` by supplying the special <code>@console</code> device. This works regardless weather the system uses <code>ttyS0</code>, <code>ttyAMA0</code>, <code>ttyMXC0</code>, or anything else. Finit figures it out by querying sysfs: /sys/class/tty/console/active. The speed can be omitted to keep the kernel default.</p> <p>Most systems get by fine by just using `console`, which will evaluate to /dev/console. If you have to use <code>@console</code> to get any output, you may have some issue with your kernel config.</p> <pre>tty [12345] @console noclear vt220</pre> <p>On really bare bones systems, or for board bringup, Finit can give you a shell prompt as soon as bootstrap is done, without opening any device node:</p> <pre>tty [12345789] notty</pre> <p>This should of course not be enabled on production systems. Because it may give a user root access without having to log in. However, for board bringup and system debugging it can come in handy.</p> <p>One can also use the <code>service</code> directive to start a stand-alone shell:</p> <pre>service [12345] /bin/sh -l</pre> </dd> 
<dt><code>tty</code> [LVLS] ⟨COND⟩ [notty] [rescue]</dt> 
<dd>The third <code>tty</code> form is for board bringup and the <code>rescue</code> boot mode. No device node is required in this variant, the same output that the kernel uses is reused for stdio. If the <code>rescue</code> option is omitted, a shell is started. The flags <code>nologin</code>, <code>noclear</code>, and <code>nowait</code> are implied. If the <code>rescue</code> option is set the bundled /libexec/finit/sulogin is started to present a bare-bones root login prompt. If the root (uid:0, gid:0) user does not have a password set, no rescue is possible.</dd>
</dl> <h2>COMMAND MODIFIERS</h2>
<p>The run/task/tty/service/sysv directives take modifiers, or options, to control their behavior. This section lists them with their limitations. All modifiers must be placed between the directive and its command.</p>
<dl> 
<dt><code>@user:group</code></dt> 
<dd>Every <code>run</code>, <code>task</code>, or <code>service</code> can also list the privileges the <code>/path/to/cmd</code> should be executed with. Prefix the command with <code>@USR[:GRP]</code>, group is optional, like this: <pre>run [2345] @joe:users logger &quot;Hello world&quot;</pre> <p>For multiple instances of the same command, e.g. a DHCP client or multiple web servers, add <code>:ID</code> somewhere between the <code>run</code>, <code>task</code>, <code>service</code> keyword and the command, like this:</p> <pre>service :80  [2345] httpd -f -h /http -p 80   -- Web server
service :8080[2345] httpd -f -h /http -p 8080 -- Old web server</pre> <p>Without the <code>:ID</code> to the service the latter will overwrite the former and only the old web server would be started and supervised.</p> </dd> 
<dt><code>log:/path/to/file</code></dt> 
<dd>Redirect stdout/stderr of a command to the given log file. See the global log directive, above, for details on log rotation.</dd> 
<dt><code>log:console</code></dt> 
<dd>Redirect stdout/stderr of a command to /dev/console, only use this for debugging or bringup.</dd> 
<dt><code>log:null</code></dt> 
<dd>Redirect stdout/stderr of a command to /dev/null.</dd> 
<dt><code>log:prio:facility.level,tag:ident</code></dt> 
<dd>Redirect stdout/stderr of a command to syslog using the given priority and tag identity. <pre>service log:prio:user.warn,tag:ntpd /sbin/ntpd pool.ntp.org -- NTP daemon</pre> </dd> 
<dt><code>log</code></dt> 
<dd>Default <code>prio</code> is <code>daemon.info</code> and the default <code>tag</code> identity is the basename of the service or run/task command.</dd>
</dl> <h2>RESCUE MODE</h2>
<p>Finit supports a rescue mode which is activated by the <code>rescue</code> option on the kernel command line. The rescue mode comes in two flavors: <i>traditional</i> and <i>fallback</i>.</p> <h3>Traditional</h3>
<p>This is what most users expect. A very early maintenance login prompt, served by the bundled /libexec/finit/sulogin program, or the standard <code>sulogin</code> from util-linux or BusyBox is searched for in the UNIX default <code>$PATH</code>. If a successful login is made, or the user exits (Ctrl-D), the rescue mode is ended and the system boots up normally.</p>
<p><b>Note:</b> if the user (UID 0 and GID 0) does not have a password, or <i>the account is locked</i>, the user is presented with a password-less prompt: <code>Press enter to enter maintenance mode.</code>, which opens up a root shell.</p> <h3>Fallback</h3>
<p>If no <code>sulogin</code> program is found, Finit tries to bring up as much of its own functionality as possible, yet limiting many aspects, meaning; no network, no`fsck` of file systems in /etc/fstab, no /etc/rc.local, no <code>runparts</code>, and most plugins are skipped (except those that provide functionality for the condition subsystem).</p>
<p>Instead of reading /etc/finit.conf et al, system configuration is read from /lib/finit/rescue.conf, which can be freely modified by the system administrator.</p>
<p>The bundled default `rescue.conf` contains nothing more than:</p> <pre>runlevel 1
tty [12345] rescue</pre> <p>The <code>tty</code> has the <code>rescue</code> option set, which works similar to the board bring-up tty option <code>notty</code>. The major difference being that `sulogin` is started to query for root/admin password. If <code>sulogin</code> is not found, <code>rescue</code> behaves like <code>notty</code> and gives a plain root shell prompt.</p>
<p>If Finit cannot find /lib/finit/rescue.conf it defaults to:</p> <pre>tty [12345] rescue</pre> <p>There is no way to exit the <i>fallback</i> rescue mode.</p> <h2>SERVICE ENVIRONMENT</h2>
<p>Finit supports sourcing environment variables from /etc/default/*, or similar. This is a common pattern from SysV init scripts, where the start/stop script is a generic script for the given service, <code>foo</code>, and the options for the service are sourced from the file /etc/default/foo. Like this:</p> <pre>/etc/default/foo:

    FOO_OPTIONS=--extra-arg=&quot;bar&quot; -s -x

/etc/finit.conf:

    service [2345] env:-/etc/default/foo foo -n $FOO_OPTIONS -- Example foo daemon</pre> <p>Here the service <code>foo</code> is started with [<code>--n</code>], to make sure it runs in the foreground, and the with the options found in the environment file. With the <code>ps</code> command we can see that the process is started with:</p> <pre>foo -n --extra-arg=bar -s -x</pre> <p><b>Note:</b> the leading `-` determines if Finit should treat a missing environment file as blocking the start of the service or not. When `-` is used, a missing environment file does <i>not</i> block the start.</p> <h2>SERVICE WRAPPER SCRIPTS</h2>
<p>If your service requires to run additional commands, executed before the service is actually started, like the systemd `ExecStartPre`, you can use a wrapper shell script to start your service.</p>
<p>The Finit service <code>.conf</code> file can be put into /etc/finit.d/available, so you can control the service using <code>initctl</code>. Then use the path to the wrapper script in the Finit <code>.conf</code> service stanza. The following example employs a wrapper script in /etc/start.d.</p> <pre>/etc/finit.d/available/program.conf:

    service [235] &lt;!&gt; /etc/start.d/program -- Example Program

/etc/start.d/program:

    #!/bin/sh
    # Prepare the command line options
    OPTIONS=&quot;-u $(cat /etc/username)&quot;

    # Execute the program
    exec /usr/bin/program $OPTIONS</pre> <p><b>Note:</b> the example sets <code>&lt;!&gt;</code> to denote that it doesn't support SIGHUP. That way Finit will stop/start the service instead of sending SIGHUP at restart/reload events.</p> <h2>TEMPLATING</h2>
<p>Finit comes with rudimentary support for templating, similar to that of systemd. Best illustrated with an example:</p> <pre>$ initctl show avahi-autoipd@
service :%i avahi-autoipd --syslog %i -- ZeroConf for %i</pre> <p>To enable ZeroConf for, e.g., <code>eth0</code>, use</p> <pre>$ initctl enable avahi-autoipd@eth0.conf</pre> <p>The enabled symlink will be set up to <code>avahi-autoipd@.conf</code> and every instance of <code>%i</code> will in the instantiated directive be replaced with <code>eth0</code>. Inspect the result with:</p> <pre>$ initctl status avahi-autoipd:eth0</pre> <h2>CGROUPS</h2>
<p>There are three major cgroup configuration directives:</p>

<ol> <li>Global top-level group: init, system, user, or a custom group</li> <li>Selecting a top-level group for a set of run/task/services</li> <li>Per run/task/service limits</li>
</ol>
<p>Top-level group configuration.</p> <pre># Top-level cgroups and their default settings.  All groups mandatory
# but more can be added, max 8 groups in total currently.  The cgroup
# 'root' is also available, reserved for RT processes.  Settings are
# as-is, only one shorthand 'mem.' exists, other than that it's the
# cgroup v2 controller default names.
cgroup init   cpu.weight:100
cgroup user   cpu.weight:100
cgroup system cpu.weight:9800</pre> <p>Adding an extra cgroup <code>maint/</code> will require you to adjust the weight of the above three. We leave <code>init/</code> and <code>user/</code> as-is reducing weight of <code>system/</code> to 9700.</p> <pre>cgroup system cpu.weight:9700

# Example extra cgroup 'maint'
cgroup maint  cpu.weight:100</pre> <p>By default, the <code>system/</code> cgroup is selected for almost everything. The <code>init/</code> cgroup is reserved for PID 1 itself and its closest relatives. The <code>user/</code> cgroup is for local TTY logins spawned by getty.</p>
<p>To select a different top-level cgroup, e.g. <code>maint/</code>, one can either define it for a group of run/task/service directives in a <code>.conf</code> or per each stanza:</p> <pre>cgroup.maint
service [...] &lt;...&gt; /path/to/foo args -- description
service [...] &lt;...&gt; /path/to/bar args -- description</pre> <p>or</p> <pre>service [...] &lt;...&gt; cgroup.maint /path/to/foo args -- description</pre> <p>The latter form also allows per-stanza limits on the form (notice the single quotes for arguments that contain spaces):</p> <pre>service [...] &lt;...&gt; cgroup.maint:cpu.max:'200000 100000',mem.max:655360 /path/to/foo args -- description</pre> <p>Notice the comma separation and the <code>mem.</code> exception to the rule: every cgroup setting maps directly to cgroup v2 syntax. I.e., <code>cpu.max</code> maps to the file There is no filtering, except for expanding the shorthand <code>mem.</code> to <code>memory.</code>, if the file is not available, either the cgroup controller is not available in your Linux kernel, or the name is misspelled.</p>
<p>Linux cgroups and details surrounding values are not explained in the Finit documentation. The Linux admin-guide cover this well: <a href="https://www.kernel.org/doc/html/latest/admin-guide/cgroup-v2.html">https://www.kernel.org/doc/html/latest/admin-guide/cgroup-v2.html</a></p> <h2>CONDITIONAL LOADING</h2>
<p>Finit support conditional loading of stanzas. The following example is take from the system/hotplug.conf file in the Finit distribution. Here we only show a simplified subset.</p>
<p>Starting with the <code>nowarn</code> option.</p> <pre>service nowarn name:udevd pid:udevd /lib/systemd/systemd-udevd
service nowarn name:udevd pid:udevd udevd</pre> <p>When loading the .conf file Finit looks for /lib/systemd/systemd-udevd if that is not found Finit automatically logs a warning. The <code>nowarn</code> option disables this warning so that the second line can be evaluated, which also provides a service named <code>udevd</code>.</p> <pre>run nowarn if:udevd &lt;pid/udevd&gt; :1 udevadm settle -t 0</pre> <p>This line is only loaded if we know of a service named <code>udevd</code>. Again, we do not warn if <code>udevadm</code> is not found, execution will also stop here until the PID condition is asserted, i.e., Finit detecting udevd has started.</p> <pre>run nowarn conflict:udevd [S] mdev -s -- Populating device tree</pre> <p>If <code>udevd</code> is not available, we try to run <code>mdev</code>, but if that is not found, again we do not warn.</p>
<p>Conditional loading statements can also be negated, so the previous stanza can also be written as:</p> <pre>run nowarn if:!udevd [S] mdev -s -- Populating device tree</pre> <p>The reason for using <code>conflict</code> in this example is that a conflict can be resolved. Stanzas marked with are rechecked at runtime.</p> <h2>CONDITIONAL EXECUTION</h2>
<p>Similar to conditional loading of stanzas there is conditional runtime execution. This can be confusing at first, since Finit already has a condition subsystem, but this is more akin to the qualification to a runlevel. E.g., a <code>task [123]</code> is qualified to run only in runlevel 1, 2, and 3. It is not considered for other runlevels.</p>
<p>Conditional execution qualify a run/task/service based on a condition. Consider this (simplified) example from the Infix operating system:</p> <pre>run [S]                       name:startup &lt;pid/sysrepo&gt; confd -b --load startup-config
run [S] if:&lt;usr/fail-startup&gt; name:failure &lt;pid/sysrepo&gt; confd    --load failure-config</pre> <p>The two run statements reside in the same .conf file so Finit runs them in true sequence. If loading the file <code>startup-config</code> fails <code>confd</code> sets the condition <code>usr/fail-startup</code>, thus allowing the next run statement to load <code>failure-config</code>.</p>
<p>Notice the critical difference between the <code>&lt;pid/sysrepo&gt;</code> condition and <code>if:&lt;usr/fail-startup&gt;</code>. The former is a condition for starting and the latter is a condition to check if a run/task/service is qualified to even be considered.</p>
<p>Conditional execution statements can also be negated, so provided the file loaded did the opposite, i.e., set a condition on success, the previous stanza can also be written as:</p> <pre>run [S] if:&lt;!usr/startup-ok&gt; name:failure &lt;pid/sysrepo&gt; confd ...</pre> <h2>LIMITATIONS</h2>
<p>As of Finit v4 there are no limitations to where <code>.conf</code> settings can be placed. Except for the system/global <code>rlimit</code> and <code>cgroup</code> top-level group declarations, which can only be set from /etc/finit.conf, since it is the first <code>.conf</code> file Finit reads.</p>
<p>Originally,</p>
<p>was the only way to set up a Finit system. Today it is mainly used for bootstrap settings like system hostname, early module loading for watchdogd, network bringup and system shutdown. These can now also be set in any <code>.conf</code> file in /etc/finit.d.</p>
<p>There is, however, nothing preventing you from having all configuration settings in /etc/finit.conf.</p> <h2>SEE ALSO</h2>
<p>finit(8), <a href="/docs/linux/man/8-initctl/">initctl</a>(8)</p> <h2>AUTHORS</h2>
<p><code>Finit</code> was conceived and reverse engineered by Claudio Matsuoka. Since v1.0, maintained by Joachim Wiberg, with contributions by many others.</p>
