---
title: "lttng-relayd(8)"
name: "lttng-relayd"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lttng-relayd/"
description: "lttng-relayd – LTTng relay daemon"
---

<p>lttng-relayd – LTTng relay daemon</p> <h2>SYNOPSIS</h2>
<pre><code>lttng-relayd [--background | --daemonize] [--config=PATH]
             [--control-port=URL] [--data-port=URL] [--fd-pool-size=COUNT]
             [--live-port=URL] [--dynamic-port-allocation] [--output=DIR]
             [--group=GROUP] [--verbose]... [--working-directory=DIR]
             [--group-output-by-host | --group-output-by-session] [--disallow-clear]
             [--pid-file=PATH] [--sig-parent]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>Linux Trace Toolkit: next generation</i> &lt;https://lttng.org/&gt; is an open-source software package used for correlated tracing of the Linux kernel, user applications, and user libraries.</p>
<p>LTTng consists of Linux kernel modules (for Linux kernel tracing) and dynamically loaded libraries (for user application and library tracing).</p>
<p>An LTTng relay daemon, <b>lttng-relayd</b>, is a program which receives trace data from (possibly remote) LTTng session/consumer daemons and which writes it to the local file system. The relay daemon also accepts LTTng live connections from compatible readers (for example, <b>babeltrace2</b>(1)); this is the recommended approach to read trace data while the remote recording session is active.</p>
<p>By default, a relay daemon listens on all network interfaces to receive trace data, but only on <b>localhost</b> for LTTng live connections. Override the listening URLs with the <b>--control-port</b>, <b>--data-port</b>, and <b>--live-port</b> options (see the “URL format” section below). For example, use the <b>--live-port</b>=<b>tcp://0.0.0.0:5344</b> option to make a relay daemon listen to LTTng live connections on all network interfaces.</p>
<p>Once LTTng has completely sent a trace to a relay daemon <i>RD</i>, any LTTng trace reader can read the trace located on the local file system of <i>RD</i>.</p>
<p>By default, <b>lttng-relayd</b> doesn’t start as a daemon. Make it a daemon with the <b>--daemonize</b> or <b>--background</b> option. With those options, <b>lttng-relayd</b> ensures the daemon is listening to incoming connections before it exits. Make <b>lttng-relayd</b> write its process ID to a file with the <b>--pid-file</b> option.</p> <h3>Daemon configuration</h3>
<p>When you run <b>lttng-relayd</b>, it configures itself from, in this order:</p>

<p>1.The INI configuration file <b>/etc/lttng/lttng.conf</b>, if any.</p>

<p>2.The INI configuration file <b>$LTTNG_HOME/.lttng/lttng.conf</b>, if any.</p><p><b>$LTTNG_HOME</b> defaults to <b>$HOME</b>.</p> 
<p>3.With the <b>--config</b>=<i>PATH</i> option: the INI configuration file <i>PATH</i>.</p>

<p>4.The command-line options.</p>
<p>Each step can override a previous configuration property.</p>
<p>In INI configuration files, the session daemon only reads the properties under the <b>relayd</b> INI section. Each INI property is:</p>
<p>Key</p>
<p>The long name of a command-line option to set (see the “OPTIONS” section below).</p>
<p>Value</p> <p>The selected command-line option accepts an argument</p>
<p>Option argument (string).</p>
<p>The selected command-line option is a switch</p> <p><b>true</b>, <b>yes</b>, <b>on</b></p>
<p>Enable the option.</p>
<p><b>false</b>, <b>no</b>, <b>off</b></p>
<p>Disable the option.</p> <p>INI configuration file example:</p>
 <pre>[relayd]
daemonize=yes
live-port=tcp://0.0.0.0:4567
disallow-clear=yes</pre> <h3>Output directory</h3>
<p>The relay daemon uses different output path patterns depending on:</p>

<p>•Its configuration.</p><p>See the “Daemon configuration” section above.</p> 
<p>•The recording session configuration of the connected peer.</p>

