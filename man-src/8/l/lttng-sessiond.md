---
title: "lttng-sessiond(8)"
name: "lttng-sessiond"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lttng-sessiond/"
description: "lttng-sessiond – LTTng session daemon"
---

<p>lttng-sessiond – LTTng session daemon</p> <h2>SYNOPSIS</h2>
<pre><code>lttng-sessiond [--background | --daemonize] [--sig-parent]
               [--config=PATH] [--group=GROUP] [--load=PATH]
               [--default-trace-format=(ctf-1.8 | ctf-2)]
               [--agent-tcp-port=PORT] [--pidfile=PATH]
               [--apps-sock=PATH] [--client-sock=PATH]
               [--no-kernel | [--kmod-probes=PROBE[,PROBE]...]
                              [--extra-kmod-probes=PROBE[,PROBE]...]
                              [--kconsumerd-err-sock=PATH]
                              [--kconsumerd-cmd-sock=PATH]]
               [--ustconsumerd32-err-sock=PATH]
               [--ustconsumerd64-err-sock=PATH]
               [--ustconsumerd32-cmd-sock=PATH]
               [--ustconsumerd64-cmd-sock=PATH]
               [--consumerd32-path=PATH] [--consumerd32-libdir=PATH]
               [--consumerd64-path=PATH] [--consumerd64-libdir=PATH]
               [--event-notifier-error-buffer-size-kernel=SLOTS]
               [--event-notifier-error-buffer-size-userspace=SLOTS]
               [--quiet | [--verbose]... [--verbose-consumer]]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>Linux Trace Toolkit: next generation</i> &lt;https://lttng.org/&gt; is an open-source software package used for correlated tracing of the Linux kernel, user applications, and user libraries.</p>
<p>LTTng consists of Linux kernel modules (for Linux kernel tracing) and dynamically loaded libraries (for user application and library tracing).</p>
<p>An LTTng session daemon, <b>lttng-sessiond</b>, is a program which:</p>

<p>•Manages recording sessions (see <b>lttng-concepts</b>(7) to learn more about recording sessions).</p>

<p>•Controls the various components (like tracers and consumer daemons) of LTTng.</p>

<p>•Sends asynchronous notifications to user applications.</p>
<p>A session daemon receives commands from the <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1) command-line tool, as well as from any user application linked with the LTTng control library (<b>liblttng-ctl</b>).</p>
<p>Each Unix user may have its own independent running session daemon. However, the <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1) tool must connect to the session daemon of the <b>root</b> user (the root session daemon) to control Linux kernel tracing.</p>
<p>When you start <b>lttng-sessiond</b> as the <b>root</b> Unix user, a non-root Unix user can connect to it if it’s part of the Unix tracing group. By default, the name of the tracing group is <b>tracing</b>. Override the tracing group name with the <b>--group</b> option.</p>
<p>See the “Session daemon connection” section of <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1) to learn how a user application connects to a session daemon.</p>
<p>A session daemon manages trace data consumer daemons, spawning them when necessary. You do NOT need to manage the consumer daemons yourself.</p>
<p>By default, <b>lttng-sessiond</b> doesn’t start as a daemon. Make it a daemon with the <b>--daemonize</b> or <b>--background</b> option. With those options, <b>lttng-sessiond</b> ensures the daemon is ready to receive client commands before it exits. Make <b>lttng-sessiond</b> write its process ID to a file with the <b>--pidfile</b> option.</p>
<p><b>Note</b> <br/>
</p> <p>The LTTng project recommends that you start the session daemon at boot time for stable and long-term tracing.</p>
 <p><b>Note</b> <br/>
</p> <p>For an unprivileged Unix user running <b>lttng-sessiond</b>, the maximum number of file descriptors per process is usually 1024. This limits the number of traceable applications, since, for each instrumented application, there are two file descriptors per CPU as well as one socket for bidirectional communication.</p>
<p>For the <b>root</b> user, the limit is usually 65,535.</p>
 <h3>Daemon configuration</h3>
<p>When you run <b>lttng-sessiond</b>, it configures itself from, in this order:</p>

<p>1.The INI configuration file <b>/etc/lttng/lttng.conf</b>, if any.</p>

<p>2.The INI configuration file <b>$LTTNG_HOME/.lttng/lttng.conf</b>, if any.</p><p><b>$LTTNG_HOME</b> defaults to <b>$HOME</b>.</p> 
<p>3.With the <b>--config</b>=<i>PATH</i> option: the INI configuration file <i>PATH</i>.</p>

