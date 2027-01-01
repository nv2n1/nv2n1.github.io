---
title: "lttng-list(1)"
name: "lttng-list"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lttng-list/"
description: "lttng-list – List LTTng recording sessions and instrumentation points"
---

<p>lttng-list – List LTTng recording sessions and instrumentation points</p> <h2>SYNOPSIS</h2>
<p>List the recording sessions:</p><pre><code>lttng [GENERAL OPTIONS] list</code></pre><p>List the tracing domains of a recording session:</p><pre><code>lttng [GENERAL OPTIONS] list --domain SESSION</code></pre><p>List the channels and recording event rules of a recording session:</p><pre><code>lttng [GENERAL OPTIONS] list [--channel=CHANNEL] SESSION
      [--kernel] [--userspace] [--jul] [--log4j] [--log4j2] [--python]
      [--style=(compact | breathe)] [--no-truncate]
      [--mem-usage=(total | compact | full)]</code></pre><p>List the available LTTng tracepoints, Linux system calls, and/or Java/Python loggers:</p><pre><code>lttng [GENERAL OPTIONS] list
      [--kernel [--syscall]] [--userspace [--fields]]
      [--jul] [--log4j] [--log4j2] [--python]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lttng list</b> command lists:</p>
<p>Without arguments</p>
<p>The recording sessions of your Unix user, or of all users if your Unix user is <b>root</b>, within the connected session daemon.</p><p>See the “Session daemon connection” section of <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1) to learn how a user application connects to a session daemon.</p>
<p>The command shows recording session properties such as their output directories/URLs and whether or not they’re active.</p>
<p>The name of the current recording session is underlined.</p> <p>With the <i>SESSION</i> argument</p> <p>With the <b>--domain</b> option</p>
<p>The tracing domains of the recording session named <i>SESSION</i>.</p>
<p>Without the <b>--domain</b> option</p> <p>With the <b>--channel</b>=<i>CHANNEL</i> option</p>
<p>The recording event rules of the channel(s) <i>CHANNEL</i> of the recording session named <i>SESSION</i>.</p>
<p>Without the <b>--channel</b> option</p>
<p>The channels of the recording session named <i>SESSION</i> and their recording event rules.</p>
<p>By default, the command shows the total memory usage of each channel. Control the memory usage display mode with the <b>--mem-usage</b> option.</p>
<p>Use the dedicated tracing domain options (<b>--kernel</b>, <b>--userspace</b>, <b>--jul</b>, <b>--log4j</b>, <b>--log4j2</b>, and <b>--python</b>) to only show specific channels.</p> <p>Without the <i>SESSION</i> argument and with at least one dedicated tracing domain option</p> <p>With the <b>--kernel</b> option</p> <p>Without the <b>--syscall</b> option</p>
<p>The available LTTng kernel tracepoints.</p>
<p>With the <b>--syscall</b> option</p>
<p>The available instrumented Linux system calls.</p> <p>With the <b>--userspace</b> option</p>
<p>The available LTTng user space tracepoints.</p><p>Also list the available instrumentation point fields with the <b>--fields</b> option.</p> <p>With the <b>--jul</b>, <b>--log4j</b>, <b>--log4j2</b>, and/or <b>--python</b> options</p>
<p>The available <b>java.util.logging</b>, Apache log4j 1.x, Apache Log4j 2 and/or Python logger names.</p> <p>See <b>lttng-concepts</b>(7) to learn more about recording sessions, tracing domains, channels, recording event rules, and instrumentation points.</p>
<p>By default, the command adds empty lines between blocks of related information. Remove those empty lines with the <b>--style</b>=<b>compact</b> option.</p>
<p>This command shows colored text when the terminal supports it. Override the terminal coloring behaviour with the <b>LTTNG_TERM_COLOR</b> and <b>NO_COLOR</b> environment variables.</p>
<p>See the “EXAMPLES” section below for usage examples.</p>
<p>List the channels and recording event rules of the current recording session (see <b>lttng-concepts</b>(7) to learn more) with the <b>lttng-status</b>(1) command.</p> <h3>Visual language</h3>
<p>The <b>lttng list</b> command uses a structured visual language designed to make complex tracing configurations easier to read and scan. It combines terminal colors, Unicode symbols, and indentation to express hierarchy, state, and metadata.</p>
<p>Color semantics:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Color</b></td> <td style="vertical-align: top;"><b>Meaning</b></td> </tr> <tr> <td style="vertical-align: top;">Green</td> <td style="vertical-align: top;">Enabled, active, or valid items.</td> </tr> <tr> <td style="vertical-align: top;">Red</td> <td style="vertical-align: top;">Disabled, inactive, or invalid items.</td> </tr> <tr> <td style="vertical-align: top;">Cyan</td> <td style="vertical-align: top;">Important object nodes: recording sessions, tracing domains, channels, and event rules. Those nodes act as section headers.</td> </tr> <tr> <td style="vertical-align: top;">Yellow</td> <td style="vertical-align: top;">Metadata such as counts and timestamps.</td> </tr> <tr> <td style="vertical-align: top;">Magenta</td> <td style="vertical-align: top;">Warning information.</td> </tr>
</table>

