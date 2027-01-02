---
title: "babeltrace2-source.text.dmesg(7)"
name: "babeltrace2-source-text-dmesg"
section: "7"
letter: "b"
url: "/docs/linux/man/7-babeltrace2-source-text-dmesg/"
description: "babeltrace2-source.text.dmesg – Babeltrace 2: Linux kernel ring buffer source component class"
---

<p>babeltrace2-source.text.dmesg – Babeltrace 2: Linux kernel ring buffer source component class</p> <h2>DESCRIPTION</h2>
<p>A Babeltrace 2 <b>source.text.dmesg</b> message iterator reads the lines of a Linux kernel ring buffer, as printed by the <b><a href="/docs/linux/man/1-dmesg/">dmesg</a></b>(1) tool, and emits corresponding event messages.</p>
 <pre>Linux kernel ring buffer
lines (file or standard input)
  |
  |   +----------------+
  |   | src.text.dmesg |
  '--&gt;|                |
      |            out @--&gt; Messages (single stream)
      +----------------+</pre> <p>See <b>babeltrace2-intro</b>(7) to learn more about the Babeltrace 2 project and its core concepts.</p>
<p>A <b>source.text.dmesg</b> message iterator names the events it creates <b>string</b>. Each event contain a single payload string field named <b>str</b> which contains the corresponding ring buffer line.</p>
<p>By default, a <b>source.text.dmesg</b> message iterator reads the lines of the standard input stream. You can make the message iterator read the lines of a text file instead with the <b>path</b> parameter.</p>
<p>By default, the message iterator tries to extract the timestamps of the kernel ring buffer lines and use them as the timestamps of the created events. A typical <b><a href="/docs/linux/man/1-dmesg/">dmesg</a></b>(1) line looks like this:</p>
 <pre>[87166.510937] PM: Finishing wakeup.</pre> <p>The <b>[87166.510937]</b> part is the timestamp to extract. When this information is available, the component creates a clock class which does NOT have the Unix epoch as its origin.</p>
<p>You can make the message iterator not extract timestamps from lines with the <b>no-extract-timestamp</b> parameter.</p>

<p><br/>
<b>Note</b></p><p>It’s possible that the output of <b><a href="/docs/linux/man/1-dmesg/">dmesg</a></b>(1) contains unsorted lines, that is, their timestamps go back in time. You can see this with the <b>--show-delta</b> option of <b><a href="/docs/linux/man/1-dmesg/">dmesg</a></b>(1): some time differences can be negative.</p>
<p>This is due to a 2019 change (see &lt;https://lwn.net/Articles/780556/&gt;) to the API of the kernel ring buffer.</p>
<p>As of this version, a <b>source.text.dmesg</b> message iterator requires that the input kernel ring buffer lines be sorted by timestamp (when they have timestamps), failing otherwise.</p>
 <h2>INITIALIZATION PARAMETERS</h2>
<p><b>no-extract-timestamp</b>=<i>VAL</i> [optional boolean]</p>
<p>If <i>VAL</i> is true, then do NOT extract timestamps from the kernel ring buffer lines: set the <b>str</b> payload field of the created event to the whole line, including any timestamp prefix.</p><p>Default: false.</p> <p><b>path</b>=<i>PATH</i> [optional string]</p>
<p>Read the kernel ring buffer lines from the file <i>PATH</i> instead of the standard input stream.</p> <h2>PORTS</h2> <pre>+----------------+
| src.text.dmesg |
|                |
|            out @
+----------------+</pre> <h3>Output</h3>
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
<p><b>babeltrace2-plugin-text</b>(7), <b>babeltrace2-intro</b>(7)</p>
