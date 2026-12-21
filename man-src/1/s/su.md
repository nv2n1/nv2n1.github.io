---

title: "su(1)"
name: "su"
section: "1"
letter: "s"
url: "/docs/linux/man/1-su/"
description: "su – run a command with substitute user and group ID"
---

<p>su – run a command with substitute user and group ID</p> <h2>SYNOPSIS</h2>
<pre><code>su [options] [-] [user|UID
    [argument...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>su</b> allows commands to be run with a substitute user and group ID.</p>
<p>When called with no <i>user</i> specified, <b>su</b> defaults to running an interactive shell as <i>root</i>. When <i>user</i> is specified, additional <i>argument</i>s can be supplied, in which case they are passed to the shell.</p>
<p>For backward compatibility, <b>su</b> defaults to not change the current directory and to only set the environment variables <b>HOME</b> and <b>SHELL</b> (plus <b>USER</b> and <b>LOGNAME</b> if the target <i>user</i> is not root). It is recommended to always use the <b>--login</b> option (instead of its shortcut <b>-</b>) to avoid side effects caused by mixing environments.</p>
<p>This version of <b>su</b> uses PAM for authentication, account and session management. Some configuration options found in other <b>su</b> implementations, such as support for a wheel group, have to be configured via PAM.</p>
<p><b>su</b> is mostly designed for unprivileged users, the recommended solution for privileged users (e.g., scripts executed by root) is to use non-set-user-ID command <b><a href="/docs/linux/man/1-runuser/">runuser</a></b>(1) that does not require authentication and provides separate PAM configuration. If the PAM session is not required at all then the recommended solution is to use command <b><a href="/docs/linux/man/1-setpriv/">setpriv</a></b>(1).</p>
<p>Note that <b>su</b> in all cases uses PAM (<b><a href="/docs/linux/man/3-pam_getenvlist/">pam_getenvlist</a></b>(3)) to do the final environment modification. Command-line options such as <b>--login</b> and <b>--preserve-environment</b> affect the environment before it is modified by PAM.</p>
<p>Since version 2.38 <b>su</b> resets process resource limits RLIMIT_NICE, RLIMIT_RTPRIO, RLIMIT_FSIZE, RLIMIT_AS and RLIMIT_NOFILE.</p> <h2>OPTIONS</h2>
<p><b>-c</b>, <b>--command</b> <i>command</i></p>
<p>Pass <i>command</i> to the shell with the <b>-c</b> option. Creates a new session via <b><a href="/docs/linux/man/2-setsid/">setsid</a></b>(2). Refer to <b>--session-command</b> to keep the same session.</p>
<p><b>-f</b>, <b>--fast</b></p>
<p>Pass <b>-f</b> to the shell, which may or may not be useful, depending on the shell.</p>
<p><b>-g</b>, <b>--group</b> <i>group</i></p>
<p>Specify the primary group. This option is available to the root user only.</p>
<p><b>-G</b>, <b>--supp-group</b> <i>group</i></p>
<p>Specify a supplementary group. This option is available to the root user only. The first specified supplementary group is also used as a primary group if the option <b>--group</b> is not specified.</p>
<p><b>-</b>, <b>-l</b>, <b>--login</b></p>
<p>Start the shell as a login shell with an environment similar to a real login.</p><p>Note that on <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)-based systems, a new session may be defined as a real entry point to the system. However, <b>su</b> does not create a real session (by PAM) from this point of view. You need to use tools like <b><a href="/docs/linux/man/1-systemd-run/">systemd-run</a></b>(1) or <b><a href="/docs/linux/man/1-machinectl/">machinectl</a></b>(1) to initiate a complete, real session.</p>
<p><b>su</b> does:</p>

<p>•clear all the environment variables except <b>TERM</b>, <b>COLORTERM</b>, <b>NO_COLOR</b> and variables specified by <b>--whitelist-environment</b></p>

<p>•initialize the environment variables <b>HOME</b>, <b>SHELL</b>, <b>USER</b>, <b>LOGNAME</b>, and <b>PATH</b></p>

<p>•change to the target user’s home directory</p>

<p>•set argv[0] of the shell to '<b>-</b>' in order to make the shell a login shell</p> <p><b>-m</b>, <b>-p</b>, <b>--preserve-environment</b></p>
<p>Preserve the entire environment, i.e., do not set <b>HOME</b>, <b>SHELL</b>, <b>USER</b> or <b>LOGNAME</b>. This option is ignored if the option <b>--login</b> is specified.</p>
<p><b>-P</b>, <b>--pty</b></p>
<p>Create a pseudo-terminal for the session. The independent terminal provides better security as the user does not share a terminal with the original session. Please note security advice about TIOCSTI vulnerability below.</p><p>The entire session can also be moved to the background (e.g., <b>su --pty</b> <b>-</b> <i>user</i> <b>-c</b> <i>application</i> <b>&amp;</b>). If the pseudo-terminal is enabled, then <b>su</b> works as a proxy between the sessions (sync stdin and stdout).</p>
<p>This feature is mostly designed for interactive sessions. If the standard input is not a terminal, but for example a pipe (e.g., <b>echo &quot;date&quot; | su --pty</b>), then the <b>ECHO</b> flag for the pseudo-terminal is disabled to avoid messy output.</p> <p><b>-s</b>, <b>--shell</b> <i>shell</i></p>
<p>Run the specified <i>shell</i> instead of the default. If the target user has a restricted shell (i.e., not listed in <i>/etc/shells</i>), the <b>--shell</b> option and the <b>SHELL</b> environment variables are ignored unless the calling user is root.</p><p>The shell to run is selected according to the following rules, in order:</p>

<p>•the shell specified with <b>--shell</b></p>

<p>•the shell specified in the environment variable <b>SHELL</b>, if the <b>--preserve-environment</b> option is used</p>

<p>•the shell listed in the passwd entry of the target user</p>

<p>•/bin/sh</p> <p><b>--session-command=</b><i>command</i></p>
<p>Same as <b>-c</b>, but do not create a new session. (Discouraged.) Please note security advice about TIOCSTI vulnerability below.</p>
<p><b>-T</b>, <b>--no-pty</b></p>
<p>Do not create a pseudo-terminal, opposite of <b>--pty</b> and <b>-P</b>. Please note security advice about TIOCSTI vulnerability below.</p>
<p><b>-w</b>, <b>--whitelist-environment</b> <i>list</i></p>
<p>Don’t reset the environment variables specified in the comma-separated <i>list</i> when clearing the environment for <b>--login</b>. The whitelist is ignored for the environment variables <b>HOME</b>, <b>SHELL</b>, <b>USER</b>, <b>LOGNAME</b>, and <b>PATH</b>.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>SIGNALS</h2>
<p>Upon receiving either <b>SIGINT</b>, <b>SIGQUIT</b> or <b>SIGTERM</b>, <b>su</b> terminates its child and afterwards terminates itself with the received signal. The child is terminated by <b>SIGTERM</b>, after unsuccessful attempt and 2 seconds of delay the child is killed by <b>SIGKILL</b>.</p> <h2>CONFIG FILES</h2>
<p><b>su</b> reads the <i>/etc/default/su</i> and <i>/etc/login.defs</i> configuration files. The following configuration items are relevant for <b>su</b>:</p>
<p><b>FAIL_DELAY</b> (number)</p>
<p>Delay in seconds in case of an authentication failure. The number must be a non-negative integer.</p>
<p><b>ENV_PATH</b> (string)</p>
<p>Defines the <b>PATH</b> environment variable for a regular user. The default value is <i>/usr/local/bin:/bin:/usr/bin</i>.</p>
<p><b>ENV_ROOTPATH</b> (string), <b>ENV_SUPATH</b> (string)</p>
<p>Defines the <b>PATH</b> environment variable for root. <b>ENV_SUPATH</b> takes precedence. The default value is <i>/usr/local/sbin:/usr/local/bin:/sbin:/bin:/usr/sbin:/usr/bin</i>.</p>
<p><b>ALWAYS_SET_PATH</b> (boolean)</p>
<p>If set to <i>yes</i> and <b>--login</b> and <b>--preserve-environment</b> were not specified <b>su</b> initializes <b>PATH</b>.</p><p>The environment variable <b>PATH</b> may be different on systems where <i>/bin</i> and <i>/sbin</i> are merged into <i>/usr</i>; this variable is also affected by the <b>--login</b> command-line option and the PAM system setting (e.g., <b><a href="/docs/linux/man/8-pam_env/">pam_env</a></b>(8)).</p> <h2>EXIT STATUS</h2>
<p><b>su</b> normally returns the exit status of the command it executed. If the command was killed by a signal, <b>su</b> returns the number of the signal plus 128.</p>
<p>Exit status generated by <b>su</b> itself:</p>
<p>1</p>
<p>Generic error before executing the requested command</p>
<p>126</p>
<p>The requested command could not be executed</p>
<p>127</p>
<p>The requested command was not found</p> <h2>FILES</h2>
<p><i>/etc/pam.d/su</i></p>
<p>default PAM configuration file</p>
<p><i>/etc/pam.d/su-l</i></p>
<p>PAM configuration file if <b>--login</b> is specified</p>
<p><i>/etc/default/su</i></p>
<p>command specific logindef config file</p>
<p><i>/etc/login.defs</i></p>
<p>global logindef config file</p> <h2>SECURITY NOTES</h2>
<p>If <b>su</b> shares a terminal with the original session, it is potentially vulnerable to privilege escalation through TIOCSTI/TIOCLINUX ioctl command injection. There are two built-in ways to prevent this: Either you can use <b>su</b> with the <b>-c</b> option, which starts a new session via <b><a href="/docs/linux/man/2-setsid/">setsid</a></b>(2) without a controlling terminal. Or, if your use case requires a controlling terminal, for example an interactive session, you can instruct <b>su</b> to use a pseudo terminal with the <b>--pty</b> or <b>-P</b> option.</p>
<p>For security reasons, <b>su</b> always logs failed log-in attempts to the <i>btmp</i> file, but it does not write to the <i>lastlog</i> file at all. This solution can be used to control <b>su</b> behavior by PAM configuration. If you want to use the <b><a href="/docs/linux/man/8-pam_lastlog/">pam_lastlog</a></b>(8) module to print warning message about failed log-in attempts then <b><a href="/docs/linux/man/8-pam_lastlog/">pam_lastlog</a></b>(8) has to be configured to update the <i>lastlog</i> file as well. For example by:</p> <p>session required pam_lastlog.so nowtmp <br/>
</p> <h2>HISTORY</h2>
<p>This <b>su</b> command was derived from coreutils' <b>su</b>, which was based on an implementation by David MacKenzie. The util-linux version has been refactored by Karel Zak.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-setpriv/">setpriv</a></b>(1), <b>login.defs</b>(5), <b><a href="/docs/linux/man/5-shells/">shells</a></b>(5), <b><a href="/docs/linux/man/8-pam/">pam</a></b>(8), <b><a href="/docs/linux/man/1-runuser/">runuser</a></b>(1)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>su</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
