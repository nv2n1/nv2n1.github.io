---
title: "babeltrace2-sink.ctf.fs(7)"
name: "babeltrace2-sink-ctf-fs"
section: "7"
letter: "b"
url: "/docs/linux/man/7-babeltrace2-sink-ctf-fs/"
description: "babeltrace2-sink.ctf.fs – Babeltrace 2: File system CTF sink component class"
---

<p>babeltrace2-sink.ctf.fs – Babeltrace 2: File system CTF sink component class</p> <h2>DESCRIPTION</h2>
<p>A Babeltrace 2 <b>sink.ctf.fs</b> component writes the messages it consumes to one or more CTF (see &lt;https://diamon.org/ctf/&gt;) 1.8 or CTF 2 traces on the file system.</p>
 <pre>            +-------------+
            | sink.ctf.fs |
            |             +--&gt; CTF trace(s) on
Messages --&gt;@ in          |    the file system
            +-------------+</pre> <p>See <b>babeltrace2-intro</b>(7) to learn more about the Babeltrace 2 project and its core concepts.</p>
<p>The <b>ctf-version</b> parameter controls the CTF version of the resulting traces.</p>
<p>As of this version, a <b>sink.ctf.fs</b> component may only write:</p>
<p>CTF 1.8 traces</p>
<p>When working under version 0 of the Message Interchange Protocol (MIP).</p>
<p>CTF 2 traces</p>
<p>When working under version 1 of the MIP.</p>
<p>Therefore, the &quot;get supported MIP versions&quot; method of a <b>sink.ctf.fs</b> component class reports to support only MIP 0 with the <b>ctf-version</b> parameter set to <b>1</b> and only MIP 1 with <b>ctf-version</b> set to <b>2</b>.</p>
<p>A <b>sink.ctf.fs</b> component doesn’t merge traces: it writes the messages of different input traces to different output traces.</p> <h3>Trace IR to CTF 1.8 translation</h3>
<p>A <b>sink.ctf.fs</b> component makes a best effort to write CTF 1.8 traces that are semantically equivalent to the input traces. As of this version, with the <b>ctf-version</b> parameter set to <b>1</b>, the following field class translations can occur:</p>

<p>•The component translates a boolean field class to a CTF unsigned 8-bit integer field class.</p><p>The value of the unsigned integer field is 0 when the value of the boolean field is false and 1 when it’s true.</p> 
<p>•The component translates a bit array field to a CTF unsigned integer field class having the same length.</p>

<p>•The component translates an option field class to a CTF variant field class where the options are an empty structure field class and the optional field class itself.</p><p>The empty structure field is selected when the option field has no field.</p> <p>In all the cases above, the component adds a comment in the metadata stream, above the field class, to indicate that a special translation occurred.</p>
<p>The component doesn’t translate any user attribute: a CTF 1.8 metadata stream has no way to represent them.</p> <h3>Trace IR to CTF 2 translation</h3>
<p>As of this version, with the <b>ctf-version</b> parameter set to <b>2</b>:</p>

<p>•The component sets the <b>sink.ctf.fs</b> attribute, under the <b>babeltrace.org,2020</b> namespace, of the preamble fragment to <b>true</b>.</p>

<p>•The structure member class names of packet context field classes having a CTF 2 role have the metadata stream UUID as a prefix to avoid clashes with user member classes.</p><p>For example, the packet content length member class could be named <b>afe9ed0e-ce73-413f-8956-83663bab2047-content_size</b>.</p> 
<p>•The component translates an event class log level to the <b>log-level</b> attribute under the <b>babeltrace.org,2020</b> namespace as such:</p><p><b>BT_EVENT_CLASS_LOG_LEVEL_EMERGENCY</b></p>
<p><b>&quot;emergency&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_ALERT</b></p>
<p><b>&quot;alert&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_CRITICAL</b></p>
<p><b>&quot;critical&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_ERROR</b></p>
<p><b>&quot;error&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_WARNING</b></p>
<p><b>&quot;warning&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_NOTICE</b></p>
<p><b>&quot;notice&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_INFO</b></p>
<p><b>&quot;info&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_DEBUG_SYSTEM</b></p>
<p><b>&quot;debug:system&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_DEBUG_PROGRAM</b></p>
<p><b>&quot;debug:program&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_DEBUG_PROCESS</b></p>
<p><b>&quot;debug:process&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_DEBUG_MODULE</b></p>
<p><b>&quot;debug:module&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_DEBUG_UNIT</b></p>
<p><b>&quot;debug:unit&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_DEBUG_FUNCTION</b></p>
<p><b>&quot;debug:function&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_DEBUG_LINE</b></p>
<p><b>&quot;debug:line&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_DEBUG</b></p>
<p><b>&quot;debug:debug&quot;</b></p> 
<p>•The component translates an event class EMF URI to the <b>emf-uri</b> attribute under the <b>babeltrace.org,2020</b> namespace as a JSON string.</p>

<p>•When the component needs to generate a length/selector field class <i></i><b>F</b> for dynamic field classes without a length/selector field:</p>
<p>•The structure member name of <i></i><b>F</b> is unspecified.</p>

<p>•<i></i><b>F</b> contains the attribute <b>is-key-only</b>, under the <b>babeltrace.org,2020</b> namespace, set to <b>true</b>.</p> 
<p>•The component doesn’t translate trace and stream user attributes: a CTF 2 metadata stream has no way to represent them.</p> <h3>Input message constraints</h3>
<p>Because of limitations in CTF regarding how discarded events and packets are encoded:</p>

<p>•If a stream class supports discarded events and the <b>ignore-discarded-events</b> parameter is NOT true:</p>
<p>•The stream class must support packets.</p>

<p>•Discarded events messages must have times.</p>

<p>•Any discarded events message must occur between a packet end and a packet beginning message.</p>

<p>•The beginning time of a discarded events message must be the same as the time of the last packet end message.</p>

<p>•The end time of a discarded events message must be the same as the time of the next packet end message.</p>

<p>•Time ranges of discarded events messages must not overlap.</p> 
<p>•If a stream class supports discarded packets and the <b>ignore-discarded-packets</b> parameter is NOT true:</p>
<p>•The stream class must support packets.</p>

<p>•Discarded packets messages must have times.</p>

<p>•The beginning time of a discarded events message must be the same as the time of the last packet end message.</p>

<p>•The end time of a discarded events message must be the same as the time of the next packet beginning message.</p>

<p>•Time ranges of discarded packets messages must not overlap.</p> <p>The messages which a <b>source.ctf.fs</b> component creates satisfy all the requirements above.</p>
<p>If a discarded events or packets message has no events/packets count, then the <b>sink.ctf.fs</b> component adds 1 to the counter of the corresponding CTF stream.</p> <h3>Alignment and byte order</h3>
<p>A <b>sink.ctf.fs</b> component always aligns data fields as such:</p>
<p>Fixed-length bit array fields with a size which isn’t a multiple of 8</p>
<p>1-bit.</p>
<p>All other scalar fields (fixed-length bit array, null-terminated string, BLOB)</p>
<p>8-bit.</p>
<p>The component writes fields using the native byte order of the machine. As of this version, there’s no way to force a custom byte order.</p> <h3>Output path</h3>
<p>The path of a CTF trace is the directory which directly contains the metadata and data stream files.</p>
<p>The current strategy to build a path in which to write the streams of a given input trace is, in this order:</p>

<p>1.If the <b>assume-single-trace</b> parameter is true, then the output trace path to use for the single input trace is the directory specified by the <b>path</b> parameter.</p>

<p>2.If the component recognizes the input trace as an LTTng (2.11 or greater) trace, then it checks specific trace environment values to build a trace path relative to the directory specified by the <b>path</b> parameter:</p><p>Linux kernel domain</p>  <pre><i>HOST</i>/<i>SNAME</i>-<i>STIME</i>/kernel</pre> <p>User space domain, per-UID buffering</p>  <pre><i>HOST</i>/<i>SNAME</i>-<i>STIME</i>/ust/uid/<i>UID</i>/<i>ARCHW</i>-bit</pre> <p>User space domain, per-PID buffering</p>  <pre><i>HOST</i>/<i>SNAME</i>-<i>STIME</i>/ust/pid/<i>PNAME</i>-<i>PID</i>-<i>PTIME</i></pre> <p>With:</p>
<p><i>HOST</i></p>
<p>Target hostname.</p>
<p><i>SNAME</i></p>
<p>Tracing session name.</p>
<p><i>STIME</i></p>
<p>Tracing session creation date/time.</p>
<p><i>UID</i></p>
<p>User ID.</p>
<p><i>ARCHW</i></p>
<p>Architecture width (<b>32</b> or <b>64</b>).</p>
<p><i>PNAME</i></p>
<p>Process name.</p>
<p><i>PID</i></p>
<p>Process ID.</p>
<p><i>PTIME</i></p>
<p>Process date/time.</p> 
<p>3.If the input trace has a name, then the component sanitizes this name and uses it as a relative path to the directory specified by the <b>path</b> parameter.</p><p>The trace name sanitization operation:</p>

<p>•Replaces <b>.</b> subdirectories with <b>_</b>.</p>

<p>•Replaces <b>..</b> subdirectories with <b>__</b>.</p>

<p>•Removes any trailing <b>/</b> character.</p> 
<p>4.The component uses the subdirectory <b>trace</b> relative to the directory specified by the <b>path</b> parameter.</p>
<p>In all the cases above, if the effective output trace path already exists on the file system, then the component appends a numeric suffix to the name of the last subdirectory. The suffix starts at 0 and increments until the path doesn’t exist.</p> <h2>INITIALIZATION PARAMETERS</h2>
<p><b>assume-single-trace</b>=<i>VAL</i> [optional boolean]</p>
<p>If <i>VAL</i> is true, then assume that the component only receives messages related to a single input trace.</p><p>This parameter affects how the component builds the output trace path (see “Output path”).</p>
<p>Default: false.</p> <p><b>ctf-version</b>=<i>VERSION</i> [optional string]</p>
<p>Write traces following version <i>VERSION</i> of CTF, where <i>VERSION</i> is one of:</p><p><b>1</b>, <b>1.8</b></p>
<p>CTF 1.8.</p>
<p><b>2</b>, <b>2.0</b></p>
<p>CTF 2.</p>
<p>Default: <b>2</b>.</p> <p><b>ignore-discarded-events</b>=<i>VAL</i> [optional boolean]</p>
<p>If <i>VAL</i> is true, then ignore discarded events messages.</p><p>Default: false.</p> <p><b>ignore-discarded-packets</b>=<i>VAL</i> [optional boolean]</p>
<p>If <i>VAL</i> is true, then ignore discarded packets messages.</p><p>Default: false.</p> <p><b>path</b>=<i>PATH</i> [string]</p>
<p>Base output path.</p><p>See “Output path” to learn how the component uses this parameter to build the output path for a given input trace.</p> <p><b>quiet</b>=<i>VAL</i> [optional boolean]</p>
<p>If <i>VAL</i> is true, then don’t write anything to the standard output.</p><p>Default: false.</p> <h2>PORTS</h2> <pre>+-------------+
| sink.ctf.fs |
|             |
@ in          |
+-------------+</pre> <h3>Input</h3>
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
<p><b>babeltrace2-intro</b>(7), <b>babeltrace2-plugin-ctf</b>(7)</p>
