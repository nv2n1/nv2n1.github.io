---
title: "lttng-add-context(1)"
name: "lttng-add-context"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lttng-add-context/"
description: "lttng-add-context – Add context fields to be recorded by LTTng"
---

<p>lttng-add-context – Add context fields to be recorded by LTTng</p> <h2>SYNOPSIS</h2>
<p>Add context fields to be recorded to the event records of one or more channels:</p><pre><code>lttng [GENERAL OPTIONS] add-context
      (--kernel | --userspace | --jul | --log4j | --log4j2)
      [--session=SESSION] [--channel=CHANNEL]
      --type=TYPE [--type=TYPE]...</code></pre><p>List the available context field types:</p><pre><code>lttng [GENERAL OPTIONS] add-context --list</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lttng add-context</b> command can:</p>
<p>Without the <b>--list</b> option</p>
<p>Add one or more context fields to be recorded by LTTng to the event records of:</p><p>With the <b>--session</b>=<i>SESSION</i> option</p>
<p>The recording session named <i>SESSION</i>.</p>
<p>Without the <b>--session</b> option</p>
<p>The current recording session (see <b>lttng-concepts</b>(7) to learn more about the current recording session).</p>
<p>With the <b>--channel</b>=<i>CHANNEL</i></p>
<p>The channel named <i>CHANNEL</i>.</p>
<p>Without the <b>--channel</b> option</p>
<p><b>All</b> the channels of the selected recording session.</p> <p>With the <b>--list</b> option</p>
<p>List the available context field types.</p>
<p>See <b>lttng-concepts</b>(7) to learn more about recording sessions and channels.</p>
<p>Repeat the <b>--type</b>=<i>TYPE</i> option to add more than one context field to be recorded. <i>TYPE</i> is one of:</p>

<p>•A statically-known, or built-in context field name.</p>

<p>•A perf counter name:</p><p>Per-CPU</p>
<p>Prefix: <b>perf:cpu:</b></p><p>Only available with the <b>--kernel</b> option.</p> <p>Per-thread</p>
<p>Prefix: <b>perf:thread:</b></p><p>Only available with the <b>--userspace</b>, <b>--jul</b>, <b>--log4j</b>, or <b>--log4j2</b> option.</p> <p>Add Performance Monitoring Unit (PMU) counter context fields by raw ID with the <b>perf:cpu:raw:r</b><i>N</i><b>:</b><i>NAME</i> (<b>--kernel</b> option) or <b>perf:thread:raw:r</b><i>N</i><b>:</b><i>NAME</i> (<b>--userspace</b>, <b>--jul</b>, <b>--log4j</b>, or <b>--log4j2</b> option) types, with:</p>
<p><i>N</i></p>
<p>A hexadecimal event descriptor which follows the <b><a href="/docs/linux/man/1-perf-record/">perf-record</a></b>(1) format: a concatenation of the event number and umask value which the manufacturer of the processor provides.</p><p>The possible values for this part are processor-specific.</p> <p><i>NAME</i></p>
<p>Custom name to identify the counter.</p> 
<p>•An LTTng application-specific context field name:</p> <pre>$app.<i>PROVIDER</i>:<i>TYPE</i></pre>
<p>+ <i>PROVIDER</i>:: Provider name.</p><p><i>TYPE</i></p>
<p>Context type name.</p>
<p>Only available with the <b>--jul</b>, <b>--log4j</b>, and <b>--log4j2</b> options.</p> <p><b>Important</b> <br/>
</p> <p>Make sure to <b>single-quote</b> <i>TYPE</i> when you run the <b>add-context</b> command from a shell, as <b>$</b> is a special character for variable substitution in most shells.</p>
 <p><b>Note</b> <br/>
</p> <p>As of LTTng 2.15.1, you may NOT add context fields to be recorded to the event records of a given channel once its recording session has been started (see <b>lttng-start</b>(1)) at least once.</p>
 <p>See the “EXAMPLES” section below for usage examples.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1) for <i>GENERAL OPTIONS</i>.</p> <h3>Tracing domain</h3>
<p>One of:</p>
<p><b>-j</b>, <b>--jul</b></p>
<p>Add context fields to be recorded to the event records of one or more channels of the <b>java.util.logging</b> (JUL) tracing domain.</p>
<p><b>-k</b>, <b>--kernel</b></p>
<p>Add context fields to be recorded to the event records of one or more channels of the Linux kernel tracing domain.</p>
<p><b>-l</b>, <b>--log4j</b></p>
<p>Add context fields to be recorded to the event records of one or more channels of the Apache log4j 1.x tracing domain.</p>
<p><b>--log4j2</b></p>
<p>Add context fields to be recorded to the event records of one or more channels of the Apache Log4j 2 tracing domain.</p>
<p><b>-u</b>, <b>--userspace</b></p>
<p>Add context fields to be recorded to the event records of one or more channels of the user space tracing domain.</p> <h3>Recording target</h3>
<p><b>-c</b> <i>CHANNEL</i>, <b>--channel</b>=<i>CHANNEL</i></p>
<p>Add context fields to be recorded to the event records of a channel named <i>CHANNEL</i> instead of all the channels of the selected recording session.</p>
<p><b>-s</b> <i>SESSION</i>, <b>--session</b>=<i>SESSION</i></p>
<p>Add context fields to be recorded to the event records of one or more channels of the recording session named <i>SESSION</i> instead of the current recording session.</p> <h3>Context field type</h3>
<p><b>--list</b></p>
<p>List the available context field types.</p><p>You may NOT use this option with the <b>--channel</b>, <b>--session</b>, or <b>--type</b> options.</p> <p><b>-t</b> <i>TYPE</i>, <b>--type</b>=<i>TYPE</i></p>
<p>Add a context field having the type <i>TYPE</i> to be recorded.</p><p>Repeat this option to add more than one context field.</p> <h3>Program information</h3>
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
<p><b>Example 1. List the available context field types.</b></p> <p>See the <b>--list</b> option.</p>
 <pre>$ lttng add-context --list</pre> <p><b>Example 2. Add a single statically-known context field to be recorded to all the Linux kernel channels of the current recording session.</b></p>  <pre>$ lttng add-context --kernel --type=pid</pre> <p><b>Example 3. Add three statically-known context fields to be recorded to a specific user space channel of a specific recording session.</b></p> <p>See the <b>--session</b> and <b>--channel</b> options.</p>
 <pre>$ lttng add-context --userspace --session=my-session \
                    --channel=my-channel \
                    --type=vpid --type=procname --type=ip</pre> <p><b>Example 4. Add a perf counter context field to be recorded to a specific Linux kernel channel of the current recording session.</b></p> <p>See the <b>--channel</b> option.</p>
 <pre>$ lttng add-context --kernel --channel=my-channel \
                    --type=perf:cpu:cache-misses</pre> <p><b>Example 5. Add an LTTng application-specific context field to be recorded to all the JUL channels of the current recording session.</b></p>  <pre>$ lttng add-context --jul --type='$app.my_server:user_cnt'</pre> <h2>RESOURCES</h2>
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
<p><b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1), <b>lttng-enable-channel</b>(1), <b>lttng-concepts</b>(7)</p>
