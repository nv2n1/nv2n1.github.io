---
title: "lttng-disable-event(1)"
name: "lttng-disable-event"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lttng-disable-event/"
description: "lttng-disable-event – Disable LTTng recording event rules"
---

<p>lttng-disable-event – Disable LTTng recording event rules</p> <h2>SYNOPSIS</h2>
<p>Disable one or more recording event rules matching Linux kernel events:</p><pre><code>lttng [GENERAL OPTIONS] disable-event --kernel
      [--tracepoint | --syscall | --probe | --function]
      (--all-events | NAME[,NAME]...)
      [--session=SESSION] [--channel=CHANNEL]</code></pre><p>Disable one or more recording event rules matching user space tracepoint or Java/Python logging events:</p><pre><code>lttng [GENERAL OPTIONS] disable-event
      (--userspace | --jul | --log4j | --log4j2 |--python) [--tracepoint]
      (--all-events | NAME[,NAME]...)
      [--session=SESSION] [--channel=CHANNEL]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lttng disable-event</b> command disables one or more enabled recording event rules previously created with the <b>lttng-enable-event</b>(1) command which belong to:</p>
<p>With the <b>--session</b>=<i>SESSION</i> option</p>
<p>The recording session named <i>SESSION</i>.</p>
<p>Without the <b>--session</b> option</p>
<p>The current recording session (see <b>lttng-concepts</b>(7) to learn more about the current recording session).</p>
<p>With the <b>--channel</b>=<i>CHANNEL</i> option</p>
<p>The channel named <i>CHANNEL</i>.</p>
<p>Without the <b>--channel</b> option</p>
<p>The channel named <b>channel0</b>.</p><p>If there’s more than one channel for the selected recording session and domain, the <b>disable-event</b> command fails.</p> <p>See <b>lttng-concepts</b>(7) to learn more about recording event rules.</p>
<p>As of LTTng 2.15.1, the <b>disable-event</b> command can only find recording event rules to disable by their instrumentation point type and event name conditions. Therefore, you cannot disable recording event rules having a specific instrumentation point log level condition, for example.</p>
<p>With the <b>--kernel</b> option and no instrumentation point type condition option, the <b>disable-event</b> command disables one or more Linux kernel recording event rules regardless of their instrumentation point type.</p>
<p>List the recording event rules of a given recording session and/or channel with the <b>lttng-list</b>(1) command.</p>
<p>Without the <b>--all-events</b> option, the <b>disable-event</b> command disables one recording event rule per <i>NAME</i> argument. <i>NAME</i> is the exact event name condition pattern of the recording event rule to disable, as listed in the output of <b>lttng list</b> (see <b>lttng-list</b>(1)).</p>
<p>You may disable an enabled recording event rule regardless of the activity (started or stopped) of its recording session (see <b>lttng-start</b>(1) and <b>lttng-stop</b>(1)).</p>
<p>See the “EXAMPLES” section below for usage examples.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1) for <i>GENERAL OPTIONS</i>.</p> <h3>Tracing domain</h3>
<p>One of:</p>
<p><b>-j</b>, <b>--jul</b></p>
<p>Disable recording event rules in the <b>java.util.logging</b> (JUL) domain.</p>
<p><b>-k</b>, <b>--kernel</b></p>
<p>Disable recording event rules in the Linux kernel domain.</p>
<p><b>-l</b>, <b>--log4j</b></p>
<p>Disable recording event rules in the Apache log4j 1.x domain.</p>
<p><b>--log4j2</b></p>
<p>Disable recording event rules in the Apache Log4j 2 domain.</p>
<p><b>-p</b>, <b>--python</b></p>
<p>Disable recording event rules in the Python domain.</p>
<p><b>-u</b>, <b>--userspace</b></p>
<p>Disable recording event rules in the user space tracing domain.</p> <h3>Recording target</h3>
<p><b>-c</b> <i>CHANNEL</i>, <b>--channel</b>=<i>CHANNEL</i></p>
<p>Disable recording event rules attached to the channel named <i>CHANNEL</i> instead of <b>channel0</b>.</p>
<p><b>-s</b> <i>SESSION</i>, <b>--session</b>=<i>SESSION</i></p>
<p>Disable recording event rules in the recording session named <i>SESSION</i> instead of the current recording session.</p> <h3>Instrumentation point type condition</h3>
<p>At most one of:</p>
<p><b>--function</b></p>
<p>Only disable recording event rules which match Linux kretprobe events.</p><p>Only available with the <b>--kernel</b> option.</p> <p><b>--probe</b></p>
<p>Only disable recording event rules which match Linux kprobe events.</p><p>Only available with the <b>--kernel</b> option.</p> <p><b>--syscall</b></p>
<p>Only disable recording event rules which match Linux system call events.</p><p>Only available with the <b>--kernel</b> option.</p> <p><b>--tracepoint</b></p>
<p>Only disable recording event rules which match:</p><p>With the <b>--kernel</b> or <b>--userspace</b> option</p>
<p>LTTng tracepoint events.</p>
<p>With the <b>--jul</b>, <b>--log4j</b>, <b>--log4j2</b>, or <b>--python</b> option</p>
<p>Logging events.</p> <h3>Event name condition</h3>
<p><b>-a</b>, <b>--all-events</b></p>
<p>Disable recording event rules regardless of their event name condition.</p> <h3>Program information</h3>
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
<p><b>Example 1. Disable all Linux kernel tracepoint recording event rules in the default channel of the current recording session.</b></p> <p>See the <b>--all-events</b> option.</p>
 <pre>$ lttng disable-event --kernel --tracepoint --all-events</pre> <p><b>Example 2. Disable specific Apache log4j 1.x recording event rules in the default channel of a specific recording session.</b></p> <p>See the <b>--session</b> option.</p>
 <pre>$ lttng disable-event --session=my-session --log4j \
                      MySingleton,MyProxy,MyFacade</pre> <p><b>Example 3. Disable all user space recording event rules in a specific channel of the current recording session.</b></p> <p>See the <b>--channel</b> option.</p>
 <pre>$ lttng disable-event --channel=my-channel --userspace \
                      --all-events</pre> <p><b>Example 4. Disable specific Linux kernel system call recording event rules in the default channel of the current recording session.</b></p>  <pre>$ lttng disable-event --kernel --syscall pipe2,eventfd</pre> <h2>RESOURCES</h2>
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
<p><b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1), <b>lttng-enable-event</b>(1), <b>lttng-list</b>(1), <b>lttng-concepts</b>(7)</p>
