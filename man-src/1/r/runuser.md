---

title: "runuser(1)"
name: "runuser"
section: "1"
letter: "r"
url: "/docs/linux/man/1-runuser/"
description: "runuser – run a command with substitute user and group ID"
---

<p>runuser – run a command with substitute user and group ID</p> <h2>SYNOPSIS</h2>
<p>runuser [options] -u user [[--] command [argument...]]</p><p>runuser [options] [-] [user [argument...]]</p><h2>DESCRIPTION</h2>
<p><b>runuser</b> can be used to run commands with a substitute user and group ID. If the option <b>-u</b> is not given, <b>runuser</b> falls back to <b>su</b>-compatible semantics and a shell is executed. The difference between the commands <b>runuser</b> and <b>su</b> is that <b>runuser</b> does not ask for a password (because it may be executed by the root user only) and it uses a different PAM configuration. The command <b>runuser</b> does not have to be installed with set-user-ID permissions.</p>
<p>If the PAM session is not required, then the recommended solution is to use the <b><a href="/docs/linux/man/1-setpriv/">setpriv</a></b>(1) command.</p>
<p>When called without arguments, <b>runuser</b> defaults to running an interactive shell as <i>root</i>.</p>
<p>For backward compatibility, <b>runuser</b> defaults to not changing the current directory and to setting only the environment variables <b>HOME</b> and <b>SHELL</b> (plus <b>USER</b> and <b>LOGNAME</b> if the target <i>user</i> is not root). This version of <b>runuser</b> uses PAM for session management.</p>
<p>Note that <b>runuser</b> in all cases use PAM (<b><a href="/docs/linux/man/3-pam_getenvlist/">pam_getenvlist</a></b>(3)) to do the final environment modification. Command-line options such as <b>--login</b> and <b>--preserve-environment</b> affect the environment before it is modified by PAM.</p>
<p>Since version 2.38 <b>runuser</b> resets process resource limits RLIMIT_NICE, RLIMIT_RTPRIO, RLIMIT_FSIZE, RLIMIT_AS and RLIMIT_NOFILE.</p> <h2>OPTIONS</h2>
<p><b>-c</b>, <b>--command</b>=<i>command</i></p>
<p>Pass <i>command</i> to the shell with the <b>-c</b> option. Creates a new session via <b><a href="/docs/linux/man/2-setsid/">setsid</a></b>(2). Refer to <b>--session-command</b> to keep the same session.</p>
<p><b>-f</b>, <b>--fast</b></p>
<p>Pass <b>-f</b> to the shell, which may or may not be useful, depending on the shell.</p>
<p><b>-g</b>, <b>--group</b>=<i>group</i></p>
<p>The primary group to be used. This option is allowed for the root user only.</p>
<p><b>-G</b>, <b>--supp-group</b>=<i>group</i></p>
<p>Specify a supplementary group. This option is available to the root user only. The first specified supplementary group is also used as a primary group if the option <b>--group</b> is not specified.</p>
<p><b>-</b>, <b>-l</b>, <b>--login</b></p>
<p>Start the shell as a login shell with an environment similar to a real login:</p>
<p>•clears all the environment variables except for <b>TERM</b>, <b>COLORTERM</b>, <b>NO_COLOR</b> and variables specified by <b>--whitelist-environment</b></p>

<p>•initializes the environment variables <b>HOME</b>, <b>SHELL</b>, <b>USER</b>, <b>LOGNAME</b>, and <b>PATH</b></p>

<p>•changes to the target user’s home directory</p>

<p>•sets argv[0] of the shell to '<b>-</b>' in order to make the shell a login shell</p> <p><b>-m</b>, <b>-p</b>, <b>--preserve-environment</b></p>
<p>Preserve the entire environment, i.e., do not set <b>HOME</b>, <b>SHELL</b>, <b>USER</b> or <b>LOGNAME</b>. The option is ignored if the option <b>--login</b> is specified.</p>
<p><b>-P</b>, <b>--pty</b></p>
<p>Create a pseudo-terminal for the session. The independent terminal provides better security as the user does not share a terminal with the original session. Please note security advice about TIOCSTI vulnerability below.</p><p>The entire session can also be moved to the background (e.g., <b>runuser --pty</b> <b>-u</b> <i>user</i> <b>--</b> <i>command</i> <b>&amp;</b>). If the pseudo-terminal is enabled, then <b>runuser</b> works as a proxy between the sessions (sync stdin and stdout).</p>
<p>This feature is mostly designed for interactive sessions. If the standard input is not a terminal, but for example a pipe (e.g., <b>echo &quot;date&quot; | runuser --pty -u</b> <i>user</i>), then the <b>ECHO</b> flag for the pseudo-terminal is disabled to avoid messy output.</p> <p><b>-s</b>, <b>--shell</b>=<i>shell</i></p>
<p>Run the specified <i>shell</i> instead of the default. The shell to run is selected according to the following rules, in order:</p>
<p>•the shell specified with <b>--shell</b></p>