<p>4.The command-line options.</p>
<p>Each step can override a previous configuration property.</p>
<p>In INI configuration files, the session daemon only reads the properties under the <b>sessiond</b> INI section. Each INI property is:</p>
<p>Key</p>
<p>The long name of a command-line option to set (see the “OPTIONS” section below).</p>
<p>Value</p> <p>The selected command-line option accepts an argument</p>
<p>Option argument (string).</p>
<p>The selected command-line option is a switch</p> <p><b>true</b>, <b>yes</b>, <b>on</b></p>
<p>Enable the option.</p>
<p><b>false</b>, <b>no</b>, <b>off</b></p>
<p>Disable the option.</p> <p>INI configuration file example:</p>
 <pre>[sessiond]
daemonize=yes
default-trace-format=ctf-1.8
extra-kmod-probes=my-driver,other-module</pre> <h3>Recording session configuration loading</h3>
<p>When the session daemon starts, it loads recording session configurations from:</p>
<p>Without the <b>--load</b> option</p>
<p>In this order:</p>
<p>1.All the files in <b>$LTTNG_HOME/.lttng/sessions/auto</b>.</p><p><b>$LTTNG_HOME</b> defaults to <b>$HOME</b>.</p> 
<p>2.All the files in <b>/etc/lttng/sessions/auto</b>.</p>
<p><b>lttng-sessiond</b> only loads recording session configuration files from the directories above if its UID and their UID are the same.</p> <p>With the <b>--load</b>=<i>PATH</i> option</p> <p><i>PATH</i> is a directory</p>
<p>All the files in <i>PATH</i>.</p>
<p><i>PATH</i> is a file</p>
<p>The file <i>PATH</i>.</p> <h2>OPTIONS</h2> <h3>General daemon configuration</h3>
<p><b>-b</b>, <b>--background</b></p>
<p>Start as a Unix daemon, but keep file descriptors (console) open.</p><p>With this option, <b>lttng-sessiond</b> ensures the daemon is ready to receive client commands before it exits.</p>
<p>Use the <b>--daemonize</b> option instead to close the file descriptors.</p> <p><b>-f</b> <i>PATH</i>, <b>--config</b>=<i>PATH</i></p>
<p>Configure the daemon using the INI configuration file <i>PATH</i> in addition to the default configuration files and the command-line options.</p><p>See the “Daemon configuration” section above.</p> <p><b>-d</b>, <b>--daemonize</b></p>
<p>Start as a Unix daemon and close file descriptors (console).</p><p>With this option, <b>lttng-sessiond</b> ensures the daemon is ready to receive client commands before it exits.</p>
<p>Use the <b>--background</b> option instead to keep the file descriptors open.</p> <p><b>--default-trace-format</b>=<i>FORMAT</i></p>
<p>Set the default trace format of recording sessions to <i>FORMAT</i>.</p><p><i>FORMAT</i> is one of:</p>
<p><b>ctf-1.8</b></p>
<p>CTF 1.8 &lt;https://diamon.org/ctf/v1.8.3/&gt; (legacy).</p>
<p><b>ctf-2</b></p>
<p>CTF 2 &lt;https://diamon.org/ctf/&gt; (preferred).</p>
<p>When a user application creates a recording session using the <b>lttng-create</b>(1) command or the liblttng-ctl API without explicitly specifying a trace format, <b>lttng-sessiond</b> uses <i>FORMAT</i>.</p>
<p>Default: <b>ctf-2</b>.</p>
<p>See also the <b>LTTNG_SESSIOND_DEFAULT_TRACE_FORMAT</b> environment variable.</p> <p><b>-g</b> <i>GROUP</i>, <b>--group</b>=<i>GROUP</i></p>
<p>Set the Unix tracing group to <i>GROUP</i> instead of <b>tracing</b>.</p><p>This option is only meaningful when the <b>root</b> Unix user starts <b>lttng-sessiond</b>.</p>
<p>Members of the Unix tracing group may connect to the root session daemon and, therefore, control LTTng kernel tracing.</p> <p><b>-l</b> <i>PATH</i>, <b>--load</b>=<i>PATH</i></p>
<p>Load recording session configurations from <i>PATH</i>, either a directory or a file, instead of loading them from the default search directories.</p><p>See the “Recording session configuration loading” section above.</p> <p><b>-p</b> <i>PATH</i>, <b>--pidfile</b>=<i>PATH</i></p>
<p>Write the process ID (PID) of the <b>lttng-sessiond</b> process to <i>PATH</i>.</p><p>Such a file contains the textual PID (decimal) followed with a newline.</p> <p><b>-S</b>, <b>--sig-parent</b></p>
<p>Send the <b>USR1</b> signal to the parent process to notify readiness.</p><p>You can also use the <b>--daemonize</b> or <b>--background</b> option, in which case <b>lttng-sessiond</b> ensures the daemon is ready to receive client commands before it exits.</p> <h3>Linux kernel tracing</h3>
<p>At most one of:</p>
<p><b>--extra-kmod-probes</b>=<i>PROBE</i>[,<i>PROBE</i>]...</p>
<p>For each <i>PROBE</i> argument, load the LTTng kernel probe module named <b>lttng-probe-</b><i>PROBE</i><b>.ko</b>, in addition to loading the default LTTng kernel probe modules.</p><p>See also the <b>LTTNG_EXTRA_KMOD_PROBES</b> environment variable.</p> <p><b>--kmod-probes</b>=<i>PROBE</i>[,<i>PROBE</i>]...</p>
<p>Only load, for each <i>PROBE</i> argument, the LTTng kernel probe module named <b>lttng-probe-</b><i>PROBE</i><b>.ko</b>, instead of loading the default LTTng kernel probe modules.</p><p>See also the <b>LTTNG_KMOD_PROBES</b> environment variable.</p> <p><b>--no-kernel</b></p>
<p>Disable Linux kernel tracing.</p> <h3>Paths and ports</h3>
<p><b>--agent-tcp-port</b>=<i>PORT</i></p>
<p>Listen on TCP port <i>PORT</i> for agent application registration instead of a port within the range [5345, 5354]).</p>
<p><b>-a</b> <i>PATH</i>, <b>--apps-sock</b>=<i>PATH</i></p>
<p>Set the application Unix socket path to <i>PATH</i>.</p><p>This option sets the application Unix socket path even if you set the <b>LTTNG_UST_CTL_PATH</b> environment variable.</p> <p><b>-c</b> <i>PATH</i>, <b>--client-sock</b>=<i>PATH</i></p>
<p>Set the client Unix socket path to <i>PATH</i>.</p>
<p><b>--consumerd32-libdir</b>=<i>PATH</i></p>
<p>Set the 32-bit consumer daemon library directory to <i>PATH</i>.</p><p>See also the <b>LTTNG_CONSUMERD32_LIBDIR</b> environment variable.</p> <p><b>--consumerd32-path</b>=<i>PATH</i></p>
<p>Set the 32-bit consumer daemon binary path to <i>PATH</i>.</p><p>See also the <b>LTTNG_CONSUMERD32_BIN</b> environment variable.</p> <p><b>--consumerd64-libdir</b>=<i>PATH</i></p>
<p>Set the 64-bit consumer daemon library directory to <i>PATH</i>.</p><p>See also the <b>LTTNG_CONSUMERD64_LIBDIR</b> environment variable.</p> <p><b>--consumerd64-path</b>=<i>PATH</i></p>
<p>Set the 64-bit consumer daemon binary path to <i>PATH</i>.</p><p>See also the <b>LTTNG_CONSUMERD64_BIN</b> environment variable.</p> <p><b>--kconsumerd-cmd-sock</b>=<i>PATH</i></p>
<p>Set the command Unix socket path of the Linux kernel consumer daemon to <i>PATH</i>.</p>
<p><b>--kconsumerd-err-sock</b>=<i>PATH</i></p>
<p>Set the error Unix socket path of the Linux kernel consumer daemon to <i>PATH</i>.</p>
<p><b>--ustconsumerd32-cmd-sock</b>=<i>PATH</i></p>
<p>Set the Unix socket path of the 32-bit consumer daemon command to <i>PATH</i>.</p>
<p><b>--ustconsumerd64-cmd-sock</b>=<i>PATH</i></p>
<p>Set the Unix socket path of the 64-bit consumer daemon command to <i>PATH</i>.</p>
<p><b>--ustconsumerd32-err-sock</b>=<i>PATH</i></p>
<p>Set the Unix socket path of the 32-bit consumer daemon error to <i>PATH</i>.</p>
<p><b>--ustconsumerd64-err-sock</b>=<i>PATH</i></p>
<p>Set the Unix socket path of the 64-bit consumer daemon error to <i>PATH</i>.</p> <h3>Buffer size of event notifier error counters</h3>
<p><b>--event-notifier-error-buffer-size-kernel</b>=<i>SLOTS</i></p>
<p>Set the size of the kernel event notifier error counter buffers to <i>SLOTS</i> slots.</p>
<p><b>--event-notifier-error-buffer-size-userspace</b>=<i>SLOTS</i></p>
<p>Set the size of the user space event notifier error counter buffers to <i>SLOTS</i> slots.</p>
<p>As of LTTng 2.15.1, a <i>slot</i> is a 32-bit counter, but this may change in the future.</p> <h3>Verbosity</h3>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Suppress all messages, including warnings and errors.</p><p>You may NOT use this option with the <b>--verbose</b> and <b>--verbose-consumer</b> options.</p> <p><b>-v</b>, <b>--verbose</b></p>
<p>Increase verbosity.</p><p>Specify this option up to three times to get more levels of verbosity.</p>
<p>You may NOT use this option with the <b>--quiet</b> option.</p> <p><b>--verbose-consumer</b></p>
<p>Increase the verbosity of the consumer daemons which this session daemon spawns.</p><p>You may NOT use this option with the <b>--quiet</b> option.</p> <h3>Program information</h3>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help.</p><p>This option attempts to launch <b>/usr/bin/man</b> to view this manual page. Override the manual pager path with the <b>LTTNG_MAN_BIN_PATH</b> environment variable.</p> <p><b>--list-options</b></p>
<p>List available command options and quit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Show version and quit.</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success</p>
<p><b>1</b></p>
<p>Error</p>
<p><b>3</b></p>
<p>Fatal error</p> <h2>ENVIRONMENT</h2>
<p><b>LTTNG_ABORT_ON_ERROR</b></p>
<p>Set to <b>1</b> to abort the process after the first error is encountered.</p>
<p><b>LTTNG_APP_SOCKET_TIMEOUT</b></p>
<p>Timeout (in seconds) of the application socket when sending/receiving commands.</p><p>After this period of time, <b>lttng-sessiond</b> unregisters the application.</p>
<p>Set to <b>0</b> or <b>-1</b> to set an infinite timeout.</p>
<p>Default: <b>5</b>.</p> <p><b>LTTNG_CONSUMERD32_BIN</b></p>
<p>32-bit consumer daemon binary path.</p><p>The <b>--consumerd32-path</b> option overrides this environment variable.</p> <p><b>LTTNG_CONSUMERD32_LIBDIR</b></p>
<p>32-bit consumer daemon library directory path.</p><p>The <b>--consumerd32-libdir</b> option overrides this environment variable.</p> <p><b>LTTNG_CONSUMERD64_BIN</b></p>
<p>64-bit consumer daemon binary path.</p><p>The <b>--consumerd64-path</b> option overrides this environment variable.</p> <p><b>LTTNG_CONSUMERD64_LIBDIR</b></p>
<p>64-bit consumer daemon library directory path.</p><p>The <b>--consumerd64-libdir</b> option overrides this environment variable.</p> <p><b>LTTNG_DEBUG_NOCLONE</b></p>
<p>Set to <b>1</b> to disable the use of <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2)/<b><a href="/docs/linux/man/2-fork/">fork</a></b>(2).</p><p>Setting this environment variable is considered insecure, but it’s required to allow debuggers to work with <b>lttng-sessiond</b> on some operating systems.</p> <p><b>LTTNG_EXTRA_KMOD_PROBES</b></p>
<p>Extra LTTng kernel probe modules to load.</p><p>See the <b>--extra-kmod-probes</b> option which overrides this environment variable.</p> <p><b>LTTNG_KMOD_PROBES</b></p>
<p>Exclusive LTTng kernel probe modules to load.</p><p>See the <b>--kmod-probes</b> option which overrides this environment variable.</p> <p><b>LTTNG_NETWORK_SOCKET_TIMEOUT</b></p>
<p>Socket connection, receive, and send timeout (milliseconds).</p><p>Set to <b>0</b> or <b>-1</b> to use the timeout of the operating system (default).</p> <p><b>LTTNG_RUNDIR</b></p>
<p>The directory containing the control files instead of:</p><p>Session daemon of the <b>root</b> user (root session daemon)</p>
<p>The value of the <b>--with-lttng-system-rundir</b> option when configuring the build of the project (<b>/var/run/lttng</b> by default).</p>
<p>Other session daemon</p>
<p><b>$LTTNG_HOME/.lttng</b></p>
<p>This environment variable is particularly useful to run multiple root session daemons.</p> <p><b>LTTNG_SESSION_CONFIG_XSD_PATH</b></p>
<p>Recording session configuration XML schema definition (XSD) path.</p>
<p><b>LTTNG_SESSIOND_DEFAULT_TRACE_FORMAT</b></p>
<p>Default trace format of recording sessions.</p><p>The value is either <b>ctf-1.8</b> or <b>ctf-2</b>.</p>
<p><b>Note</b> <br/>
</p>
<p>The <b>--default-trace-format</b> option overrides this environment variable.</p> <p><b>LTTNG_UST_CTL_PATH</b></p>
<p>Colon-delimited paths of the directories where <b>lttng-sessiond</b> places:</p>
<p>•The application registration Unix socket.</p><p><b>Note</b> <br/>
</p>
<p>The <b>--apps-sock</b> option overrides this specific path.</p> 
<p>•The &quot;wait&quot; shared memory files to wake up instrumented applications that are waiting for a session daemon to start.</p>

