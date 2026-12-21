---

title: "loginctl(1)"
name: "loginctl"
section: "1"
letter: "l"
url: "/docs/linux/man/1-loginctl/"
description: "loginctl – Control the systemd login manager"
---

<p>loginctl – Control the systemd login manager</p> <h2>SYNOPSIS</h2>
<pre><code>loginctl [OPTIONS...] {COMMAND} [NAME...]</code></pre><h2>DESCRIPTION</h2>
<p><b>loginctl</b> may be used to introspect and control the state of the <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) login manager <b>systemd-logind.service</b>(8).</p> <h2>COMMANDS</h2>
<p>The following commands are understood:</p> <h3>Session Commands</h3>
<p><b>list-sessions</b></p>
<p>List current sessions. The JSON format output can be toggled using <b>--json=</b> or <b>-j</b> option.</p>
<p><b>session-status</b> [<i>ID</i>...]</p>
<p>Show terse runtime status information about one or more sessions, followed by the most recent log data from the journal. Takes one or more session identifiers as parameters. If no session identifiers are passed, the status of the caller's session is shown. This function is intended to generate human-readable output. If you are looking for computer-parsable output, use <b>show-session</b> instead.</p><p>Added in version 233.</p> <p><b>show-session</b> [<i>ID</i>...]</p>
<p>Show properties of one or more sessions or the manager itself. If no argument is specified, properties of the manager will be shown. If a session ID is specified, properties of the session are shown. Specially, if the given ID is &quot;self&quot;, the session to which the <b>loginctl</b> process belongs is used. If &quot;auto&quot;, the current session is used as with &quot;self&quot; if exists, and falls back to the current user's graphical session. By default, empty properties are suppressed. Use <b>--all</b> to show those too. To select specific properties to show, use <b>--property=</b>. This command is intended to be used whenever computer-parsable output is required. Use <b>session-status</b> if you are looking for formatted human-readable output.</p><p>Added in version 233.</p> <p><b>activate</b> [<i>ID</i>]</p>
<p>Activate a session. This brings a session into the foreground if another session is currently in the foreground on the respective seat. Takes a session identifier as argument. If no argument is specified, the session of the caller is put into foreground.</p><p>Added in version 219.</p> <p><b>lock-session</b> [<i>ID</i>...], <b>unlock-session</b> [<i>ID</i>...]</p>
<p>Activates/deactivates the screen lock on one or more sessions, if the session supports it. Takes one or more session identifiers as arguments. If no argument is specified, the session of the caller is locked/unlocked.</p><p>Added in version 233.</p> <p><b>lock-sessions</b>, <b>unlock-sessions</b></p>
<p>Activates/deactivates the screen lock on all current sessions supporting it.</p><p>Added in version 188.</p> <p><b>terminate-session</b> <i>ID</i>...</p>
<p>Terminates a session. This kills all processes of the session and deallocates all resources attached to the session. If the argument is specified as empty string the session invoking the command is terminated.</p><p>Added in version 233.</p> <p><b>kill-session</b> <i>ID</i>...</p>
<p>Send a signal to one or more processes of the session. Use <b>--kill-whom=</b> to select which process to kill. Use <b>--signal=</b> to select the signal to send. If the argument is specified as empty string the signal is sent to the session invoking the command.</p><p>Added in version 233.</p> <h3>User Commands</h3>
<p><b>list-users</b></p>
<p>List currently logged in users. The JSON format output can be toggled using <b>--json=</b> or <b>-j</b> option.</p>
<p><b>user-status</b> [<i>USER</i>...]</p>
<p>Show terse runtime status information about one or more logged in users, followed by the most recent log data from the journal. Takes one or more user names or numeric user IDs as parameters. If no parameters are passed, the status is shown for the user of the session of the caller. This function is intended to generate human-readable output. If you are looking for computer-parsable output, use <b>show-user</b> instead.</p><p>Added in version 233.</p> <p><b>show-user</b> [<i>USER</i>...]</p>
<p>Show properties of one or more users or the manager itself. If no argument is specified, properties of the manager will be shown. If a user is specified, properties of the user are shown. By default, empty properties are suppressed. Use <b>--all</b> to show those too. To select specific properties to show, use <b>--property=</b>. This command is intended to be used whenever computer-parsable output is required. Use <b>user-status</b> if you are looking for formatted human-readable output.</p><p>Added in version 233.</p> <p><b>enable-linger</b> [<i>USER</i>...], <b>disable-linger</b> [<i>USER</i>...]</p>
<p>Enable/disable user lingering for one or more users. If enabled for a specific user, a user manager is spawned for the user at boot and kept around after logouts. This allows users who are not logged in to run long-running services. Takes one or more user names or numeric UIDs as argument. If no argument is specified, enables/disables lingering for the user of the session of the caller.</p><p>See also <i>KillUserProcesses=</i> setting in <b>logind.conf</b>(5).</p>
<p>Added in version 233.</p> <p><b>terminate-user</b> <i>USER</i>...</p>
<p>Terminates all sessions of a user. This kills all processes of all sessions of the user and deallocates all runtime resources attached to the user. If the argument is specified as empty string the sessions of the user invoking the command are terminated.</p><p>Added in version 233.</p> <p><b>kill-user</b> <i>USER</i>...</p>
<p>Send a signal to all processes of a user. Use <b>--signal=</b> to select the signal to send. If the argument is specified as empty string the signal is sent to the sessions of the user invoking the command.</p><p>Added in version 233.</p> <h3>Seat Commands</h3>
<p><b>list-seats</b></p>
<p>List currently available seats on the local system. The JSON format output can be toggled using <b>--json=</b> or <b>-j</b> option.</p>
<p><b>seat-status</b> [<i>NAME</i>...]</p>
<p>Show terse runtime status information about one or more seats. Takes one or more seat names as parameters. If no seat names are passed the status of the caller's session's seat is shown. This function is intended to generate human-readable output. If you are looking for computer-parsable output, use <b>show-seat</b> instead.</p><p>Added in version 233.</p> <p><b>show-seat</b> [<i>NAME</i>...]</p>
<p>Show properties of one or more seats or the manager itself. If no argument is specified, properties of the manager will be shown. If a seat is specified, properties of the seat are shown. By default, empty properties are suppressed. Use <b>--all</b> to show those too. To select specific properties to show, use <b>--property=</b>. This command is intended to be used whenever computer-parsable output is required. Use <b>seat-status</b> if you are looking for formatted human-readable output.</p><p>Added in version 233.</p> <p><b>attach</b> <i>NAME</i> <i>DEVICE</i>...</p>
<p>Persistently attach one or more devices to a seat. The devices should be specified via device paths in the /sys/ file system. To create a new seat, attach at least one graphics card to a previously unused seat name. Seat names may consist only of a–z, A–Z, 0–9, &quot;-&quot; and &quot;_&quot; and must be prefixed with &quot;seat&quot;. To drop assignment of a device to a specific seat, just reassign it to a different seat, or use <b>flush-devices</b>.</p><p>Added in version 233.</p> <p><b>flush-devices</b></p>
<p>Removes all device assignments previously created with <b>attach</b>. After this call, only automatically generated seats will remain, and all seat hardware is assigned to them.</p>
<p><b>terminate-seat</b> <i>NAME</i>...</p>
<p>Terminates all sessions on a seat. This kills all processes of all sessions on the seat and deallocates all runtime resources attached to them.</p><p>Added in version 233.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-p</b>, <b>--property=</b></p>
<p>When showing session/user/seat properties, limit display to certain properties as specified as argument. If not specified, all set properties are shown. The argument should be a property name, such as &quot;Sessions&quot;. If specified more than once, all properties with the specified names are shown.</p>
<p><b>--value</b></p>
<p>When showing session/user/seat properties, only print the value, and skip the property name and &quot;=&quot;.</p><p>Added in version 230.</p> <p><b>-a</b>, <b>--all</b></p>
<p>When showing session/user/seat properties, show all properties regardless of whether they are set or not.</p>
<p><b>-l</b>, <b>--full</b></p>
<p>Do not ellipsize process tree entries.</p><p>Added in version 198.</p> <p><b>--kill-whom=</b></p>
<p>When used with <b>kill-session</b>, choose which processes to kill. Takes one of &quot;leader&quot; or &quot;all&quot;, to select whether to kill only the leader process of the session or all processes of the session. If omitted, defaults to <b>all</b>.</p><p>Added in version 252.</p> <p><b>-s</b>, <b>--signal=</b></p>
<p>When used with <b>kill-session</b> or <b>kill-user</b>, choose which signal to send to selected processes. Must be one of the well known signal specifiers, such as <b>SIGTERM</b>, <b>SIGINT</b> or <b>SIGSTOP</b>. If omitted, defaults to <b>SIGTERM</b>.</p><p>The special value &quot;help&quot; will list the known values and the program will exit immediately, and the special value &quot;list&quot; will list known values along with the numerical signal numbers and the program will exit immediately.</p> <p><b>-n</b>, <b>--lines=</b></p>
<p>When used with <b>user-status</b> and <b>session-status</b>, controls the number of journal lines to show, counting from the most recent ones. Takes a positive integer argument. Defaults to 10.</p><p>Added in version 219.</p> <p><b>-o</b>, <b>--output=</b></p>
<p>When used with <b>user-status</b> and <b>session-status</b>, controls the formatting of the journal entries that are shown. For the available choices, see <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1). Defaults to &quot;short&quot;.</p><p>Added in version 219.</p> <p><b>-H</b>, <b>--host=</b></p>
<p>Execute the operation remotely. Specify a hostname, or a username and hostname separated by &quot;@&quot;, to connect to. The hostname may optionally be suffixed by a port ssh is listening on, separated by &quot;:&quot;, and then a container name, separated by &quot;/&quot;, which connects directly to a specific container on the specified host. This will use SSH to talk to the remote machine manager instance. Container names may be enumerated with <b>machinectl -H </b><b></b><i>HOST</i>. Put IPv6 addresses in brackets.</p>
<p><b>-M</b>, <b>--machine=</b></p>
<p>Execute operation on a local container. Specify a container name to connect to, optionally prefixed by a user name to connect as and a separating &quot;@&quot; character. If the special string &quot;.host&quot; is used in place of the container name, a connection to the local system is made (which is useful to connect to a specific user's user bus: &quot;--user --machine=lennart@.host&quot;). If the &quot;@&quot; syntax is not used, the connection is made as root user. If the &quot;@&quot; syntax is used either the left hand side or the right hand side may be omitted (but not both) in which case the local user name and &quot;.host&quot; are implied.</p>
<p><b>--no-ask-password</b></p>
<p>Do not query the user for authentication for privileged operations.</p>
<p><b>--no-pager</b></p>
<p>Do not pipe output into a pager.</p>
<p><b>--no-legend</b></p>
<p>Do not print the legend, i.e. column headers and the footer with hints.</p>
<p><b>--json=</b><b></b><i>MODE</i></p>
<p>Shows output formatted as JSON. Expects one of &quot;short&quot; (for the shortest possible output without any redundant whitespace or line breaks), &quot;pretty&quot; (for a pretty version of the same, with indentation and line breaks) or &quot;off&quot; (to turn off JSON output, the default).</p>
<p><b>-j</b></p>
<p>Equivalent to <b>--json=pretty</b> if running on a terminal, and <b>--json=short</b> otherwise.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Querying user status</b></p>
 <pre>$ loginctl user-status
fatima (1005)
           Since: Sat 2016-04-09 14:23:31 EDT; 54min ago
           State: active
        Sessions: 5 *3
            Unit: user-1005.slice
                  ├─user@1005.service
                    ...
                  ├─session-3.scope
                    ...
                  └─session-5.scope
                    ├─3473 login -- fatima
                    └─3515 -zsh
Apr 09 14:40:30 laptop login[2325]: pam_unix(login:session):
                       session opened for user fatima by LOGIN(uid=0)
Apr 09 14:40:30 laptop login[2325]: LOGIN ON tty3 BY fatima</pre> <p>There are two sessions, 3 and 5. Session 3 is a graphical session, marked with a star. The tree of processing including the two corresponding scope units and the user manager unit are shown.</p> <h2>ENVIRONMENT</h2>
<p><i>$SYSTEMD_LOG_LEVEL</i></p>
<p>The maximum log level of emitted messages (messages with a higher log level, i.e. less important ones, will be suppressed). Takes a comma-separated list of values. A value may be either one of (in order of decreasing importance) <b>emerg</b>, <b>alert</b>, <b>crit</b>, <b>err</b>, <b>warning</b>, <b>notice</b>, <b>info</b>, <b>debug</b>, or an integer in the range 0...7. See <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) for more information. Each value may optionally be prefixed with one of <b>console</b>, <b>syslog</b>, <b>kmsg</b> or <b>journal</b> followed by a colon to set the maximum log level for that specific log target (e.g. <b>SYSTEMD_LOG_LEVEL=debug,console:info</b> specifies to log at debug level except when logging to the console which should be at info level). Note that the global maximum log level takes priority over any per target maximum log levels.</p>
<p><i>$SYSTEMD_LOG_COLOR</i></p>
<p>A boolean. If true, messages written to the tty will be colored according to priority.</p><p>This setting is only useful when messages are written directly to the terminal, because <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1) and other tools that display logs will color messages based on the log level on their own.</p> <p><i>$SYSTEMD_LOG_TIME</i></p>
<p>A boolean. If true, console log messages will be prefixed with a timestamp.</p><p>This setting is only useful when messages are written directly to the terminal or a file, because <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1) and other tools that display logs will attach timestamps based on the entry metadata on their own.</p> <p><i>$SYSTEMD_LOG_LOCATION</i></p>
<p>A boolean. If true, messages will be prefixed with a filename and line number in the source code where the message originates.</p><p>Note that the log location is often attached as metadata to journal entries anyway. Including it directly in the message text can nevertheless be convenient when debugging programs.</p> <p><i>$SYSTEMD_LOG_TID</i></p>
<p>A boolean. If true, messages will be prefixed with the current numerical thread ID (TID).</p><p>Note that the this information is attached as metadata to journal entries anyway. Including it directly in the message text can nevertheless be convenient when debugging programs.</p> <p><i>$SYSTEMD_LOG_TARGET</i></p>
<p>The destination for log messages. One of <b>console</b> (log to the attached tty), <b>console-prefixed</b> (log to the attached tty but with prefixes encoding the log level and &quot;facility&quot;, see <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3), <b>kmsg</b> (log to the kernel circular log buffer), <b>journal</b> (log to the journal), <b>journal-or-kmsg</b> (log to the journal if available, and to kmsg otherwise), <b>auto</b> (determine the appropriate log target automatically, the default), <b>null</b> (disable log output).</p>
<p><i>$SYSTEMD_LOG_RATELIMIT_KMSG</i></p>
<p>Whether to ratelimit kmsg or not. Takes a boolean. Defaults to &quot;true&quot;. If disabled, systemd will not ratelimit messages written to kmsg.</p>
<p><i>$SYSTEMD_PAGER</i>, <i>$PAGER</i></p>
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
<p>When <i>$SYSTEMD_PAGERSECURE</i> is not set, systemd tools attempt to automatically figure out if &quot;secure mode&quot; should be enabled and whether the pager supports it. &quot;Secure mode&quot; is enabled if the effective UID is not the same as the owner of the login session, see <b><a href="/docs/linux/man/2-geteuid/">geteuid</a></b>(2) and <b><a href="/docs/linux/man/3-sd_pid_get_owner_uid/">sd_pid_get_owner_uid</a></b>(3), or when running under <b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8) or similar tools (<i>$SUDO_UID</i> is set [1]). In those cases, <i>SYSTEMD_PAGERSECURE=1</i> will be set and pagers which are not known to implement &quot;secure mode&quot; will not be used at all. Note that this autodetection only covers the most common mechanisms to elevate privileges and is intended as convenience. It is recommended to explicitly set <i>$SYSTEMD_PAGERSECURE</i> or disable the pager.</p>
<p>Note that if the <i>$SYSTEMD_PAGER</i> or <i>$PAGER</i> variables are to be honoured, other than to disable the pager, <i>$SYSTEMD_PAGERSECURE</i> must be set too.</p> <p><i>$SYSTEMD_COLORS</i></p>
<p>Takes a boolean argument, or a special value. By default (unset), <b>systemd</b> and related utilities will use colors in their output if possible. If <i>$COLORTERM</i> is set to &quot;truecolor&quot; or &quot;24bit&quot;, 24-bit colors will be enabled, 256 colors otherwise, unless <i>$NO_COLOR</i> or <i>$TERM</i> indicates colors are disabled.</p><p><b>true</b></p>
<p>Same as unset, except that <i>$NO_COLOR</i> is ignored.</p>
<p><b>false</b></p>
<p>The output will be monochrome.</p>
<p>&quot;16&quot;, &quot;256&quot;, &quot;24bit&quot;</p>
<p>Always use the base 16 ANSI colors, 256 colors, or 24 bit color, respectively.</p>
<p>&quot;auto-16&quot;, &quot;auto-256&quot;, &quot;auto-24bit&quot;</p>
<p>Use the given quantity of colours, subject to <i>$TERM</i>, and what the console is connected to.</p> <p><i>$SYSTEMD_URLIFY</i></p>
<p>The value must be a boolean. Controls whether clickable links should be generated in the output for terminal emulators supporting this. This can be specified to override the decision that <b>systemd</b> makes based on <i>$TERM</i> and other conditions.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1), <b>systemd-logind.service</b>(8), <b>logind.conf</b>(5)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>It is recommended for other tools to set and check <i>$SUDO_UID</i> as appropriate, treating it is a common interface.  </dd>
</dl>
