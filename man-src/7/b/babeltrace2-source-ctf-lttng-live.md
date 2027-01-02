---
title: "babeltrace2-source.ctf.lttng-live(7)"
name: "babeltrace2-source-ctf-lttng-live"
section: "7"
letter: "b"
url: "/docs/linux/man/7-babeltrace2-source-ctf-lttng-live/"
description: "babeltrace2-source.ctf.lttng-live – Babeltrace 2: LTTng live source component class"
---

<p>babeltrace2-source.ctf.lttng-live – Babeltrace 2: LTTng live source component class</p> <h2>DESCRIPTION</h2>
<p>A Babeltrace 2 <b>source.ctf.lttng-live</b> message iterator connects to a local or remote LTTng (see &lt;https://lttng.org/&gt;) relay daemon, receives the streams of a specific tracing session, and emits corresponding messages.</p>
 <pre>CTF streams over
LTTng live (TCP)
  |
  |   +--------------------+
  |   | src.ctf.lttng-live |
  '--&gt;|                    |
      |                out @--&gt; Sorted messages of one
      +--------------------+    or more streams</pre> <p>More information about LTTng live is available in the LTTng Documentation (see &lt;https://lttng.org/docs/#doc-lttng-live&gt;).</p>
<p>See <b>babeltrace2-intro</b>(7) to learn more about the Babeltrace 2 project and its core concepts.</p>
<p>A <b>source.ctf.lttng-live</b> component has a single output port: its message iterator muxes (sorts) the messages from the various CTF data streams internally.</p>
<p>A <b>source.ctf.lttng-live</b> message iterator handles the messages of one, and only one LTTng tracing session. A single LTTng tracing session can contain one or more traces, depending on the active tracing domains and the configured user space buffering scheme.</p>
<p>The component connects to an LTTng relay daemon using the <b>inputs</b> parameter. This is an array of exactly one string which is the URL of the LTTng relay daemon to connect to.</p>
<p>By default, if the remote tracing session name doesn’t exist, then the message iterator returns &quot;try again later&quot;. This default mode makes the message iterator never end: even if the remote tracing session is destroyed, the message iterator keeps on waiting for a tracing session with the same name to exist. You can change this behaviour with the <b>session-not-found-action</b> initialization parameter.</p>

<p><br/>
<b>Note</b></p><p>As of this version, you can only create one message iterator per <b>source.ctf.lttng-live</b> component. This is because the LTTng live protocol accepts at most one client per tracing session per LTTng relay daemon.</p>
 <p>As of this version, a <b>source.ctf.lttng-live</b> component can connect to an LTTng relay daemon using the LTTng 2.4 or LTTng 2.15 protocol. The latter is required for CTF 2 (see &lt;https://diamon.org/ctf/&gt;) support.</p>
<p>The &quot;get supported MIP versions&quot; method of <b>source.ctf.lttng-live</b> always reports to support MIP versions 0 and 1. If you attempt to make a <b>source.ctf.lttng-live</b> component read a CTF 2 recording session within a trace processing graph configured with MIP 0, then the message iterator will fail at initialization or &quot;next&quot; method call time.</p> <h2>INITIALIZATION PARAMETERS</h2>
<p><b>inputs</b>=<i>URL</i> [array of one string]</p>
<p>Use <i>URL</i> to connect to the LTTng relay daemon.</p><p><i>URL</i> is an array of exactly one string of which the format is:</p>
 <pre>net[4]://<i>RDHOST</i>[:<i>RDPORT</i>]/host/<i>TGTHOST</i>/<i>SESSION</i></pre> <p><i>RDHOST</i></p>
<p>Host name or IP address of the LTTng relay daemon.</p>
<p><i>RDPORT</i></p>
<p>Listening port of the LTTng relay daemon.</p><p>If not specified, then the component uses the default port (5344).</p> <p><i>TGTHOST</i></p>
<p>Target host name or IP address.</p>
<p><i>SESSION</i></p>
<p>Name of the LTTng tracing session from which to receive data.</p> <p><b>session-not-found-action</b>=(<b>continue</b> | <b>fail</b> | <b>end</b>) [optional string]</p>
<p>When the message iterator doesn’t find the specified remote tracing session (<i>SESSION</i> part of the <b>inputs</b> parameter), do one of:</p><p><b>continue</b> (default)</p>
<p>Keep on trying, returning &quot;try again later&quot; to the downstream user until the tracing session exists.</p><p>With this action, the message iterator never ends, as the LTTng live protocol cannot currently indicate that a tracing session will never exist.</p> <p><b>fail</b></p>
<p>Fail.</p>
<p><b>end</b></p>
<p>End.</p> <h2>PORTS</h2> <pre>+--------------------+
| src.ctf.lttng-live |
|                    |
|                out @
+--------------------+</pre> <h3>Output</h3>
<p><b>out</b></p>
<p>Single output port.</p> <h2>QUERY OBJECTS</h2> <h3>babeltrace.support-info</h3>
<p>See <b>babeltrace2-query-babeltrace.support-info</b>(7) to learn more about this query object.</p>
<p>For a string input which honors the LTTng live URL format (see the <b>inputs</b> parameter), the result object is 0.75.</p> <h3>sessions</h3>
<p>You can query the <b>sessions</b> object to get a list of available LTTng tracing sessions for a given LTTng relay daemon URL.</p>
<p>Parameters:</p>
<p><b>url</b>=<i>URL</i> [string]</p>
<p>Use <i>URL</i> to connect to the LTTng relay daemon.</p><p>The format of <i>URL</i> is:</p>
 <pre>net[4]://<i>RDHOST</i>[:<i>RDPORT</i>]</pre> <p><i>RDHOST</i></p>
<p>Host name or IP address of the LTTng relay daemon.</p>
<p><i>RDPORT</i></p>
<p>Listening port of the LTTng relay daemon.</p><p>If not specified, then the query operation uses the default port (5344).</p> <p>Result object (array of maps, one element for each available tracing session):</p>
<p><b>client-count</b> [unsigned integer]</p>
<p>Current number of LTTng live clients connected to the relay daemon to receive data from this tracing session.</p>
<p><b>session-name</b> [string]</p>
<p>Tracing session name.</p>
<p><b>stream-count</b> [unsigned integer]</p>
<p>Current number of CTF streams in this tracing sessions, including the metadata streams.</p>
<p><b>target-hostname</b> [string]</p>
<p>Hostname of the tracing session.</p><p>This isn’t necessarily the hostname of the relay daemon.</p> <p><b>timer-us</b> [unsigned integer]</p>
<p>Configured period (µs) of the live timer of the tracing session (see <b><a href="/docs/linux/man/1-lttng-create/">lttng-create</a></b>(1)).</p>
<p><b>trace-format</b> [string]</p>
<p>Format of the trace(s) of the tracing session amongst:</p><p><b>ctf-1.8</b></p>
<p>CTF 1.8 (see &lt;https://diamon.org/ctf/v1.8.3/&gt;)</p>
<p><b>ctf-2.0</b></p>
<p>CTF 2 (see &lt;https://diamon.org/ctf/&gt;)</p> <p><b>url</b> [string]</p>
<p>URL to use as the first element of the <b>inputs</b> parameter to connect to the same LTTng relay daemon and receive data from this tracing session.</p> <h2>BUGS</h2>
<p>If you encounter any issue or usability problem, please report it on the Babeltrace bug tracker (see &lt;https://bugs.lttng.org/projects/babeltrace&gt;).</p> <h2>RESOURCES</h2>
<p>The Babeltrace project shares some communication channels with the LTTng project (see &lt;https://lttng.org/&gt;).</p>

<p>•Babeltrace website (see &lt;https://babeltrace.org/&gt;)</p>

<p>•Mailing list (see &lt;https://lists.lttng.org&gt;) for support and development: <b>lttng-dev@lists.lttng.org</b></p>

<p>•IRC channel (see &lt;irc://irc.oftc.net/lttng&gt;): <b>#lttng</b> on <b>irc.oftc.net</b></p>

<p>•Bug tracker (see &lt;https://bugs.lttng.org/projects/babeltrace&gt;)</p>

<p>•Git repository (see &lt;https://git.efficios.com/?p=babeltrace.git&gt;)</p>

<p>•GitHub project (see &lt;https://github.com/efficios/babeltrace&gt;)</p>

<p>•Continuous integration (see &lt;https://ci.lttng.org/view/Babeltrace/&gt;)</p>

<p>•Code review (see &lt;https://review.lttng.org/q/project:babeltrace&gt;)</p> <h2>AUTHORS</h2>
<p>The Babeltrace 2 project is the result of hard work by many regular developers and occasional contributors.</p>
<p>The current project maintainer is Jérémie Galarneau &lt;mailto:jeremie.galarneau@efficios.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>This component class is part of the Babeltrace 2 project.</p>
<p>Babeltrace is distributed under the MIT license (see &lt;https://opensource.org/licenses/MIT&gt;).</p> <h2>SEE ALSO</h2>
<p><b>babeltrace2-intro</b>(7), <b>babeltrace2-plugin-ctf</b>(7), <b><a href="/docs/linux/man/8-lttng-relayd/">lttng-relayd</a></b>(8), <b><a href="/docs/linux/man/1-lttng-create/">lttng-create</a></b>(1)</p>