<p>•The agent port file.</p><p>This file contains the TCP port the agents must connect to to enable LTTng tracing.</p> <p>Any such directory must exist when you start <b>lttng-sessiond</b>.</p>
<p>As of LTTng 2.15.1:</p>

<p>•<b>lttng-sessiond</b> ignores any path after the first colon (<b>:</b>) and prints a warning.</p>

<p>•You cannot escape a colon within a specific path.</p>
<p>When tracing an application, start it with the <b>LTTNG_UST_APP_PATH</b> environment variable set to the same value as this environment variable.</p>
<p>If not set, the default directory path is the effective control file directory (see the <b>LTTNG_RUNDIR</b> environment variable).</p> <h2>FILES</h2>
<p><b>$LTTNG_HOME/.lttng</b></p>
<p>Unix user’s LTTng runtime and configuration directory.</p>
<p><b>$LTTNG_HOME/lttng-traces</b></p>
<p>Default output directory of LTTng traces in local and snapshot modes.</p><p>Override this path with the <b>--output</b> option of the <b>lttng-create</b>(1) command.</p> <p><b>$LTTNG_HOME/.lttng/sessions/auto</b></p>
<p>Directory from which <b>lttng-sessiond</b> loads Unix user recording session configurations when starting.</p><p>See the “Recording session configuration loading” section above to learn more.</p> <p><b>/etc/lttng/sessions/auto</b></p>
<p>Directory from which <b>lttng-sessiond</b> loads system-wide recording session configurations when starting.</p><p>See the “Recording session configuration loading” section above to learn more.</p> <p><b>$LTTNG_HOME/.lttng/lttng.conf</b></p>
<p>Unix user’s LTTng daemon INI configuration file.</p><p>See the “Daemon configuration” section above to learn more.</p> <p><b>/etc/lttng/lttng.conf</b></p>
<p>System-wide LTTng daemon INI configuration file.</p><p>See the “Daemon configuration” section above to learn more.</p> <p><b>Note</b> <br/>
</p> <p><b>$LTTNG_HOME</b> defaults to <b>$HOME</b>.</p>
 <h2>RESOURCES</h2>