<p>•the shell specified in the environment variable <b>SHELL</b> if the <b>--preserve-environment</b> option is used</p>

<p>•the shell listed in the passwd entry of the target user</p>

<p>•/bin/sh</p><p>If the target user has a restricted shell (i.e., not listed in <i>/etc/shells</i>), then the <b>--shell</b> option and the <b>SHELL</b> environment variables are ignored unless the calling user is root.</p> <p><b>--session-command=</b><i>command</i></p>
<p>Same as <b>-c</b>, but do not create a new session. (Discouraged.) Please note security advice about TIOCSTI vulnerability below.</p>
<p><b>-T</b>, <b>--no-pty</b></p>
<p>Do not create a pseudo-terminal, opposite of <b>--pty</b> and <b>-P</b>. Please note security advice about TIOCSTI vulnerability below.</p>
<p><b>-u</b>, <b>--user</b>=<i>user</i></p>
<p>Run <i>command</i> with the effective user ID and group ID of the user name <i>user</i>.</p>
<p><b>-w</b>, <b>--whitelist-environment</b>=<i>list</i></p>
<p>Don’t reset the environment variables specified in the comma-separated <i>list</i> when clearing the environment for <b>--login</b>. The whitelist is ignored for the environment variables <b>HOME</b>, <b>SHELL</b>, <b>USER</b>, <b>LOGNAME</b>, and <b>PATH</b>.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>CONFIG FILES</h2>
<p><b>runuser</b> reads the <i>/etc/default/runuser</i> and <i>/etc/login.defs</i> configuration files. The following configuration items are relevant for <b>runuser</b>:</p>
<p><b>ENV_PATH</b> (string)</p>
<p>Defines the PATH environment variable for a regular user. The default value is <i>/usr/local/bin:/bin:/usr/bin</i>.</p>
<p><b>ENV_ROOTPATH</b> (string), <b>ENV_SUPATH</b> (string)</p>
<p>Defines the <b>PATH</b> environment variable for root. <b>ENV_SUPATH</b> takes precedence. The default value is <i>/usr/local/sbin:/usr/local/bin:/sbin:/bin:/usr/sbin:/usr/bin</i>.</p>
<p><b>ALWAYS_SET_PATH</b> (boolean)</p>
<p>If set to <i>yes</i> and <b>--login</b> and <b>--preserve-environment</b> were not specified <b>runuser</b> initializes <b>PATH</b>.</p>
<p>The environment variable <b>PATH</b> may be different on systems where <i>/bin</i> and <i>/sbin</i> are merged into <i>/usr</i>; this variable is also affected by the <b>--login</b> command-line option and the PAM system setting (e.g., <b><a href="/docs/linux/man/8-pam_env/">pam_env</a></b>(8)).</p> <h2>EXIT STATUS</h2>
<p><b>runuser</b> normally returns the exit status of the command it executed. If the command was killed by a signal, <b>runuser</b> returns the number of the signal plus 128.</p>
<p>Exit status generated by <b>runuser</b> itself:</p>
<p>1</p>
<p>Generic error before executing the requested command</p>
<p>126</p>
<p>The requested command could not be executed</p>
<p>127</p>
<p>The requested command was not found</p> <h2>FILES</h2>
<p><i>/etc/pam.d/runuser</i></p>
<p>default PAM configuration file</p>
<p><i>/etc/pam.d/runuser-l</i></p>
<p>PAM configuration file if <b>--login</b> is specified</p>
<p><i>/etc/default/runuser</i></p>
<p>runuser specific logindef config file</p>
<p><i>/etc/login.defs</i></p>
<p>global logindef config file</p> <h2>SECURITY NOTES</h2>
<p>If <b>runuser</b> shares a terminal with the original session, it is potentially vulnerable to privilege escalation through TIOCSTI/TIOCLINUX ioctl command injection. There are two built-in ways to prevent this: Either you can use <b>runuser</b> with the <b>-c</b> option, which starts a new session via <b><a href="/docs/linux/man/2-setsid/">setsid</a></b>(2) without a controlling terminal. Or, if your use case requires a controlling terminal, for example an interactive session, you can instruct <b>runuser</b> to use a pseudo terminal with the <b>--pty</b> or <b>-P</b> option.</p> <h2>HISTORY</h2>
<p>This <b>runuser</b> command was derived from coreutils' <b>su</b>, which was based on an implementation by David MacKenzie, and the Fedora <b>runuser</b> command by Dan Walsh.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-setpriv/">setpriv</a></b>(1), <b><a href="/docs/linux/man/1-su/">su</a></b>(1), <b>login.defs</b>(5), <b><a href="/docs/linux/man/5-shells/">shells</a></b>(5), <b><a href="/docs/linux/man/8-pam/">pam</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>runuser</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
