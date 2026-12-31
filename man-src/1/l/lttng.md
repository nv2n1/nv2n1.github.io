---

title: "lttng(1)"
name: "lttng"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lttng/"
description: "lttng – Control LTTng tracing"
---

<p>lttng – Control LTTng tracing</p> <h2>SYNOPSIS</h2>
<pre><code>lttng [--group=GROUP] [--mi=xml] [--no-sessiond | --sessiond-path=PATH]
      [--relayd-path=PATH] [--quiet | -verbose...]
      COMMAND [COMMAND OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>Linux Trace Toolkit: next generation</i> &lt;https://lttng.org/&gt; is an open-source software package used for correlated tracing of the Linux kernel, user applications, and user libraries.</p>
<p>LTTng consists of Linux kernel modules (for Linux kernel tracing) and dynamically loaded libraries (for user application and library tracing).</p>
<p>The <b>lttng</b> command-line tool, as well as any user application linked with the LTTng control library (<b>liblttng-ctl</b>), sends commands to a listening LTTng session daemon (<b><a href="/docs/linux/man/8-lttng-sessiond/">lttng-sessiond</a></b>(8)). A session daemon:</p>

<p>•Manages recording sessions (see <b>lttng-concepts</b>(7) to learn more about recording sessions).</p>

<p>•Controls the various components (like tracers and consumer daemons) of LTTng.</p>

<p>•Sends asynchronous notifications to user applications.</p>
<p>By default, the <b>lttng-create</b>(1) command automatically spawns:</p>

<p>•A session daemon for your Unix user if none is currently running.</p><p>Override the path of the session daemon binary to spawn with the <b>--sessiond-path</b> option.</p>
<p>Avoid automatically spawning a session daemon with the <b>--no-sessiond</b> option.</p> 
<p>•A relay daemon (see <b><a href="/docs/linux/man/8-lttng-relayd/">lttng-relayd</a></b>(8)) if all the following statements are true:</p>
<p>•You specify the <b>--live</b> option.</p>

<p>•You don’t specify any of the <b>--set-url</b>, <b>--ctrl-url</b>, or <b>--data-url</b> options.</p>

<p>•No relay daemon is currently listening for TCP connections on <b>127.0.0.1:5344</b> (default LTTng live reader connection address and port).</p>
<p>Override the path of the relay daemon binary to spawn with the <b>--relayd-path</b> option.</p> <p><b>Note</b> <br/>
</p> <p>The LTTng project recommends that you start the session daemon at boot time for stable and long-term tracing.</p>
 <p>See <b>lttng-concepts</b>(7) to learn more about the foundational concepts of LTTng.</p>
<p>The <b>lttng</b> tool offers a subcommand-based command-line interface. The “COMMANDS” section below lists the available commands.</p> <h3>Session daemon connection</h3>
<p>For most of its commands, the <b>lttng</b> tool needs to connect to a listening LTTng session daemon (<b><a href="/docs/linux/man/8-lttng-sessiond/">lttng-sessiond</a></b>(8)) to control LTTng tracing.</p>
<p>Each Unix user may have its own independent running session daemon. However, the <b>lttng</b> tool must connect to the session daemon of the <b>root</b> user (the root session daemon) to control Linux kernel tracing.</p>
<p>How the <b>lttng</b> tool chooses which session daemon to connect to is as follows:</p>
<p>If your Unix user is <b>root</b></p>
<p>Connect to the root session daemon.</p>
<p>If your Unix user is not <b>root</b></p> <p>If your Unix user is part of the Unix tracing group</p>
<p>Try to connect to the root session daemon.</p><p>If the root session daemon isn’t running, connect to the session daemon of your Unix user.</p> <p>If your Unix user is not part of the tracing group</p>
<p>Connect to the session daemon of your Unix user.</p> <p>The name of the Unix tracing group is one of:</p>
<p>With the <b>--group</b>=<i>GROUP</i> option of the root session daemon (<b><a href="/docs/linux/man/8-lttng-sessiond/">lttng-sessiond</a></b>(8))</p>
<p><i>GROUP</i></p><p>In that case, you must use the <b>--group</b>=<i>GROUP</i> option, with the same <i>GROUP</i> argument, of the <b>lttng</b> tool.</p> <p>Without the <b>--group</b> option of the root session daemon</p>
<p><b>tracing</b></p>
<p>LTTng-instrumented user applications automatically register to both the root and user session daemons. This makes it possible for both session daemons to list the available instrumented applications and their instrumentation points (see <b>lttng-list</b>(1)).</p> <h2>OPTIONS</h2>
<p><b>-g</b> <i>GROUP</i>, <b>--group</b>=<i>GROUP</i></p>
<p>Set the name of the Unix tracing group to <i>GROUP</i> instead of <b>tracing</b>.</p><p>You must use this option to be able to connect to a root session daemon (<b><a href="/docs/linux/man/8-lttng-sessiond/">lttng-sessiond</a></b>(8)) which was started with its own <b>--group</b>=<i>GROUP</i> option.</p> <p><b>-m</b> <b>xml</b>, <b>--mi</b>=<b>xml</b></p>
<p>Print the command result using a stable XML machine interface (MI) output instead of the default, unstable human-readable output.</p><p>With this mode, <b>lttng</b> prints the resulting XML document to the standard output, while it prints any error/warning to the standard error with an unstable, human-readable format.</p>
<p>If any error occurs during the execution of <b>lttng</b>, the command exits with a status different than 0, and <b>lttng</b> does NOT guarantee the syntax and data validity of its MI output.</p>
<p>An XML schema definition (XSD) file used for validation of the MI output is available: see the <b>src/common/mi_lttng.xsd</b> file in the LTTng-tools source tree.</p> <p><b>-n</b>, <b>--no-sessiond</b></p>
<p>Do not automatically spawn a session daemon for your Unix user when running the <b>lttng-create</b>(1) command.</p><p>You may NOT use this option with the <b>--sessiond-path</b> option.</p> <p><b>-q</b>, <b>--quiet</b></p>
<p>Suppress all messages, including warnings and errors.</p><p>You may NOT use this option with the <b>--verbose</b> option.</p> <p><b>--sessiond-path</b>=<i>PATH</i></p>
<p>Set the absolute path of the session daemon binary to spawn from the <b>lttng-create</b>(1) command to <i>PATH</i>.</p><p>You may NOT use this option with the <b>--no-sessiond</b> option.</p> <p><b>--relayd-path</b>=<i>PATH</i></p>
<p>Set the absolute path of the relay daemon binary to spawn from the <b>lttng-create</b>(1) command to <i>PATH</i>.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Increase verbosity.</p><p>Specify this option up to three times to get more levels of verbosity.</p>
<p>You may NOT use this option with the <b>--quiet</b> option.</p> <h3>Program information</h3>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help.</p><p>This option attempts to launch <b>/usr/bin/man</b> to view this manual page. Override the manual pager path with the <b>LTTNG_MAN_BIN_PATH</b> environment variable.</p> <p><b>--list-options</b></p>
<p>List available command options and quit.</p>
<p><b>--list-commands</b></p>
<p>List available commands and quit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Show version and quit.</p> <h2>COMMANDS</h2>
<p>The following commands also have their own <b>--help</b> option.</p> <h3>Recording session</h3>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Command</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-create</b>(1)</td> <td style="vertical-align: top;">Create a recording session.</td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-destroy</b>(1)</td> <td style="vertical-align: top;">Destroy recording sessions.</td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-disable-rotation</b>(1)</td> <td style="vertical-align: top;">Unset a recording session rotation schedule.</td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-enable-rotation</b>(1)</td> <td style="vertical-align: top;">Set a recording session rotation schedule.</td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-load</b>(1)</td> <td style="vertical-align: top;">Load recording session configurations.</td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-regenerate</b>(1)</td> <td style="vertical-align: top;">Regenerate specific recording session data.</td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-rotate</b>(1)</td> <td style="vertical-align: top;">Archive the current trace chunk of a recording session.</td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-save</b>(1)</td> <td style="vertical-align: top;">Save recording session configurations.</td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-set-session</b>(1)</td> <td style="vertical-align: top;">Set the current recording session.</td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-snapshot</b>(1)</td> <td style="vertical-align: top;">Take a recording session snapshot.</td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-start</b>(1)</td> <td style="vertical-align: top;">Start recording sessions.</td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-status</b>(1)</td> <td style="vertical-align: top;">Show the status of the current recording session.</td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-stop</b>(1)</td> <td style="vertical-align: top;">Stop recording sessions.</td> </tr>
</table>
 <h3>Channel</h3>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Command</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-add-context</b>(1)</td> <td style="vertical-align: top;">Add context fields to be recorded.</td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-disable-channel</b>(1)</td> <td style="vertical-align: top;">Disable channels.</td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-enable-channel</b>(1)</td> <td style="vertical-align: top;">Create or enable a channel.</td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-reclaim-memory</b>(1)</td> <td style="vertical-align: top;">Reclaim channel memory.</td> </tr>
</table>
 <h3>Recording event rule</h3>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Command</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-disable-event</b>(1)</td> <td style="vertical-align: top;">Disable recording event rules.</td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-enable-event</b>(1)</td> <td style="vertical-align: top;">Create or enable recording event rules.</td> </tr>
</table>
 <h3>Information</h3>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Command</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-list</b>(1)</td> <td style="vertical-align: top;">List recording sessions and instrumentation points.</td> </tr>
</table>
 <h3>Resource tracking</h3>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Command</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-track</b>(1)</td> <td style="vertical-align: top;">Allow specific processes to record events.</td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-untrack</b>(1)</td> <td style="vertical-align: top;">Disallow specific processes to record events.</td> </tr>
</table>
 <h3>Trigger</h3>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Command</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-add-trigger</b>(1)</td> <td style="vertical-align: top;">Add a trigger.</td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-list-triggers</b>(1)</td> <td style="vertical-align: top;">List triggers.</td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-remove-trigger</b>(1)</td> <td style="vertical-align: top;">Remove a trigger.</td> </tr>
</table>
 <h3>Miscellaneous</h3>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Command</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-help</b>(1)</td> <td style="vertical-align: top;">Show the help of a command.</td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-version</b>(1)</td> <td style="vertical-align: top;">Show LTTng-tools version information.</td> </tr> <tr> <td style="vertical-align: top;"><b>lttng-view</b>(1)</td> <td style="vertical-align: top;">Launch a trace reader.</td> </tr>
</table>
 <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success</p>
<p><b>1</b></p>
<p>Command error</p>
<p><b>2</b></p>
<p>Undefined command</p>
<p><b>3</b></p>
<p>Fatal error</p>
<p><b>4</b></p>
<p>Command warning (something went wrong during the command)</p> <h2>ENVIRONMENT</h2>
<p><b>LTTNG_ABORT_ON_ERROR</b></p>
<p>Set to <b>1</b> to abort the process after the first error is encountered.</p>
<p><b>LTTNG_HOME</b></p>
<p>Path to the LTTng home directory.</p><p>Defaults to <b>$HOME</b>.</p>
<p>Useful when the Unix user running the commands has a non-writable home directory.</p> <p><b>LTTNG_LIST_LEGACY</b></p>
<p>Set to <b>1</b> to use the legacy output format (LTTng 2.14 and earlier) for the <b>lttng-list</b>(1) command instead of the modern output format.</p><p>Note that the legacy output doesn’t show anything related to features introduced after LTTng 2.14.</p> <p><b>LTTNG_MAN_BIN_PATH</b></p>
<p>Absolute path to the manual pager to use to read the LTTng command-line help (with <b>lttng-help</b>(1) or with the <b>--help</b> option) instead of <b>/usr/bin/man</b>.</p>
<p><b>LTTNG_NO_UTF_8</b></p>
<p>Set to <b>1</b> to NOT emit multi-byte UTF-8 sequences, even if the locale claims to support it.</p>
<p><b>LTTNG_SESSION_CONFIG_XSD_PATH</b></p>
<p>Path to the directory containing the <b>session.xsd</b> recording session configuration XML schema.</p>
<p><b>LTTNG_SESSIOND_PATH</b></p>
<p>Absolute path to the LTTng session daemon binary (see <b><a href="/docs/linux/man/8-lttng-sessiond/">lttng-sessiond</a></b>(8)) to spawn from the <b>lttng-create</b>(1) command.</p><p>The <b>--sessiond-path</b> general option overrides this environment variable.</p> <p><b>LTTNG_TERM_COLOR</b></p>
<p>Controls when to emit terminal SGR codes in the output.</p><p>The <b>NO_COLOR</b> environment variable overrides this.</p>
<p>One of:</p>
<p><b>auto</b> (default)</p>
<p>Only emit SGR codes when the standard output is connected to a color-capable terminal.</p>
<p><b>always</b></p>
<p>Always emit SGR codes.</p>
<p><b>never</b></p>
<p>Never emit SGR codes.</p> <p><b>NO_COLOR</b></p>
<p>If set and not empty, then it’s equivalent to setting <b>LTTNG_TERM_COLOR</b> to <b>never</b>.</p><p>See NO_COLOR &lt;https://no-color.org/&gt; to learn more.</p> <h2>FILES</h2>
<p><b>$LTTNG_HOME/.lttngrc</b></p>
<p>Unix user’s LTTng runtime configuration.</p><p>This is where LTTng stores the name of the Unix user’s current recording session between executions of <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1). <b>lttng-create</b>(1) and <b>lttng-set-session</b>(1) set the current recording session.</p> <p><b>$LTTNG_HOME/lttng-traces</b></p>
<p>Default output directory of LTTng traces in local and snapshot modes.</p><p>Override this path with the <b>--output</b> option of the <b>lttng-create</b>(1) command.</p> <p><b>$LTTNG_HOME/.lttng</b></p>
<p>Unix user’s LTTng runtime and configuration directory.</p>
<p><b>$LTTNG_HOME/.lttng/sessions</b></p>
<p>Default directory containing the Unix user’s saved recording session configurations (see <b>lttng-save</b>(1) and <b>lttng-load</b>(1)).</p>
<p><b>/etc/lttng/sessions</b></p>
<p>Directory containing the system-wide saved recording session configurations (see <b>lttng-save</b>(1) and <b>lttng-load</b>(1)).</p>
<p><b>Note</b> <br/>
</p> <p><b>$LTTNG_HOME</b> defaults to the value of the <b>HOME</b> environment variable.</p>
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
<p><b>lttng-concepts</b>(7) <b><a href="/docs/linux/man/8-lttng-relayd/">lttng-relayd</a></b>(8), <b><a href="/docs/linux/man/8-lttng-sessiond/">lttng-sessiond</a></b>(8)</p>
