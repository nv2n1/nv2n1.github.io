---
title: "babeltrace2-filter.utils.trimmer(7)"
name: "babeltrace2-filter-utils-trimmer"
section: "7"
letter: "b"
url: "/docs/linux/man/7-babeltrace2-filter-utils-trimmer/"
description: "babeltrace2-filter.utils.trimmer – Babeltrace 2: Trimmer filter component class"
---

<p>babeltrace2-filter.utils.trimmer – Babeltrace 2: Trimmer filter component class</p> <h2>DESCRIPTION</h2>
<p>A Babeltrace 2 <b>filter.utils.trimmer</b> message iterator discards all the consumed messages with a time less than a given beginning time and greater than a given end time. It effectively “cuts”, or trims trace streams.</p>
 <pre>            +-------------------+
            | flt.utils.trimmer |
            |                   |
Messages --&gt;@ in            out @--&gt; Less messages
            +-------------------+</pre> <p>See <b>babeltrace2-intro</b>(7) to learn more about the Babeltrace 2 project and its core concepts.</p>
<p>A <b>filter.utils.trimmer</b> message iterator makes its upstream message iterator seek the configured beginning time (see the <b>begin</b> parameter) before it starts to consume messages. This seeking operation can have an effect on the times of stream beginning, packet beginning, discarded events, and discarded packets messages so that they fall within the configured trimming time range.</p>
<p>As such, when a <b>filter.utils.trimmer</b> message iterator consumes a message of which the time is greater than the configured end time (see the <b>end</b> parameter), it can alter the time of stream end, packet end, discarded events, and discarded packets messages so that they fall within the configured trimming time range.</p>
<p>A <b>filter.utils.trimmer</b> message iterator requires that all the upstream messages it consumes have times, except for stream beginning and end messages, returning an error status otherwise.</p> <h2>INITIALIZATION PARAMETERS</h2>
<p><b>begin</b>=<i>TIME</i> [optional string or signed integer]</p>
<p>Set the beginning time of the trimming time range to <i>TIME</i>.</p><p>If <i>TIME</i> is a string, see below for its format. If <i>TIME</i> is a signed integer, then the component converts it to a string and treats it as such.</p>
<p>If you don’t specify this parameter, then the component discards no events until the end of the trimming time range.</p>
<p>The format of <i>TIME</i> when it’s a string is one of:</p>
 <pre><i>YYYY</i>-<i>MM</i>-<i>DD</i> <i>HH</i>:<i>II</i>[:<i>SS</i>[.<i>NANO</i>]]
<i>HH</i>:<i>II</i>[:<i>SS</i>[.<i>NANO</i>]]
[-]<i>SEC</i>[.<i>NANO</i>]</pre> <p><i>YYYY</i></p>
<p>4-digit year.</p>
<p><i>MM</i></p>
<p>2-digit month (January is <b>01</b>).</p>
<p><i>DD</i></p>
<p>2-digit day.</p>
<p><i>HH</i></p>
<p>2-digit hour (24-hour format).</p>
<p><i>II</i></p>
<p>2-digit minute.</p>
<p><i>SS</i></p>
<p>2-digit second.</p>
<p><i>NANO</i></p>
<p>Nanoseconds (up to nine digits).</p>
<p><i>SEC</i></p>
<p>Seconds since origin.</p>
<p>If <i>TIME</i> has no date information, then the message iterator uses the time of the first upstream message to determine the date.</p> <p><b>end</b>=<i>TIME</i> [optional string or signed integer]</p>
<p>Set the end time of the trimming time range to <i>TIME</i>.</p><p>If <i>TIME</i> is a string, see the <b>begin</b> parameter for its format. If <i>TIME</i> is a signed integer, then the component converts it to a string and treats it as such.</p>
<p>If you don’t specify this parameter, then the component discards no events from the beginning of the trimming time range.</p> <p><b>gmt</b>=<i>VAL</i> [optional boolean]</p>
<p>If <i>VAL</i> is true, then set the time zone of the <b>begin</b> and <b>end</b> parameters to GMT instead of the local time zone.</p><p>Default: false.</p> <h2>PORTS</h2> <pre>+-------------------+
| flt.utils.trimmer |
|                   |
@ in            out @
+-------------------+</pre> <h3>Input</h3>
<p><b>in</b></p>
<p>Single input port.</p> <h3>Output</h3>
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
