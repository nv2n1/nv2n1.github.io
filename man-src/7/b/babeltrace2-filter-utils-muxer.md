---
title: "babeltrace2-filter.utils.muxer(7)"
name: "babeltrace2-filter-utils-muxer"
section: "7"
letter: "b"
url: "/docs/linux/man/7-babeltrace2-filter-utils-muxer/"
description: "babeltrace2-filter.utils.muxer – Babeltrace 2: Message muxer filter component class"
---

<p>babeltrace2-filter.utils.muxer – Babeltrace 2: Message muxer filter component class</p> <h2>DESCRIPTION</h2>
<p>A Babeltrace 2 <b>filter.utils.muxer</b> message iterator muxes the messages that it consumes from one or more upstream message iterators into a linear sequence of messages ordered by time.</p>
 <pre>            +-----------------+
            | flt.utils.muxer |
            |                 |
Messages --&gt;@ in0         out @--&gt; Sorted messages
Messages --&gt;@ in1             |
Messages --&gt;@ in2             |
            @ in3             |
            +-----------------+</pre> <p>See <b>babeltrace2-intro</b>(7) to learn more about the Babeltrace 2 project and its core concepts.</p>
<p>A <b>filter.utils.muxer</b> message iterator doesn’t alter the messages it consumes: it only sorts them.</p>
<p>The message iterator creates one upstream message iterator per connected input port.</p>

<p><br/>
<b>Note</b></p><p>To support muxing messages with different default clock classes, the message iterator converts the message times to nanoseconds from the common origin (Unix epoch, for example). This means that the resulting message sequence could be incorrect if one or more clock classes have a frequency which is greater than 1 GHz.</p>
 <h2>PORTS</h2> <pre>+-----------------+
| flt.utils.muxer |
|                 |
@ in0         out @
@ ...             |
+-----------------+</pre> <h3>Input</h3>
<p><b>inN</b>, where <b>N</b> is a decimal integer starting at 0</p>
<p>Input port on which a <b>filter.utils.muxer</b> message iterator creates an upstream message iterator to consumes messages from.</p><p>When the component is initialized, its only input port is <b>in0</b>. When you connect the <b>in0</b> port, the component creates the <b>in1</b> input port, and so on.</p>
<p>In other words, a <b>filter.utils.muxer</b> component always has an available input port.</p> <h3>Output</h3>
<p><b>out</b></p>
<p>Single output port.</p> <h2>BUGS</h2>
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
