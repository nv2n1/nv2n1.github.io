---
title: "babeltrace2-sink.utils.counter(7)"
name: "babeltrace2-sink-utils-counter"
section: "7"
letter: "b"
url: "/docs/linux/man/7-babeltrace2-sink-utils-counter/"
description: "babeltrace2-sink.utils.counter – Babeltrace 2: Message counter sink component class"
---

<p>babeltrace2-sink.utils.counter – Babeltrace 2: Message counter sink component class</p> <h2>DESCRIPTION</h2>
<p>A Babeltrace 2 <b>sink.utils.counter</b> component prints to the standard output the number of messages it consumes with a count for each type.</p>
 <pre>            +--------------------+
            | sink.utils.counter |
            |                    +--&gt; Statistics to the
Messages --&gt;@ in                 |    standard output
            +--------------------+</pre> <p>See <b>babeltrace2-intro</b>(7) to learn more about the Babeltrace 2 project and its core concepts.</p>
<p>The output of the component looks like this:</p>
 <pre>        3842964 Event messages
              4 Stream beginning messages
              1 Stream end messages
             18 Packet beginning messages
             14 Packet end messages
            189 Discarded event messages
              0 Discarded packet messages
              3 Message iterator inactivity messages
        3843000 messages (TOTAL)</pre> <p>By default, a <b>sink.utils.counter</b> component prints a new block of statistics every 1000 consumed messages, whatever their types. You can use the <b>step</b> parameter to override this default period.</p>
<p>The component always prints a block of statistics when there’s no more messages to consume from its upstream message iterator and the last block was different.</p>
<p>By default, a <b>sink.utils.counter</b> component prints the count of messages for each type, even if this count is 0. You can make it hide the zero counts with the <b>hide-zero</b> parameter.</p> <h2>INITIALIZATION PARAMETERS</h2>
<p><b>hide-zero</b>=<i>VAL</i> [optional boolean]</p>
<p>If <i>VAL</i> is true, then don’t print the statistics lines where the count is zero.</p><p>Default: false.</p> <p><b>step</b>=<i>STEP</i> [optional unsigned integer]</p>
<p>Print a new block of statistics every <i>STEP</i> consumed messages instead of 1000.</p><p>If <i>STEP</i> is 0, then the component only prints statistics when there’s no more messages to consume.</p> <h2>PORTS</h2> <pre>+--------------------+
| sink.utils.counter |
|                    |
@ in                 |
+--------------------+</pre> <h3>Input</h3>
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
