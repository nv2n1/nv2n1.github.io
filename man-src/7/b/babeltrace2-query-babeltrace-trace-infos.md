---
title: "babeltrace2-query-babeltrace.trace-infos(7)"
name: "babeltrace2-query-babeltrace-trace-infos"
section: "7"
letter: "b"
url: "/docs/linux/man/7-babeltrace2-query-babeltrace-trace-infos/"
description: "babeltrace2-query-babeltrace.trace-infos – Babeltrace 2: Trace infos query object"
---

<p>babeltrace2-query-babeltrace.trace-infos – Babeltrace 2: Trace infos query object</p> <h2>DESCRIPTION</h2>
<p>The <b>babeltrace.trace-infos</b> Babeltrace 2 query object indicates time range information about specific traces and their streams, and which output ports of an eventual source component will serve the messages for a given stream.</p>
<p>The <b>babeltrace2-convert</b>(1) command queries this object from all the source component classes to support the <b>--stream-intersection</b> feature.</p> <h2>PARAMETERS</h2>
<p>The parameters for this query operation are exactly the same as you would pass as the initialization parameters of a component created from the queried component class.</p> <h2>RESULT OBJECT</h2>
<p>The result object is an array of trace info maps (see “Trace info map”).</p> <h3>Trace info map</h3>
<p>A trace info map contains:</p>
<p><b>stream-infos</b>=<i>STREAM-INFOS</i> [array of stream info maps]</p>
<p>Stream info maps (see “Stream info map”) for this trace.</p> <h3>Stream info map</h3>
<p>A stream info map contains:</p>
<p><b>range-ns</b>=<i>RANGE</i> [range map]</p>
<p>The time range of this stream, a map containing:</p><p><b>begin</b>=<i>NS</i> [signed integer]</p>
<p>Beginning time of this stream (nanoseconds since the origin of the default clock class of the stream class).</p>
<p><b>end</b>=<i>NS</i> [signed integer]</p>
<p>End time of this stream (nanoseconds since the origin of the default clock class of the stream class).</p> <p><b>port-name</b>=<i>PORT-NAME</i> [string]</p>
<p>For an eventual source component initialized with the same parameters: name of the output port which serves the messages of this stream.</p> <h2>EXAMPLES</h2> <h3>Result object</h3>
<p><b>Example 1. Two trace infos: one with three stream infos, one with two stream infos.</b></p>
 <pre>- stream-infos:
  - range-ns:
      begin: 1509556764975082000
      end: 1509557102181554400
    port-name: trace0-cpu0
  - range-ns:
      begin: 1509556764947050800
      end: 1509557102182771000
    port-name: trace0-cpu1
  - range-ns:
      begin: 1509556764956409300
      end: 1509557102182770400
    port-name: trace0-cpu2
- stream-infos:
  - range-ns:
      begin: 1509556764918082000
      end: 1509557103849928400
    port-name: trace1-cpu0
  - range-ns:
      begin: 1509556761888820000
      end: 1509557109928100400
    port-name: trace1-cpu1</pre> <h2>BUGS</h2>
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
<p>This query object is part of the Babeltrace 2 project.</p>
<p>Babeltrace is distributed under the MIT license (see &lt;https://opensource.org/licenses/MIT&gt;).</p> <h2>SEE ALSO</h2>
<p><b>babeltrace2-intro</b>(7), <b>babeltrace2-query</b>(1), <b>babeltrace2-convert</b>(1)</p>
