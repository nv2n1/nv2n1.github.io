---
title: "babeltrace2-plugin-ctf(7)"
name: "babeltrace2-plugin-ctf"
section: "7"
letter: "b"
url: "/docs/linux/man/7-babeltrace2-plugin-ctf/"
description: "babeltrace2-plugin-ctf – Babeltrace 2: CTF plugin"
---

<p>babeltrace2-plugin-ctf – Babeltrace 2: CTF plugin</p> <h2>DESCRIPTION</h2>
<p>The Babeltrace 2 <b>ctf</b> plugin contains component classes to read and write traces following the Common Trace Format (see &lt;https://diamon.org/ctf/&gt;).</p>
<p>See <b>babeltrace2-intro</b>(7) to learn more about the Babeltrace 2 project and its core concepts.</p> <h2>COMPONENT CLASSES</h2>
<p><b>source.ctf.fs</b></p>
<p>Opens a CTF trace on the file system and emits the messages of its data stream files.</p><p>See <b>babeltrace2-source.ctf.fs</b>(7).</p> <p><b>source.ctf.lttng-live</b></p>
<p>Connects to an LTTng (see &lt;https://lttng.org/&gt;) relay daemon and emits the messages of the received CTF data streams.</p><p>See <b>babeltrace2-source.ctf.lttng-live</b>(7).</p> <p><b>sink.ctf.fs</b></p>
<p>Writes the consumed messages as one or more CTF traces on the file system.</p><p>See <b>babeltrace2-sink.ctf.fs</b>(7).</p> <h2>BUGS</h2>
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
<p><b>babeltrace2-intro</b>(7), <b>babeltrace2-source.ctf.fs</b>(7), <b>babeltrace2-source.ctf.lttng-live</b>(7), <b>babeltrace2-sink.ctf.fs</b>(7)</p>
