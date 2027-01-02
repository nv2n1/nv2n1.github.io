---
title: "babeltrace2-query-babeltrace.support-info(7)"
name: "babeltrace2-query-babeltrace-support-info"
section: "7"
letter: "b"
url: "/docs/linux/man/7-babeltrace2-query-babeltrace-support-info/"
description: "babeltrace2-query-babeltrace.support-info – Babeltrace 2: Support info query object"
---

<p>babeltrace2-query-babeltrace.support-info – Babeltrace 2: Support info query object</p> <h2>DESCRIPTION</h2>
<p>The <b>babeltrace.support-info</b> Babeltrace 2 query object indicates, for a given source component class, whether or not its instance can handle a given input, and if so, what’s the confidence of this support.</p>
<p>Said input can be a simple string, an existing file path, or an existing directory path. Components which expect some form of URI can handle a string input, while components which expect an existing file or directory can handle a file/directory path input.</p>
<p>When the query method of the source component class replies that its component can handle a given input, it can also specify the name of a group in which to put that input. All the inputs of a given group, for a given component class, should be passed when instantiating the component class as its <b>inputs</b> initialization parameter (array of strings).</p>
<p>The <b>babeltrace2-convert</b>(1) command queries this object from specific source component classes to find the most appropriate for a given non-option argument.</p> <h2>PARAMETERS</h2>
<p><b>input</b>=<i>INPUT</i> [string]</p>
<p>Check input <i>INPUT</i>.</p><p>Depending on the <b>type</b> parameter, this is a simple string, a file path, or a directory path.</p> <p><b>type</b>=(<b>string</b> | <b>file</b> | <b>directory</b>) [string]</p>
<p>Input type, one of:</p><p><b>string</b></p>
<p><b>input</b> parameter is a simple string.</p>
<p><b>file</b></p>
<p><b>input</b> parameter is a file path.</p>
<p><b>directory</b></p>
<p><b>input</b> parameter is a directory path.</p><p>It’s expected that the query method don’t recurse into this directory: the result object indicates whether or not the component class supports this specific directory (<b>input</b>).</p> <h2>RESULT OBJECT</h2>
<p>The result object can be one of:</p>

<p>•A simple real value which is the weight, between 0 and 1, of the support by the component class for the given input.</p><p>A weight of 0 means the input is unsupported while a weight of 1 means it’s fully supported. Any value in between shows how confident the component class is about the support of the given input.</p> 
<p>•A map with a weight and an optional group name.</p>
<p>When it’s a map, the expected entries are:</p>
<p><b>group</b>=<i>GROUP-NAME</i> [optional string]</p>
<p>Put the given input into a group named <i>GROUP-NAME</i> for this component class.</p><p>If this entry is missing, then the given input gets its own, unique group.</p> <p><b>weight</b>=<i>WEIGHT</i> [real]</p>
<p>Weight, between 0 and 1, of the support by the component class for the given input.</p><p>The semantics are the same as when the result object is a simple real value.</p> <h2>EXAMPLES</h2> <h3>Query parameters</h3>
<p><b>Example 1. String input.</b></p>
 <pre>input: net://relayd177/host/node23/active
type: string</pre> <p><b>Example 2. File path input.</b></p>
 <pre>input: /home/user/traces/2019-08-26/quad.tr
type: file</pre> <h3>Result object</h3>
<p><b>Example 3. Simple weight (unique group).</b></p>
 <pre>0.5</pre> <p><b>Example 4. Weight and specific group.</b></p>
 <pre>group: 63a4b7e5-37f0-4254-a048-a0cff9e5b761
weight: 0.75</pre> <p><b>Example 5. Weight within a map (unique group).</b></p>
 <pre>weight: 0.6</pre> <h2>BUGS</h2>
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