<p>Symbolic conventions:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Symbol</b></td> <td style="vertical-align: top;"><b>Meaning</b></td> </tr> <tr> <td style="vertical-align: top;"><b>•</b> and <b>◼</b></td> <td style="vertical-align: top;">Active/inactive recording session.</td> </tr> <tr> <td style="vertical-align: top;"><b></b><b>✓</b> and <b>×</b></td> <td style="vertical-align: top;">Enabled/disabled channel or event rule.</td> </tr> <tr> <td style="vertical-align: top;"><b>🞂</b></td> <td style="vertical-align: top;">Attribute or attribute group.</td> </tr> <tr> <td style="vertical-align: top;"><b>┆</b></td> <td style="vertical-align: top;">Vertical continuation.</td> </tr>
</table>
 <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1) for <i>GENERAL OPTIONS</i>.</p> <h3>Tracing domain</h3>
<p><b>-j</b>, <b>--jul</b></p> <p>Without the <i>SESSION</i> argument</p>
<p>List the <b>java.util.logging</b> logger names.</p>
<p>With the <i>SESSION</i> argument</p>
<p>Only list the <b>java.util.logging</b> recording event rules.</p> <p><b>-k</b>, <b>--kernel</b></p> <p>Without the <i>SESSION</i> argument</p>
<p>List the LTTng kernel instrumentation points.</p>
<p>With the <i>SESSION</i> argument</p>
<p>Only list the Linux kernel channels and their recording event rules.</p> <p><b>-l</b>, <b>--log4j</b></p> <p>Without the <i>SESSION</i> argument</p>
<p>List the Apache log4j 1.x logger names.</p>
<p>With the <i>SESSION</i> argument</p>
<p>Only list the Apache log4j 1.x recording event rules.</p> <p><b>--log4j2</b></p> <p>Without the <i>SESSION</i> argument</p>
<p>List the Apache Log4j 2 logger names.</p>
<p>With the <i>SESSION</i> argument</p>
<p>Only list the Apache Log4j 2 recording event rules.</p> <p><b>-p</b>, <b>--python</b></p> <p>Without the <i>SESSION</i> argument</p>
<p>List the Python logger names.</p>
<p>With the <i>SESSION</i> argument</p>
<p>Only list the Python recording event rules.</p> <p><b>-u</b>, <b>--userspace</b></p> <p>Without the <i>SESSION</i> argument</p>
<p>List the LTTng user space tracepoints.</p>
<p>With the <i>SESSION</i> argument</p>
<p>Only list the user space channels and their recording event rules.</p> <h3>Filtering</h3>
<p><b>-c</b> <i>CHANNEL</i>, <b>--channel</b>=<i>CHANNEL</i></p>
<p>Only list the properties and recording event rules of the channel(s) named <i>CHANNEL</i>.</p><p>Only available with the <i>SESSION</i> argument.</p> <p><b>-d</b>, <b>--domain</b></p>
<p>Show the tracing domains of the recording session named <i>SESSION</i>.</p>
<p><b>-f</b>, <b>--fields</b></p>
<p>When listing user space tracepoints, also show their fields if they’re available.</p>
<p><b>--syscall</b></p>
<p>When listing LTTng kernel instrumentation points, only list Linux system calls.</p> <h3>Display</h3>
<p><b>--mem-usage</b>=<i>MODE</i></p>
<p>Set the channel memory usage display mode to <i>MODE</i>.</p><p><i>MODE</i> is one of:</p>
<p><b>total</b> (default)</p>
<p>Show the total memory usage of the channel.</p>
<p><b>compact</b></p>
<p>Show the memory usage for each Unix user or process, depending on the buffer ownership model of the channel (see the <b>--buffer-ownership</b> option of <b>lttng-enable-channel</b>(1)).</p>
<p><b>full</b></p>
<p>Show the memory usage for each CPU (if available).</p>
<p>Only available with the <i>SESSION</i> argument.</p> <p><b>--no-truncate</b></p>
<p>Do NOT truncate long output lines.</p><p>By default, the command truncates lines, adding an ellipsis, to fit the current terminal width.</p> <p><b>--style</b>=<i>STYLE</i></p>
<p>Set the command output style to <i>STYLE</i>.</p><p><i>STYLE</i> is one of:</p>
<p><b>breathe</b> (default)</p>
<p>Add empty lines to make blocks of related information stand out.</p>
<p><b>compact</b></p>
<p>Make the the output compact.</p> <h3>Program information</h3>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help.</p><p>This option attempts to launch <b>/usr/bin/man</b> to view this manual page. Override the manual pager path with the <b>LTTNG_MAN_BIN_PATH</b> environment variable.</p> <p><b>--list-options</b></p>
<p>List available command options and quit.</p> <h2>EXIT STATUS</h2>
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
 <h2>EXAMPLES</h2>
<p><b>Example 1. List the recording sessions.</b></p>  <pre>$ lttng list</pre> <p><b>Example 2. Show the details of a specific recording session.</b></p>  <pre>$ lttng list my-session</pre> <p><b>Example 3. List the available Linux kernel system call instrumentation points.</b></p>  <pre>$ lttng list --kernel --syscall</pre> <p><b>Example 4. List the available user space tracepoints with their fields.</b></p> <p>See the <b>--fields</b> option.</p>
 <pre>$ lttng list --userspace --fields</pre> <p><b>Example 5. List the tracing domains of a specific recording session having at least one channel.</b></p> <p>See the <b>--domain</b> option.</p>
 <pre>$ lttng list --domain my-session</pre> <p><b>Example 6. Show the details of a specific channel, including its current data stream infos, in a specific recording session.</b></p> <p>See the <b>--channel</b> option.</p>
 <pre>$ lttng list my-session --channel=channel0 --stream-info-details</pre> <h2>RESOURCES</h2>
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