<p>•The LTTng session daemon (see <b><a href="/docs/linux/man/8-lttng-sessiond/">lttng-sessiond</a></b>(8)) version of the connected peer.</p>
<p>Consider the following variables:</p>
<p><i>BASE</i></p>
<p>Base output directory: <b>$LTTNG_HOME/lttng-traces</b> (<b>$LTTNG_HOME</b> defaults to <b>$HOME</b>) or the argument of the <b>--output</b> option.</p>
<p><i>HOSTNAME</i></p>
<p>Hostname of the connected peer.</p>
<p><i>SESSION</i></p>
<p>Recording session name.</p>
<p><i>DATETIME</i></p>
<p>Unique recording session date/time.</p>
<p><i>TRACEDIR</i></p>
<p>Custom trace directory path (<i>TRACEDIR</i> part of the argument of the <b>--set-url</b> option of the <b>lttng-create</b>(1) command, if any).</p>
<p><i>SESSIONDV</i></p>
<p>The version of the LTTng session daemon of the connected peer.</p>
<p>The relay daemon output path patterns are:</p>
<p>With the <b>--group-output-by-host</b> option (hostname grouping)</p> <p>Without a custom trace directory</p>  <pre><i>BASE</i>/<i>HOSTNAME</i>/<i>SESSION</i>-<i>DATETIME</i></pre> <p>With a custom trace directory</p>  <pre><i>BASE</i>/<i>HOSTNAME</i>/<i>TRACEDIR</i></pre> <p>With the <b>--group-output-by-session</b> option (recording session grouping)</p> <p>Without a custom trace directory</p> <p><i>SESSIONDV</i> is at least 2.4</p>  <pre><i>BASE</i>/<i>SESSION</i>/<i>HOSTNAME</i>-<i>DATETIME</i></pre> <p>Otherwise</p>
<p>Defaults to the hostname grouping pattern:</p> <pre><i>BASE</i>/<i>HOSTNAME</i>/<i>SESSION</i>-<i>DATETIME</i></pre> <p>With a custom trace directory</p> <p><i>SESSIONDV</i> is at least 2.4</p>  <pre><i>BASE</i>/<i>SESSION</i>/<i>HOSTNAME</i>-<i>DATETIME</i>/<i>TRACEDIR</i></pre> <p>Otherwise</p>
<p>Defaults to the hostname grouping pattern:</p> <pre><i>BASE</i>/<i>HOSTNAME</i>/<i>TRACEDIR</i></pre> <h3>URL format</h3>
<p>The argument of the <b>--control-port</b>=<i>URL</i>, <b>--data-port</b>=<i>URL</i>, and <b>--live-port</b>=<i>URL</i> options is an URL.</p>
<p>The format of <i>URL</i> is:</p>
 <pre>tcp://(<i>HOST</i> | <i>IPADDR</i>):<i>PORT</i></pre> <p>with:</p>
