---
title: "babeltrace2-sink.utils.dummy(7)"
name: "babeltrace2-sink-utils-dummy"
section: "7"
letter: "b"
url: "/docs/linux/man/7-babeltrace2-sink-utils-dummy/"
description: "babeltrace2-sink.utils.dummy – Babeltrace 2: Dummy sink component class"
---

<p>babeltrace2-sink.utils.dummy – Babeltrace 2: Dummy sink component class</p> <h2>DESCRIPTION</h2>
<p>A Babeltrace 2 <b>sink.utils.dummy</b> component consumes messages and discards them (does absolutely nothing with them).</p>
 <pre>            +------------------+
            | sink.utils.dummy |
            |                  |
Messages --&gt;@ in               |
            +------------------+</pre> <p>See <b>babeltrace2-intro</b>(7) to learn more about the Babeltrace 2 project and its core concepts.</p>
<p>A <b>sink.utils.dummy</b> sink component can be useful to run a trace processing graph with no sink side effect, for example to perform benchmarks. Prefer a <b>sink.utils.dummy</b> component class for such tasks to, for example, a <b>sink.text.pretty</b> component and sending its output to <b>/dev/null</b>, as a <b>sink.text.pretty</b> component still performs formatting operations.</p> <h2>PORTS</h2> <pre>+------------------+
| sink.utils.dummy |
|                  |
@ in               |
+------------------+</pre> <h3>Input</h3>
<p><b>in</b></p>
<p>Single input port.</p> <h2>BUGS</h2>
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
<p><b>babeltrace2-intro</b>(7), <b>babeltrace2-plugin-utils</b>(7)</p>