<p>•LTTng project website &lt;https://lttng.org&gt;</p>

<p>•LTTng documentation &lt;https://lttng.org/docs&gt;</p>

<p>•LTTng bug tracker &lt;https://bugs.lttng.org&gt;</p>

<p>•Git repositories &lt;https://git.lttng.org&gt;</p>

<p>•GitHub organization &lt;https://github.com/lttng&gt;</p>

<p>•Continuous integration &lt;https://ci.lttng.org/&gt;</p>

<p>•Mailing list &lt;https://lists.lttng.org/&gt; for support and development: <b>lttng-dev@lists.lttng.org</b></p>

<p>•IRC channel &lt;irc://irc.oftc.net/lttng&gt;: <b>#lttng</b> on <b>irc.oftc.net</b></p>

<p>•Mastodon &lt;https://mastodon.social/@lttng&gt;</p> <h2>COPYRIGHT</h2>
<p>This program is part of the LTTng-tools project.</p>
<p>LTTng-tools is distributed under the GNU General Public License version 2 &lt;http://www.gnu.org/licenses/old-licenses/gpl-2.0.en.html&gt;. See the <b>LICENSE</b> &lt;https://github.com/lttng/lttng-tools/blob/master/LICENSE&gt; file for details.</p> <h2>THANKS</h2>
<p>Special thanks to Michel Dagenais and the DORSAL laboratory &lt;http://www.dorsal.polymtl.ca/&gt; at École Polytechnique de Montréal for the LTTng journey.</p>
<p>Also thanks to the Ericsson teams working on tracing which helped us greatly with detailed bug reports and unusual test cases.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1), <b>lttng-concepts</b>(7)</p>
