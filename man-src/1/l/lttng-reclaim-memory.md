---
title: "lttng-reclaim-memory(1)"
name: "lttng-reclaim-memory"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lttng-reclaim-memory/"
description: "lttng-reclaim-memory – Reclaim channel memory immediately"
---

<p>lttng-reclaim-memory – Reclaim channel memory immediately</p> <h2>SYNOPSIS</h2>
<pre><code>lttng [GENERAL OPTIONS] reclaim-memory --userspace
      [--no-wait] [--older-than=AGEUS]
      [--session=SESSION] (--all | CHANNEL...)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lttng reclaim-memory</b> command immediately reclaims memory for the sub-buffers of:</p>
<p>With the <b>--all</b> option</p>
<p>All the user space channels of the targeted session.</p>
<p>With one or more <i>CHANNEL</i> arguments</p>
<p>Each named user space channel.</p>
<p>The targeted session is either:</p>
<p>With the <b>--session</b>=<i>SESSION</i> argument</p>
<p>The recording session named <i>SESSION</i>.</p>
<p>Otherwise</p>
<p>The current recording session (see <b>lttng-concepts</b>(7) to learn more about the current recording session).</p>
<p>See <b>lttng-concepts</b>(7) to learn more about channel memory reclaim.</p>
<p>The channel memory reclaim operation behaviour depends on the configured event record loss mode of the channel:</p>
<p>Discard mode</p>
<p>Only reclaim sub-buffers that have been both delivered (completed and ready to be consumed) <i>and</i> consumed, since unconsumed data would be lost forever.</p>
<p>Overwrite mode</p>
<p>Reclaim any delivered sub-buffer, since old data will be overwritten anyway: no need to wait for consumption.</p>
<p>Specify a sub-buffer <i>age threshold</i> with the <b>--older-than</b>=<i>AGEUS</i> option: only sub-buffers of which the age of the <i>closing time</i> is older than <i>AGEUS</i> µs are eligible for a memory reclaim. Moreover:</p>
<p>If <i>AGEUS</i> &gt; last stream activity age</p>
<p>The sub-buffers of which the age, at the moment of closing them, is greater than <i>AGEUS</i> µs are eligible for a memory reclaim.</p>
<p>If <i>AGEUS</i> &lt; last stream activity age</p>
<p>All the sub-buffers are eligible.</p><p>The LTTng tracers flush for the targeted channel so that any open sub-buffer gets closed to become eligible.</p> <p>By default, the command waits for the memory reclaim operation to complete and displays the number of reclaimed sub-buffers. Use the <b>--no-wait</b> option to exit immediately without waiting for completion.</p>
<p>See the “EXAMPLES” section below for usage examples.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1) for <i>GENERAL OPTIONS</i>.</p> <h3>Program information</h3>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help.</p><p>This option attempts to launch <b>/usr/bin/man</b> to view this manual page. Override the manual pager path with the <b>LTTNG_MAN_BIN_PATH</b> environment variable.</p> <p><b>--list-options</b></p>
<p>List available command options and quit.</p>
<p><b>-a</b>, <b>--all</b></p>
<p>Reclaim memory for all the user space channels of the targeted session.</p>
<p><b>--older-than</b>=<i>AGEUS</i></p>
<p>Only reclaim sub-buffers of which the age (µs) of the closing time is greater than <i>AGEUS</i> µs instead of reclaiming the memory of all eligible sub-buffers.</p><p>The <b>ms</b> (milliseconds), <b>s</b> (seconds), <b>m</b> (minutes), and <b>h</b> (hours) suffixes are supported.</p> <p><b>--no-wait</b></p>
<p>Do NOT wait for the memory reclaim operation to complete before exiting.</p>
<p><b>-s</b> <i>SESSION</i>, <b>--session</b>=<i>SESSION</i></p>
<p>Reclaim memory for channels of the recording session named <i>SESSION</i>.</p>
<p><b>-u</b>, <b>--userspace</b></p>
<p>Reclaim memory of a user space channel.</p><p>As of LTTng 2.15.1, this option is mandatory.</p> <h2>EXIT STATUS</h2>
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
<p><b>Example 1. Reclaim memory for all eligible sub-buffers of user space channel </b><b>my-channel</b> (current recording session).</p>  <pre>$ lttng reclaim-memory --userspace my-channel</pre> <p><b>Example 2. Reclaim memory for sub-buffers older than 2 s of user space channels </b><b>mon-canal</b> and <b>mein-Kanal</b> (current recording session).</p>  <pre>$ lttng reclaim-memory --userspace --older-than=2s \
                       mon-canal mein-Kanal</pre> <p><b>Example 3. Reclaim memory for all user space channels of the recording session named </b><b>my-session</b> without waiting for completion.</p>  <pre>$ lttng reclaim-memory --userspace --session=my-session \
                       --no-wait --all</pre> <h2>RESOURCES</h2>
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
<p><b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1), <b>lttng-concepts</b>(7), <b>lttng-enable-channel</b>(1)</p>
