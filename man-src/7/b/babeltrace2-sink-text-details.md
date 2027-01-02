---
title: "babeltrace2-sink.text.details(7)"
name: "babeltrace2-sink-text-details"
section: "7"
letter: "b"
url: "/docs/linux/man/7-babeltrace2-sink-text-details/"
description: "babeltrace2-sink.text.details – Babeltrace 2: Detailed plain text sink component class"
---

<p>babeltrace2-sink.text.details – Babeltrace 2: Detailed plain text sink component class</p> <h2>DESCRIPTION</h2>
<p>A Babeltrace 2 <b>sink.text.details</b> component deterministically prints the messages it consumes, with all the possible details, to the standard output.</p>
 <pre>            +-------------------+
            | sink.text.details |
            |                   +--&gt; Detailed messages to the
Messages --&gt;@ in                |    standard output
            +-------------------+</pre> <p>See <b>babeltrace2-intro</b>(7) to learn more about the Babeltrace 2 project and its core concepts.</p>
<p>The purpose of a <b>sink.text.details</b> component is to always print the same text for the same sequence of consumed messages, whatever the build configuration of the Babeltrace 2 project. This can be helpful for testing, debugging, and support.</p>
<p>The output format is optimized for human reading, with colors when the terminal supports it. You can control how the component prints color codes with the <b>color</b> parameter.</p>
<p>To achieve a reproducible output, a <b>sink.text.details</b> component sorts the members of all unordered sets before it prints them. For example, the component sorts enumeration field class mappings by label and, for each mapping, sorts the contained ranges.</p>
<p>In normal mode, each message has at least three lines, the three first being:</p>

<p>1.Timing information (cycles and nanoseconds since origin).</p><p>Example:</p>
 <pre>[102,423,274,041,829 cycles, 1,441,852,841,550,867,846 ns from origin]</pre> 
<p>2.Unique stream identifier.</p><p>To be able to follow a specific trace object (the name and UUID properties of a trace object are optional), the component assigns a unique numeric ID to the trace object when it first encounters it in a stream beginning message.</p>
<p>Example:</p>
 <pre>{Trace 1, Stream class ID 0, Stream ID 2}</pre> 
<p>3.Message type and basic information.</p><p>Examples:</p>
 <pre>Packet beginning:</pre>  <pre>Event `lttng_ust_statedump:build_id` (Class ID 2):</pre> <p>What follows depend on the specific message type. The component prints all the available properties and fields in a human-readable, structured format.</p>
<p>When a <b>sink.text.details</b> component consumes a stream beginning or an event message, it can print a metadata block for all the metadata objects which it did not print yet. You can use the <b>with-metadata</b> parameter to disable this.</p>
<p>You can hide specific properties with the <b>with-stream-class-name</b>, <b>with-stream-class-namespace</b>, <b>with-stream-name</b>, <b>with-time</b>, <b>with-trace-name</b>, <b>with-uid</b>, and <b>with-uuid</b> parameters.</p>
<p>To make the component hide many message details and print a single message per line, you can enable the compact mode with the <b>compact</b> parameter.</p> <h2>INITIALIZATION PARAMETERS</h2>
<p><b>color</b>=(<b>never</b> | <b>auto</b> | <b>always</b>) [optional string]</p>
<p>Force the terminal color support, one of:</p><p><b>auto</b> (default)</p>
<p>Only emit terminal color codes when the standard output and error streams are connected to a color-capable terminal.</p>
<p><b>never</b></p>
<p>Never emit terminal color codes.</p>
<p><b>always</b></p>
<p>Always emit terminal color codes.</p>
<p>The <b>BABELTRACE_TERM_COLOR</b> environment variable overrides this parameter.</p> <p><b>compact</b>=<i>VAL</i> [optional boolean]</p>
<p>If <i>VAL</i> is true, then enable compact mode.</p><p>In compact mode, the component prints one line per message, omitting many details about messages. This is useful if you only need the time, type, and very basic information of messages.</p>
<p>In compact mode, the component still prints the full metadata blocks. You can remove such blocks with the <b>with-metadata</b> parameter.</p>
<p>Default: false.</p> <p><b>with-metadata</b>=<i>VAL</i> [optional boolean]</p>
<p>If <i>VAL</i> is false, then don’t print metadata blocks.</p><p>Default: true.</p> <p><b>with-stream-class-name</b>=<i>VAL</i> [optional boolean]</p>
<p>If <i>VAL</i> is false, then don’t print stream class names.</p><p>Default: true.</p> <p><b>with-stream-class-namespace</b>=<i>VAL</i> [optional boolean]</p>
<p>If <i>VAL</i> is false, then don’t print stream class namespaces.</p><p>Default: true.</p> <p><b>with-stream-name</b>=<i>VAL</i> [optional boolean]</p>
<p>If <i>VAL</i> is false, then don’t print stream names.</p><p>Default: true.</p> <p><b>with-time</b>=<i>VAL</i> [optional boolean]</p>
<p>If <i>VAL</i> is false, then don’t print timing information.</p><p>Default: true.</p> <p><b>with-trace-name</b>=<i>VAL</i> [optional boolean]</p>
<p>If <i>VAL</i> is false, then don’t print trace names.</p><p>Default: true.</p> <p><b>with-uid</b>=<i>VAL</i> [optional boolean]</p>
<p>If <i>VAL</i> is false, then don’t print unique IDs (UIDs).</p><p>Default: true.</p> <p><b>with-uuid</b>=<i>VAL</i> [optional boolean]</p>
<p>If <i>VAL</i> is false, then don’t print UUIDs.</p><p>Default: true.</p> <h2>PORTS</h2> <pre>+-------------------+
| sink.text.details |
|                   |
@ in                |
+-------------------+</pre> <h3>Input</h3>
<p><b>in</b></p>
<p>Single input port.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>BABELTRACE_EXEC_ON_ABORT</b>=<i>CMDLINE</i></p>
<p>Execute the command line <i>CMDLINE</i>, as parsed like a UNIX 98 shell, when any part of the Babeltrace 2 project unexpectedly aborts.</p><p>The application only aborts when the executed command returns, ignoring its exit status.</p>
<p>This environment variable is ignored when the application has the <b>setuid</b> or the <b>setgid</b> access right flag set.</p> <p><b>BABELTRACE_TERM_COLOR</b>=(<b>AUTO</b> | <b>NEVER</b> | <b>ALWAYS</b>)</p>
<p>Force the terminal color support for the <b>babeltrace2</b>(1) program and the project plugins.</p><p>The available values are:</p>
<p><b>AUTO</b></p>
<p>Only emit terminal color codes when the standard output and error streams are connected to a color-capable terminal.</p>
<p><b>NEVER</b></p>
<p>Never emit terminal color codes.</p>
<p><b>ALWAYS</b></p>
<p>Always emit terminal color codes.</p> <p><b>BABELTRACE_TERM_COLOR_BRIGHT_MEANS_BOLD</b>=<b>0</b></p>
<p>Set to <b>0</b> to emit SGR (see &lt;https://en.wikipedia.org/wiki/ANSI_escape_code&gt;) codes 90 to 97 for bright colors instead of bold (SGR code 1) and standard color codes (SGR codes 30 to 37).</p> <h2>BUGS</h2>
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
<p><b>babeltrace2-intro</b>(7), <b>babeltrace2-plugin-text</b>(7)</p>
