---
title: "babeltrace2-plugin-text(7)"
name: "babeltrace2-plugin-text"
section: "7"
letter: "b"
url: "/docs/linux/man/7-babeltrace2-plugin-text/"
description: "babeltrace2-plugin-text – Babeltrace 2: Plain text plugin"
---

<p>babeltrace2-plugin-text – Babeltrace 2: Plain text plugin</p> <h2>DESCRIPTION</h2>
<p>The Babeltrace 2 <b>text</b> plugin contains component classes which read or write plain text data.</p>
<p>See <b>babeltrace2-intro</b>(7) to learn more about the Babeltrace 2 project and its core concepts.</p> <h2>COMPONENT CLASSES</h2>
<p><b>source.text.dmesg</b></p>
<p>Reads the lines of a Linux kernel ring buffer, that is, the output of the <b><a href="/docs/linux/man/1-dmesg/">dmesg</a></b>(1) tool, and emits each line as an event message.</p><p>See <b>babeltrace2-source.text.dmesg</b>(7).</p> <p><b>sink.text.details</b></p>
<p>Deterministically prints the messages it consumes with details to the standard output.</p><p>See <b>babeltrace2-sink.text.details</b>(7).</p> <p><b>sink.text.pretty</b></p>
<p>Pretty-prints the messages it consumes to the standard output or to a file.</p><p>This is equivalent to the <b>text</b> output format of <b><a href="/docs/linux/man/1-babeltrace/">babeltrace</a></b>(1) (Babeltrace 1).</p>
<p>See <b>babeltrace2-sink.text.pretty</b>(7).</p> <h2>BUGS</h2>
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
<p>This plugin is part of the Babeltrace 2 project.</p>
<p>Babeltrace is distributed under the MIT license (see &lt;https://opensource.org/licenses/MIT&gt;).</p> <h2>SEE ALSO</h2>
<p><b>babeltrace2-intro</b>(7), <b>babeltrace2-source.text.dmesg</b>(7), <b>babeltrace2-sink.text.details</b>(7), <b>babeltrace2-sink.text.pretty</b>(7)</p>
