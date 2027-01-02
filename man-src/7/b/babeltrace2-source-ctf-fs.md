---
title: "babeltrace2-source.ctf.fs(7)"
name: "babeltrace2-source-ctf-fs"
section: "7"
letter: "b"
url: "/docs/linux/man/7-babeltrace2-source-ctf-fs/"
description: "babeltrace2-source.ctf.fs – Babeltrace 2: File system CTF source component class"
---

<p>babeltrace2-source.ctf.fs – Babeltrace 2: File system CTF source component class</p> <h2>DESCRIPTION</h2>
<p>A Babeltrace 2 <b>source.ctf.fs</b> message iterator reads one or more CTF 1.8 (see &lt;https://diamon.org/ctf/v1.8.3/&gt;) or CTF 2 (see &lt;https://diamon.org/ctf/&gt;) data streams on the file system and emits corresponding messages.</p>
 <pre>CTF data streams on
the file system
  |
  |   +---------------------+
  |   |      src.ctf.fs     |
  |   |                     |
  '--&gt;|    ...5c847 | 0 | 0 @--&gt; Stream 0 messages
      |    ...5c847 | 0 | 1 @--&gt; Stream 1 messages
      |    ...5c847 | 0 | 2 @--&gt; Stream 2 messages
      +---------------------+</pre> <p>See <b>babeltrace2-intro</b>(7) to learn more about the Babeltrace 2 project and its core concepts.</p> <h3>Input</h3>
<p>A <b>source.ctf.fs</b> component opens a single <i>logical</i> CTF trace. A logical CTF trace contains one or more <i>physical</i> CTF traces. A physical CTF trace on the file system is a directory which contains:</p>

<p>•One metadata stream file named <b>metadata</b>.</p>

<p>•One or more data stream files, that is, any file with a name that does not start with <b>.</b> and which isn’t <b>metadata</b>.</p>

<p>•<b>Optional</b>: One LTTng (see &lt;https://lttng.org/&gt;) index directory named <b>index</b>.</p>
<p>If the logical CTF trace to handle contains more than one physical CTF trace, then all the physical CTF traces, depending on the CTF version:</p>
<p>CTF 1.8</p>
<p>Must have a trace UUID and all UUIDs must be the same.</p>
<p>CTF 2</p>
<p>Must have a trace name and a trace unique ID (UID), and all trace namespaces (if any), names, and UIDs must be the same.</p>
<p>Opening more than one physical CTF trace to constitute a single logical CTF trace is needed to support LTTng’s tracing session rotation feature, for example (see <b><a href="/docs/linux/man/1-lttng-rotate/">lttng-rotate</a></b>(1) starting from LTTng 2.11). In that case, the component elects the largest metadata stream, considering the total count of data stream classes and event record classes, as the one to use to decode the data streams of all the physical traces.</p>
<p>You specify which physical CTF traces to open and read with the <b>inputs</b> array parameter. Each entry in this array is the path to a physical CTF trace directory, that is, the directory directly containing the stream files.</p>
<p>A <b>source.ctf.fs</b> component doesn’t recurse into directories to find CTF traces. However, the component class provides the <b>babeltrace.support-info</b> query object which indicates whether or not a given directory looks like a CTF trace directory (see “<b>babeltrace.support-info</b>”).</p>
<p>The component creates one output port for each logical CTF data stream. More than one physical CTF data stream file can support a single logical CTF data stream (LTTng’s trace file rotation and tracing session rotation can cause this).</p>
<p>If two or more data stream files contain the same packets, then a <b>source.ctf.fs</b> message iterator reads each of them only once so that it never emits duplicated messages. This feature makes it possible, for example, to open overlapping LTTng snapshots (see &lt;https://lttng.org/docs/#doc-taking-a-snapshot&gt;) with a single <b>source.ctf.fs</b> component and silently discard the duplicated packets.</p> <h3>Trace quirks</h3>
<p>Many tracers produce CTF traces. A <b>source.ctf.fs</b> component makes some effort to support as many CTF traces as possible, even those with malformed streams.</p>
<p>In general, for a CTF 1.8 trace:</p>

<p>•If the <b>timestamp_begin</b> or <b>timestamp_end</b> packet context field class exists, but it’s not mapped to a clock class, and there’s only one clock class at this point in the metadata stream, then the component maps the field class to this unique clock class.</p>
<p>A <b>source.ctf.fs</b> component has special quirk handling for some LTTng (see &lt;https://lttng.org/&gt;) and barectf (see &lt;https://lttng.org/&gt;) traces, depending on the tracer version:</p>
<p>All LTTng versions</p> 
<p>•For CTF 1.8 traces, the component sets the origin of the <b>monotonic</b> clock class to the Unix epoch so that different LTTng traces are always correlatable.</p><p>This is the equivalent of setting the <b>force-clock-class-origin-unix-epoch</b> parameter to true.</p> 
<p>•For a given data stream, for all the contiguous last packets of which the <b>timestamp_end</b> context field is 0, the message iterator uses the time of the last event record of the packet as the time of the packet end message.</p><p>This is useful for the traces which <b><a href="/docs/linux/man/1-lttng-crash/">lttng-crash</a></b>(1) generates.</p> <p>LTTng-UST up to, but excluding, 2.11.0, LTTng-modules up to, but excluding, 2.9.13, LTTng-modules from 2.10.0 to 2.10.9</p> 
<p>•For a given packet, the message iterator uses the time of the last event record of the packet as the time of the packet end message, ignoring the <b>timestamp_end</b> packet context field.</p> <p>barectf up to, but excluding, 2.3.1</p> 
<p>•For a given packet, the message iterator uses the time of the first event record of the packet as the time of the packet beginning message, ignoring the <b>timestamp_begin</b> packet context field.</p> <h3>Message Interchange Protocol (MIP) specifics</h3>
<p>A <b>source.ctf.fs</b> component can open and decode, depending on the effective MIP version:</p>
<p>MIP 0</p>
<p>CTF 1.8 traces.</p>
<p>MIP 1</p>
<p>CTF 1.8 and CTF 2 traces.</p>
<p>While the CTF 1.8 metadata stream (TSDL) features naturally map to the MIP 0 API and the CTF 2 ones to the MIP 1 API, a <b>source.ctf.fs</b> component makes a best effort to represent CTF 1.8 features when working with MIP 1. In particular, a <b>source.ctf.fs</b> component:</p>

<p>•For an LTTng trace:</p>
<p>•Sets the namespace of any libbabeltrace2 trace to <b>lttng.org,2009</b>.</p>

<p>•Sets the origin of any libbabeltrace2 clock class to the Unix epoch.</p> 
<p>•If the UUID of a CTF trace is available, then sets the UID of the corresponding libbabeltrace2 trace to the textual representation of the trace UUID and its name to an empty string.</p>

<p>•Sets the UID of a libbabeltrace2 clock class to the textual representation of the UUID of its corresponding CTF clock class, if available.</p>

<p>•Makes the accuracy of any libbabeltrace2 clock class unknown.</p>
<p>When reading a CTF 2 metadata stream (therefore working with MIP 1), a <b>source.ctf.fs</b> component:</p>

<p>•Sets the log level of a libbabeltrace2 event class from the value of the <b>log-level</b> attribute, under either the <b>lttng.org,2009</b> or <b>babeltrace.org,2020</b> namespace, of its corresponding CTF event record class as such:</p><p><b>&quot;emergency&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_EMERGENCY</b></p>
<p><b>&quot;alert&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_ALERT</b></p>
<p><b>&quot;critical&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_CRITICAL</b></p>
<p><b>&quot;error&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_ERROR</b></p>
<p><b>&quot;warning&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_WARNING</b></p>
<p><b>&quot;notice&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_NOTICE</b></p>
<p><b>&quot;info&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_INFO</b></p>
<p><b>&quot;debug:system&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_DEBUG_SYSTEM</b></p>
<p><b>&quot;debug:program&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_DEBUG_PROGRAM</b></p>
<p><b>&quot;debug:process&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_DEBUG_PROCESS</b></p>
<p><b>&quot;debug:module&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_DEBUG_MODULE</b></p>
<p><b>&quot;debug:unit&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_DEBUG_UNIT</b></p>
<p><b>&quot;debug:function&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_DEBUG_FUNCTION</b></p>
<p><b>&quot;debug:line&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_DEBUG_LINE</b></p>
<p><b>&quot;debug:debug&quot;</b></p>
<p><b>BT_EVENT_CLASS_LOG_LEVEL_DEBUG</b></p> 
<p>•Sets the EMF URI of a libbabeltrace2 event class from the value of the <b>emf-uri</b> attribute, under either the <b>lttng.org,2009</b> or <b>babeltrace.org,2020</b> namespace, of its corresponding CTF event record class.</p> <h3>CTF compliance</h3>
<p>A <b>source.ctf.fs</b> component decodes traces as per CTF 1.8 (see &lt;https://diamon.org/ctf/v1.8.3/&gt;) or CTF 2 (see &lt;https://diamon.org/ctf/&gt;), except:</p>

<p>•It only supports fixed-length bit array field classes with sizes from 1 to 64 bits.</p><p>This includes fixed-length integers and fixed-length floating point numbers:</p>
<p>CTF 1.8 (TSDL)</p>
<p><b>integer</b>, <b>enum</b>, and <b>floating_point</b> blocks.</p>
<p>CTF 2</p>
<p><b>fixed-length-bit-array</b>, <b>fixed-length-bit-map</b>, <b>fixed-length-boolean</b>, <b>fixed-length-unsigned-integer</b>, <b>fixed-length-signed-integer</b>, and <b>fixed-length-floating-point-number</b> types.</p> 
<p>•It only supports the following CTF 2 variable-length integer field values:</p><p><b>variable-length-unsigned-integer</b></p>
<p>0 to 18,446,744,073,709,551,615 (unsigned 64-bit integer range).</p>
<p><b>variable-length-signed-integer</b></p>
<p>-9,223,372,036,854,775,808 to 9,223,372,036,854,775,807 (signed 64-bit integer range).</p> 
<p>•It only supports 32-bit and 64-bit fixed-length floating point number classes:</p><p>CTF 1.8 (TSDL)</p>
<p><b>floating_point</b> block.</p>
<p>CTF 2</p>
<p><b>fixed-length-floating-point-number</b> type.</p> 
<p>•It doesn’t support TSDL § 4.1.6 (“GNU/C bitfields”).</p>

<p>•It doesn’t support TSDL <b>callsite</b> blocks: the CTF 1.8 parser simply ignores them.</p>

<p>•It only supports a single clock class (TSDL <b>clock</b> block or CTF 2 <b>clock-class</b> fragment) reference per data stream class (TSDL <b>stream</b> block or CTF 2 <b>data-stream-class</b> fragment).</p>

<p>•It doesn’t support the checksum, compression, and encryption features of CTF 1.8 metadata stream packets.</p> <h2>INITIALIZATION PARAMETERS</h2>
<p><b>clock-class-offset-ns</b>=<i>NS</i> [optional signed integer]</p>
<p>Add <i>NS</i> nanoseconds to the offset of all the clock classes that the component creates.</p><p>You can combine this parameter with the <b>clock-class-offset-s</b> parameter.</p> <p><b>clock-class-offset-s</b>=<i>SEC</i> [optional signed integer]</p>
<p>Add <i>SEC</i> seconds to the offset of all the clock classes that the component creates.</p><p>You can combine this parameter with the <b>clock-class-offset-ns</b> parameter.</p> <p><b>force-clock-class-origin-unix-epoch</b>=<i>VAL</i> [optional boolean]</p>
<p>If <i>VAL</i> is true, then force the origin of all clock classes that the component creates to have a Unix epoch origin, whatever the detected tracer.</p><p>Default: false.</p> <p><b>inputs</b>=<i>DIRS</i> [array of strings]</p>
<p>Open and read the physical CTF traces located in <i>DIRS</i>.</p><p>Each element of <i>DIRS</i> is the path to a physical CTF trace directory containing the trace stream files.</p>
<p>All the specified physical CTF traces must belong to the same logical CTF trace. See “Input” to learn more about logical and physical CTF traces.</p> <p><b>trace-name</b>=<i>NAME</i> [optional string]</p>
<p>Set the name of the trace object that the component creates to <i>NAME</i>.</p> <h2>PORTS</h2> <pre>+--------------------+
|     src.ctf.fs     |
|                    |
|   ...5c847 | 0 | 1 @
|                ... @
+--------------------+</pre> <h3>Output</h3>
<p>A <b>source.ctf.fs</b> component creates one output port for each logical CTF data stream. See “Input” to learn more about logical and physical CTF data streams.</p>
<p>Each output port name has one of the following forms:</p>
 <pre><i>TRACE-ID</i> | <i>STREAM-CLASS-ID</i> | <i>STREAM-ID</i>
<i>TRACE-ID</i> | <i>STREAM-ID</i></pre> <p>The component uses the second form when the stream class ID isn’t available.</p>
<p><i>TRACE-ID</i></p>
<p>If the namespace <b>NS</b>, name <b>NAME</b>, and UID <b>UID</b> of the trace are available, then the exact string:</p> <pre>{namespace: `NS`, name: `NAME`, uid: `UID`}</pre> <p>If the namespace of the trace isn’t available, but the name <b>NAME</b> and UID <b>UID</b> are, then the exact string:</p>
 <pre>{name: `NAME`, uid: `UID`}</pre> <p>Otherwise, the absolute directory path of the trace.</p>

<p><br/>
<b>Note</b>
<br/>
The namespace of any LTTng trace is <b>lttng.org,2009</b>. If a CTF 1.8 trace has a UUID, then its corresponding libbabeltrace2 trace always has a name and a UID (the textual representation of the UUID).</p> <p><i>STREAM-CLASS-ID</i></p>
<p>Stream class ID.</p>
<p><i>STREAM-ID</i></p>
<p>Stream ID if available, otherwise the absolute file path of the stream.</p> <h2>QUERY OBJECTS</h2> <h3>babeltrace.support-info</h3>
<p>See <b>babeltrace2-query-babeltrace.support-info</b>(7) to learn more about this query object.</p>
<p>For a directory input which is the path to a CTF trace directory, the result object contains:</p>
<p><b>weight</b></p>
<p>0.75</p>
<p><b>group</b></p>
<p>If the namespace <b>NS</b>, name <b>NAME</b>, and UID <b>UID</b> of the trace are available, then the exact string:</p> <pre>namespace: NS, name: NAME, uid: UID</pre> <p>If the namespace of the trace isn’t available, but the name <b>NAME</b> and UID <b>UID</b> are, then the exact string:</p>
 <pre>name: NAME, uid: UID</pre> <p>Otherwise, the entry doesn’t exist.</p>

<p><br/>
<b>Note</b>
<br/>
The namespace of any LTTng trace is <b>lttng.org,2009</b>. If a CTF 1.8 trace has a UUID, then its corresponding libbabeltrace2 trace always has a name and a UID (the textual representation of the UUID).</p> <p>You can leverage the <b>group</b> entry of this query object to assemble many physical CTF traces as a single logical CTF trace (see “Input” to learn more about logical and physical CTF traces). This is how the <b>babeltrace2-convert</b>(1) command makes it possible to specify as non-option arguments the paths to multiple physical CTF traces which belong to the same logical CTF trace and create a single <b>source.ctf.fs</b> component.</p> <h3>babeltrace.trace-infos</h3>
<p>See <b>babeltrace2-query-babeltrace.trace-infos</b>(7) to learn more about this query object.</p> <h3>metadata-info</h3>
<p>You can query the <b>metadata-info</b> object for a specific CTF trace to get its plain text metadata stream as well as whether or not it’s packetized.</p>
<p>Parameters:</p>
<p><b>path</b>=<i>PATH</i> [string]</p>
<p>Path to the physical CTF trace directory which contains the <b>metadata</b> file.</p>
<p>Result object (map):</p>
<p><b>is-packetized</b> [boolean]</p>
<p>True if the metadata stream file is packetized.</p><p>This is only relevant for a CTF 1.8 metadata stream. Always false with a CTF 2 metadata stream.</p> <p><b>text</b> [string]</p>
<p>Plain text metadata stream.</p><p>The exact contents of the metadata stream file for a CTF 2 metadata stream.</p> <h2>BUGS</h2>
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
<p><b>babeltrace2-intro</b>(7), <b>babeltrace2-plugin-ctf</b>(7), <b><a href="/docs/linux/man/1-lttng-crash/">lttng-crash</a></b>(1)</p>