<p>(<i>HOST</i> | <i>IPADDR</i>)</p>
<p>Binding hostname or IP address.</p><p>IPv6 address must be enclosed in square brackets (<b>[</b> and <b>]</b>); see RFC 2732 &lt;https://www.ietf.org/rfc/rfc2732.txt&gt;.</p> <p><i>PORT</i></p>
<p>TCP port.</p><p>If this value is <b>0</b> and the <b>--dynamic-port-allocation</b> option is set, then the operating system assigns a port number itself.</p> <h2>OPTIONS</h2> <h3>General daemon configuration</h3>
<p><b>-b</b>, <b>--background</b></p>
<p>Start as a Unix daemon, but keep file descriptors (console) open.</p><p>With this option, <b>lttng-relayd</b> ensures the daemon is listening to incoming connections before it exits.</p>
<p>Use the <b>--daemonize</b> option instead to close the file descriptors.</p> <p><b>-f</b> <i>PATH</i>, <b>--config</b>=<i>PATH</i></p>
<p>Configure the daemon using the INI configuration file <i>PATH</i> in addition to the default configuration files and the command-line options.</p><p>See the “Daemon configuration” section above.</p> <p><b>-d</b>, <b>--daemonize</b></p>
<p>Start as a Unix daemon and close file descriptors (console).</p><p>With this option, <b>lttng-relayd</b> ensures the daemon is listening to incoming connections before it exits.</p>
<p>Use the <b>--background</b> option instead to keep the file descriptors open.</p> <p><b>-x</b>, <b>--disallow-clear</b></p>
<p>Disallow clearing operations (see <b>lttng-clear</b>(1)).</p><p>See also the <b>LTTNG_RELAYD_DISALLOW_CLEAR</b> environment variable.</p> <p><b>--dynamic-port-allocation</b></p>
<p>Let the operating system assign the control, data, and live ports if their respective option is missing (<b>--control-port</b>, <b>--data-port</b>, and <b>--live-port</b>) or if their port number part is <b>0</b>.</p><p>With this option, <b>lttng-relayd</b> writes the <b>control.port</b>, <b>data.port</b>, and <b>live.port</b> files, as needed, to its runtime and configuration directory (<b>$LTTNG_HOME/.lttng</b>). Such a port file contains the textual port number (decimal) followed with a newline.</p> <p><b>--fd-pool-size</b>=<i>SIZE</i></p>
<p>Set the size of the file descriptor pool to <i>SIZE</i> file descriptors.</p><p><i>SIZE</i> is the maximum number of file descriptors that the relay daemon may keep open simultaneously.</p>
<p>Default: the soft <b>RLIMIT_NOFILE</b> resource limit of the process (see <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2)).</p> <p><b>-g</b> <i>GROUP</i>, <b>--group</b>=<i>GROUP</i></p>
<p>Set the Unix tracing group to <i>GROUP</i> instead of <b>tracing</b>.</p><p>This option is only meaningful when the <b>root</b> Unix user starts <b>lttng-relayd</b>.</p>
<p>Members of the Unix tracing group may connect to the health check socket of the relay daemon.</p>
<p>See also the <b>LTTNG_RELAYD_HEALTH</b> environment variable.</p> <p><b>-P</b> <i>PATH</i>, <b>--pid-file</b>=<i>PATH</i></p>
<p>Write the process ID (PID) of the <b>lttng-relayd</b> process to <i>PATH</i>.</p><p>Such a file contains the textual PID (decimal) followed with a newline.</p>
<p><b>lttng-relayd</b> doesn’t use this file and removes it when it exits.</p> <p><b>-S</b>, <b>--sig-parent</b></p>
<p>Send the <b>USR1</b> signal to the parent process to notify readiness.</p><p>You can also use the <b>--daemonize</b> or <b>--background</b> option, in which case <b>lttng-relayd</b> ensures the daemon is ready to receive client commands before it exits.</p> <p><b>-v</b>, <b>--verbose</b></p>
<p>Increase verbosity.</p><p>Specify this option up to three times to get more levels of verbosity.</p> <p><b>-w</b> <i>DIR</i>, <b>--working-directory</b>=<i>DIR</i></p>
<p>Set the working directory of the processes the relay daemon creates to <i>DIR</i>.</p><p>See also the <b>LTTNG_RELAYD_WORKING_DIRECTORY</b> environment variable.</p> <h3>Output</h3>
<p>See the “Output directory” section above to learn more.</p>
<p><b>-p</b>, <b>--group-output-by-host</b></p>
<p>Group the written trace directories by hostname.</p><p>As of LTTng 2.15.1, this is the default output grouping strategy, but this may change in the future.</p> <p><b>-s</b>, <b>--group-output-by-session</b></p>
<p>Group the written trace directories by recording session name instead of by hostname.</p>
<p><b>-o</b> <i>DIR</i>, <b>--output</b>=<i>DIR</i></p>
<p>Set the base output directory of the written trace directories to <i>DIR</i>.</p> <h3>Ports</h3>
<p>See the “URL format” section above to learn more about the syntax of the <i>URL</i> argument of the following options.</p>
<p>For the following options: if the <b>--dynamic-port-allocation</b> option is set and the port option is either missing or the port number part of <i>URL</i> is <b>0</b>, then the operating system assigns a port number itself.</p>
<p><b>-C</b> <i>URL</i>, <b>--control-port</b>=<i>URL</i></p>
<p>Listen to control data on URL <i>URL</i>.</p><p>Default: <b>tcp://0.0.0.0:5342</b>.</p> <p><b>-D</b> <i>URL</i>, <b>--data-port</b>=<i>URL</i></p>
<p>Listen to trace data on URL <i>URL</i>.</p><p>Default: <b>tcp://0.0.0.0:5343</b>.</p> <p><b>-L</b> <i>URL</i>, <b>--live-port</b>=<i>URL</i></p>
<p>Listen to LTTng live connections on URL <i>URL</i>.</p><p>Default: <b>tcp://localhost:5344</b>.</p> <h3>Program information</h3>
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
<p><b>LTTNG_NETWORK_SOCKET_TIMEOUT</b></p>
<p>Socket connection, receive, and send timeout (milliseconds).</p><p>Set to <b>0</b> or <b>-1</b> to set an infinite timeout (default).</p> <p><b>LTTNG_RELAYD_DISALLOW_CLEAR</b></p>
<p>Set to <b>1</b> to disallow clearing operations (see <b>lttng-clear</b>(1)).</p><p>The <b>--disallow-clear</b> option overrides this environment variable.</p> <p><b>LTTNG_RELAYD_HEALTH</b></p>
<p>Path to the health check socket of the relay daemon.</p>
<p><b>LTTNG_RELAYD_TCP_KEEP_ALIVE</b></p>
<p>Set to <b>1</b> to enable TCP keep-alive.</p><p>The TCP keep-alive mechanism allows the detection of dead peers (<b><a href="/docs/linux/man/8-lttng-sessiond/">lttng-sessiond</a></b>(8)) in cases of unclean termination (for example, a hard reset) of a peer.</p>
<p>Supported on Linux and Solaris only. The default behaviour of the TCP keep-alive mechanism is OS-specific.</p>
<p>Search for <b>tcp_keepalive</b> in <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7) to learn more.</p> <p><b>LTTNG_RELAYD_TCP_KEEP_ALIVE_ABORT_THRESHOLD</b></p>
<p>The time threshold (seconds) to abort a TCP connection after the keep-alive probing mechanism has failed.</p><p>Set to <b>0</b> or <b>-1</b> to use the value chosen by the operating system (default).</p>
<p>Supported on Solaris 11 only.</p>
<p>Search for <b>tcp_keepalive_abort_threshold</b> in <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7) to learn more.</p> <p><b>LTTNG_RELAYD_TCP_KEEP_ALIVE_IDLE_TIME</b></p>
<p>Number of seconds a connection needs to be idle before TCP begins sending out keep-alive probes.</p><p>Set to <b>0</b> or <b>-1</b> to use the value chosen by the operating system (default).</p>
<p>Supported on Linux and Solaris 11 only.</p>
<p>On Solaris 11, the accepted values are <b>-1</b>, <b>0</b>, and <b>10</b> to <b>864000</b>.</p>
<p>Search for <b>tcp_keepalive_time</b> and <b>tcp_keepalive_interval</b> in <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7) on Solaris 11 to learn more.</p> <p><b>LTTNG_RELAYD_TCP_KEEP_ALIVE_MAX_PROBE_COUNT</b></p>
<p>Maximum number of TCP keep-alive probes to send before giving up and killing the connection if no response is obtained from the other end.</p><p>Set to <b>0</b> or <b>-1</b> to use the value chosen by the operating system (default).</p>
<p>Supported on Linux only.</p>
<p>Search for <b>tcp_keepalive_probes</b> in <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7) to learn more.</p> <p><b>LTTNG_RELAYD_TCP_KEEP_ALIVE_PROBE_INTERVAL</b></p>
<p>Number of seconds between TCP keep-alive probes.</p><p>Set to <b>0</b> or <b>-1</b> to use the value chosen by the operating system (default).</p>
<p>Supported on Linux only.</p>
<p>Search for <b>tcp_keepalive_intvl</b> in <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7) to learn more.</p> <p><b>LTTNG_RELAYD_WORKING_DIRECTORY</b></p>
<p>Working directory of the processes the relay daemon creates.</p><p>The <b>--working-directory</b> option overrides this environment variable.</p> <h2>FILES</h2>
<p><b>$LTTNG_HOME/.lttng</b></p>
<p>Unix user’s LTTng runtime and configuration directory.</p>
<p><b>$LTTNG_HOME/lttng-traces</b></p>
<p>Default base output directory of LTTng traces.</p><p>Override this path with the <b>--output</b> option.</p> <p><b>Note</b> <br/>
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
<p><b>babeltrace2</b>(1), <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1), <b><a href="/docs/linux/man/8-lttng-sessiond/">lttng-sessiond</a></b>(8)</p>
