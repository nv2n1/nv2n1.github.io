---
title: "babeltrace2-sink.text.pretty(7)"
name: "babeltrace2-sink-text-pretty"
section: "7"
letter: "b"
url: "/docs/linux/man/7-babeltrace2-sink-text-pretty/"
description: "babeltrace2-sink.text.pretty – Babeltrace 2: Pretty-printing sink component class"
---

<p>babeltrace2-sink.text.pretty – Babeltrace 2: Pretty-printing sink component class</p> <h2>DESCRIPTION</h2>
<p>A Babeltrace 2 <b>sink.text.pretty</b> component pretty-prints the events, discarded events, and discarded packets messages it consumes to the standard output or to a file.</p>
 <pre>            +------------------+
            | sink.text.pretty |
            |                  +--&gt; Pretty-printed messages to
Messages --&gt;@ in               |    the standard output or a file and
            +------------------+    to the standard error</pre> <p>See <b>babeltrace2-intro</b>(7) to learn more about the Babeltrace 2 project and its core concepts.</p>
<p>By default, a <b>sink.text.pretty</b> component pretty-prints to the standard output. You can use the <b>path</b> parameter to make the component write to a file instead.</p>
<p>The component prints warnings on the standard error stream when it consumes a discarded events or discarded packets message.</p>
<p>If you don’t use the <b>path</b> parameter and the standard output of the application is connected to a color-capable terminal, the component emits terminal color codes to enhance the text output. You can use the <b>color</b> parameter to force the color support or to disable it.</p>
<p>This component class is equivalent to the <b>text</b> output format of <b><a href="/docs/linux/man/1-babeltrace/">babeltrace</a></b>(1) (Babeltrace 1 command-line tool).</p> <h2>INITIALIZATION PARAMETERS</h2>
<p><b>clock-cycles</b>=<i>VAL</i> [optional boolean]</p>
<p>If <i>VAL</i> is true, then print event times in clock cycles instead of hours, minutes, seconds, and nanoseconds.</p><p>Default: false.</p> <p><b>clock-date</b>=<i>VAL</i> [optional boolean]</p>
<p>If <i>VAL</i> is true, then print event times <i>and</i> dates.</p><p>Default: false.</p> <p><b>clock-gmt</b>=<i>VAL</i> [optional boolean]</p>
<p>If <i>VAL</i> is true, then print event times in the GMT time zone instead of the local time zone.</p><p>Default: false.</p> <p><b>clock-seconds</b>=<i>VAL</i> [optional boolean]</p>
<p>If <i>VAL</i> is true, then print event times in seconds instead of hours, minutes, seconds, and nanoseconds.</p><p>Default: false.</p> <p><b>color</b>=(<b>never</b> | <b>auto</b> | <b>always</b>) [optional string]</p>
<p>Force the terminal color support, one of:</p><p><b>auto</b> (default)</p>
<p>Only emit terminal color codes when the standard output and error streams are connected to a color-capable terminal.</p>
<p><b>never</b></p>
<p>Never emit terminal color codes.</p>
<p><b>always</b></p>
<p>Always emit terminal color codes.</p>
<p>The <b>BABELTRACE_TERM_COLOR</b> environment variable overrides this parameter.</p> <p><b>field-default</b>=(<b>show</b> | <b>hide</b>) [optional string]</p>
<p>By default, show or hide all the fields. This sets the default value of all the parameters which start with <b>field-</b>.</p>
<p><b>field-emf</b>=<i>VAL</i> [optional boolean]</p>
<p>Show or hide the Eclipse Modeling Framework URI field of the event.</p><p>Default, depending on the <b>field-default</b> parameter:</p>
<p><b>show</b></p>
<p>True</p>
<p><b>hide</b></p>
<p>False</p>
<p>Not set</p>
<p>False</p> <p><b>field-loglevel</b>=<i>VAL</i> [optional boolean]</p>
<p>Show or hide the logging level field of the event.</p><p>Default, depending on the <b>field-default</b> parameter:</p>
<p><b>show</b></p>
<p>True</p>
<p><b>hide</b></p>
<p>False</p>
<p>Not set</p>
<p>False</p> <p><b>field-trace</b>=<i>VAL</i> [optional boolean]</p>
<p>Show or hide the trace name field.</p><p>Default, depending on the <b>field-default</b> parameter:</p>
<p><b>show</b></p>
<p>True</p>
<p><b>hide</b></p>
<p>False</p>
<p>Not set</p>
<p>False</p> <p><b>field-trace:domain</b>=<i>VAL</i> [optional boolean]</p>
<p>Show or hide the tracing domain field.</p><p>Default, depending on the <b>field-default</b> parameter:</p>
<p><b>show</b></p>
<p>True</p>
<p><b>hide</b></p>
<p>False</p>
<p>Not set</p>
<p>False</p> <p><b>field-trace:hostname</b>=<i>VAL</i> [optional boolean]</p>
<p>Show or hide the hostname field.</p><p>Default, depending on the <b>field-default</b> parameter:</p>
<p><b>show</b></p>
<p>True</p>
<p><b>hide</b></p>
<p>False</p>
<p>Not set</p>
<p>True</p> <p><b>field-trace:procname</b>=<i>VAL</i> [optional boolean]</p>
<p>Show or hide the process name field.</p><p>Default, depending on the <b>field-default</b> parameter:</p>
<p><b>show</b></p>
<p>True</p>
<p><b>hide</b></p>
<p>False</p>
<p>Not set</p>
<p>True</p> <p><b>field-trace:vpid</b>=<i>VAL</i> [optional boolean]</p>
<p>Show or hide the virtual process ID field.</p><p>Default, depending on the <b>field-default</b> parameter:</p>
<p><b>show</b></p>
<p>True</p>
<p><b>hide</b></p>
<p>False</p>
<p>Not set</p>
<p>True</p> <p><b>name-default</b>=(<b>show</b> | <b>hide</b>) [optional string]</p>
<p>By default, show or hide all the names. This sets the default value of all the parameters which start with <b>name-</b>.</p>
<p><b>name-header</b>=<i>VAL</i> [optional boolean]</p>
<p>Show or hide the field names in the header scopes.</p><p>Default, depending on the <b>name-default</b> parameter:</p>
<p><b>show</b></p>
<p>True</p>
<p><b>hide</b></p>
<p>False</p>
<p>Not set</p>
<p>False</p> <p><b>name-context</b>=<i>VAL</i> [optional boolean]</p>
<p>Show or hide the field names in the context scopes.</p><p>Default, depending on the <b>name-default</b> parameter:</p>
<p><b>show</b></p>
<p>True</p>
<p><b>hide</b></p>
<p>False</p>
<p>Not set</p>
<p>True</p> <p><b>name-payload</b>=<i>VAL</i> [optional boolean]</p>
<p>Show or hide the field names in the event payload scopes.</p><p>Default, depending on the <b>name-default</b> parameter:</p>
<p><b>show</b></p>
<p>True</p>
<p><b>hide</b></p>
<p>False</p>
<p>Not set</p>
<p>True</p> <p><b>name-scope</b>=<i>VAL</i> [optional boolean]</p>
<p>Show or hide the scope names.</p><p>Default, depending on the <b>name-default</b> parameter:</p>
<p><b>show</b></p>
<p>True</p>
<p><b>hide</b></p>
<p>False</p>
<p>Not set</p>
<p>False</p> <p><b>no-delta</b>=<i>VAL</i> [optional boolean]</p>
<p>If <i>VAL</i> is true, then don’t print the time delta between consecutive lines.</p><p>Default: false.</p> <p><b>path</b>=<i>PATH</i> [optional string]</p>
<p>Print the text output to the file <i>PATH</i> instead of the standard output.</p>
<p><b>print-enum-flags</b>=<i>VAL</i> [optional boolean]</p>
<p>If <i>VAL</i> if true, then try to print enumeration field values as a pipe-delimited (<b>|</b>) list of bit flags, if it applies.</p><p>When printing the value of an enumeration field without any corresponding mapping, a <b>sink.text.pretty</b> component splits the value into its individual bit values: if each set bit has a corresponding mapping, then it considers that those mappings are in fact bit flags.</p>
<p>If a set bit has no corresponding mapping, then the component prints <b>&lt;unknown&gt;</b>.</p>
<p>Default: false.</p> <p><b>verbose</b>=<i>VAL</i> [optional boolean]</p>
<p>If <i>VAL</i> if true, then turn the verbose mode on.</p><p>Default: false.</p> <h2>PORTS</h2> <pre>+------------------+
| sink.text.pretty |
|                  |
@ in               |
+------------------+</pre> <h3>Input</h3>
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
