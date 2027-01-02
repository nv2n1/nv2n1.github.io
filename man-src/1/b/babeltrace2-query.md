---
title: "babeltrace2-query(1)"
name: "babeltrace2-query"
section: "1"
letter: "b"
url: "/docs/linux/man/1-babeltrace2-query/"
description: "babeltrace2-query – Query an object from a Babeltrace 2 component class"
---

<p>babeltrace2-query – Query an object from a Babeltrace 2 component class</p> <h2>SYNOPSIS</h2>
<pre><code>babeltrace2 [GENERAL OPTIONS] query [--params=PARAMS]
            COMP-CLS-TYPE.PLUGIN-NAME.COMP-CLS-NAME OBJECT</code></pre><h2>DESCRIPTION</h2>
<p>The <b>query</b> command queries the object named <i>OBJECT</i> from the component class named <i>COMP-CLS-NAME</i> of the type <i>COMP-CLS-TYPE</i> found in the Babeltrace 2 plugin named <i>PLUGIN-NAME</i> and prints the results.</p>
<p>See <b>babeltrace2-intro</b>(7) to learn more about the Babeltrace 2 project and its core concepts.</p>
<p>The available values for <i>COMP-CLS-TYPE</i> are:</p>
<p><b>source</b>, <b>src</b></p>
<p>Source component class.</p>
<p><b>filter</b>, <b>flt</b></p>
<p>Filter component class.</p>
<p><b>sink</b></p>
<p>Sink component class.</p>
<p>The exact object names and the parameters that a given component class expects are described in its own documentation. <b>babeltrace2-help</b>(1) can generally provide this information.</p>
<p>You can use the <b>--params</b> option to pass parameters to the query operation of the component class.</p>
<p>The output of the <b>query</b> command can look like YAML (see &lt;https://yaml.org/&gt;), but it’s not guaranteed to be YAML-compliant.</p>
<p>See “EXAMPLES” for usage examples.</p> <h2>OPTIONS</h2> <h3>General</h3>
<p>You can use those options before the command name.</p>
<p>See <b>babeltrace2</b>(1) for more details.</p>
<p><b>-d</b>, <b>--debug</b></p>
<p>Legacy option: this is equivalent to <b>--log-level</b>=<b>TRACE</b>.</p>
<p><b>-l</b> <i>LVL</i>, <b>--log-level</b>=<i>LVL</i></p>
<p>Set the log level of all known Babeltrace 2 loggers to <i>LVL</i>.</p>
<p><b>--omit-home-plugin-path</b></p>
<p>Don’t search for plugins in <b>$HOME/.local/lib/babeltrace2/plugins</b>.</p>
<p><b>--omit-system-plugin-path</b></p>
<p>Don’t search for plugins in <b>/usr/lib/babeltrace2/plugins</b>.</p>
<p><b>--plugin-path</b>=<i>PATH</i>[:<i>PATH</i>]...</p>
<p>Add <i>PATH</i> to the list of paths in which plugins can be found.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Legacy option: this is equivalent to <b>--log-level</b>=<b>INFO</b>.</p> <h3>Query parameters</h3>
<p><b>-p</b> <i>PARAMS</i>, <b>--params</b>=<i>PARAMS</i></p>
<p>Set the query parameters to <i>PARAMS</i>.</p><p>The format of <i>PARAMS</i> is a comma-separated list of <i>NAME</i>=<i>VALUE</i> assignments:</p>
 <pre><i>NAME</i>=<i>VALUE</i>[,<i>NAME</i>=<i>VALUE</i>]...</pre> <p><i>NAME</i></p>
<p>Parameter name (C identifier plus the <b>:</b>, <b>.</b>, and <b>-</b> characters).</p>
<p><i>VALUE</i></p>
<p>One of:</p>
<p>•<b>null</b>, <b>nul</b>, <b>NULL</b>: null value.</p>

<p>•<b>true</b>, <b>TRUE</b>, <b>yes</b>, <b>YES</b>: true boolean value.</p>

<p>•<b>false</b>, <b>FALSE</b>, <b>no</b>, <b>NO</b>: false boolean value.</p>

<p>•Binary (<b>0b</b> prefix), octal (<b>0</b> prefix), decimal, or hexadecimal (<b>0x</b> prefix) unsigned (with <b>+</b> prefix) or signed 64-bit integer.</p>

<p>•Double precision floating point number (scientific notation is accepted).</p>

<p>•Unquoted string with no special characters, and not matching any of the null and boolean value symbols above.</p>

<p>•Double-quoted string (accepts escape characters).</p>

<p>•Array, formatted as an opening <b>[</b>, a comma-separated list of <i>VALUE</i>, and a closing <b>]</b>.</p>

<p>•Map, formatted as an opening <b>{</b>, a comma-separated list of <i>NAME</i>=<i>VALUE</i> assignments, and a closing <b>}</b>.</p>
<p>You may put whitespaces around the individual <b>=</b> (assignment), <b>,</b> (separator), <b>[</b> (array beginning), <b>]</b> (array end), <b>{</b> (map beginning), and <b>}</b> (map end) characters.</p> <p>Example:</p>
 <pre>--params='many=null, fresh=yes, condition=false, squirrel=-782329,
          play=+23, observe=3.14, simple=beef,
          needs-quotes=&quot;some string&quot;,
          escape.chars-are:allowed=&quot;a \&quot; quote&quot;,
          things=[1, &quot;hello&quot;, 2.71828],
          frog={slow=2, bath=[bike, 23], blind=NO}'</pre> 
<p><br/>
<b>Important</b>
<br/>
Like in the example above, make sure to single-quote the whole argument when you run this command from a shell, as it can contain many special characters.</p> <h3>Command information</h3>
<p><b>-h</b>, <b>--help</b></p>
<p>Show the command help and quit.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Query the available tracing sessions of a local LTTng relay daemon.</b></p>
 <pre>$ babeltrace2 query src.ctf.lttng-live sessions \
                    --params='url=&quot;net://localhost&quot;'</pre> <p><b>Example 2. Query the metadata info (includes the decoded plain text) of a CTF trace located on the local file system.</b></p>
 <pre>$ babeltrace2 query src.ctf.fs metadata-info \
                    --params='inputs=[&quot;/path/to/trace&quot;]'</pre> <p><b>Example 3. Query the trace infos of a CTF trace located on the local file system.</b></p>
 <pre>$ babeltrace2 query src.ctf.fs babeltrace.trace-infos \
                    --params='inputs=[&quot;/path/to/trace&quot;]'</pre> <p><b>Example 4. Query some object from a sink component class without parameters.</b></p>
 <pre>$ babeltrace2 query sink.my-plugin.my-sink some-object</pre> <h2>ENVIRONMENT VARIABLES</h2> <h3>Babeltrace 2 library</h3>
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
<p>Set to <b>0</b> to emit SGR (see &lt;https://en.wikipedia.org/wiki/ANSI_escape_code&gt;) codes 90 to 97 for bright colors instead of bold (SGR code 1) and standard color codes (SGR codes 30 to 37).</p>
<p><b>BABELTRACE_PLUGIN_PATH</b>=<i>PATHS</i></p>
<p>Set the list of directories, in order, in which dynamic plugins can be found before other directories are considered to <i>PATHS</i> (colon-separated, or semicolon on Windows).</p>
<p><b>LIBBABELTRACE2_DISABLE_PYTHON_PLUGINS</b>=<b>1</b></p>
<p>Disable the loading of any Babeltrace 2 Python plugin.</p>
<p><b>LIBBABELTRACE2_INIT_LOG_LEVEL</b>=<i>LVL</i></p>
<p>Force the initial log level of the Babeltrace 2 library to be <i>LVL</i>.</p><p>If this environment variable is set, then it overrides the log level set by the <b>--log-level</b> option for the Babeltrace 2 library logger.</p>
<p>The available values for <i>LVL</i> are:</p>
<p><b>NONE</b>, <b>N</b></p>
<p>Logging is disabled.</p>
<p><b>FATAL</b>, <b>F</b></p>
<p>Severe errors that lead the execution to abort immediately.</p><p>This level should be enabled in production.</p> <p><b>ERROR</b>, <b>E</b></p>
<p>Errors that might still allow the execution to continue.</p><p>Usually, once one or more errors are reported at this level, the application, plugin, or library won’t perform any more useful task, but it should still exit cleanly.</p>
<p>This level should be enabled in production.</p> <p><b>WARN</b>, <b>WARNING</b>, <b>W</b></p>
<p>Unexpected situations which still allow the execution to continue.</p><p>This level should be enabled in production.</p> <p><b>INFO</b>, <b>I</b></p>
<p>Informational messages that highlight progress or important states of the application, plugins, or library.</p><p>This level can be enabled in production.</p> <p><b>DEBUG</b>, <b>D</b></p>
<p>Debugging information, with a higher level of details than the <b>TRACE</b> level.</p><p>This level should NOT be enabled in production.</p> <p><b>TRACE</b>, <b>T</b></p>
<p>Low-level debugging context information.</p><p>This level should NOT be enabled in production.</p> <p><b>LIBBABELTRACE2_NO_DLCLOSE</b>=<b>1</b></p>
<p>Make the Babeltrace 2 library leave any dynamically loaded modules (plugins and plugin providers) open at exit. This can be useful for debugging purposes.</p>
<p><b>LIBBABELTRACE2_PLUGIN_PROVIDER_DIR</b>=<i>DIR</i></p>
<p>Set the directory from which the Babeltrace 2 library dynamically loads plugin provider shared objects to <i>DIR</i>.</p><p>If this environment variable is set, then it overrides the default plugin provider directory.</p> <h3>Babeltrace 2 Python bindings</h3>
<p><b>BABELTRACE_PYTHON_BT2_LOG_LEVEL</b>=<i>LVL</i></p>
<p>Force the Babeltrace 2 Python bindings log level to be <i>LVL</i>.</p><p>If this environment variable is set, then it overrides the log level set by the <b>--log-level</b> option for the Python bindings logger.</p>
<p>The available values for <i>LVL</i> are:</p>
<p><b>NONE</b>, <b>N</b></p>
<p>Logging is disabled.</p>
<p><b>FATAL</b>, <b>F</b></p>
<p>Severe errors that lead the execution to abort immediately.</p><p>This level should be enabled in production.</p> <p><b>ERROR</b>, <b>E</b></p>
<p>Errors that might still allow the execution to continue.</p><p>Usually, once one or more errors are reported at this level, the application, plugin, or library won’t perform any more useful task, but it should still exit cleanly.</p>
<p>This level should be enabled in production.</p> <p><b>WARN</b>, <b>WARNING</b>, <b>W</b></p>
<p>Unexpected situations which still allow the execution to continue.</p><p>This level should be enabled in production.</p> <p><b>INFO</b>, <b>I</b></p>
<p>Informational messages that highlight progress or important states of the application, plugins, or library.</p><p>This level can be enabled in production.</p> <p><b>DEBUG</b>, <b>D</b></p>
<p>Debugging information, with a higher level of details than the <b>TRACE</b> level.</p><p>This level should NOT be enabled in production.</p> <p><b>TRACE</b>, <b>T</b></p>
<p>Low-level debugging context information.</p><p>This level should NOT be enabled in production.</p> <h3>CLI</h3>
<p><b>BABELTRACE_CLI_LOG_LEVEL</b>=<i>LVL</i></p>
<p>Force the log level of the log level <b>babeltrace2</b> CLI to be <i>LVL</i>.</p><p>If this environment variable is set, then it overrides the log level set by the <b>--log-level</b> option for the CLI logger.</p>
<p>The available values for <i>LVL</i> are:</p>
<p><b>NONE</b>, <b>N</b></p>
<p>Logging is disabled.</p>
<p><b>FATAL</b>, <b>F</b></p>
<p>Severe errors that lead the execution to abort immediately.</p><p>This level should be enabled in production.</p> <p><b>ERROR</b>, <b>E</b></p>
<p>Errors that might still allow the execution to continue.</p><p>Usually, once one or more errors are reported at this level, the application, plugin, or library won’t perform any more useful task, but it should still exit cleanly.</p>
<p>This level should be enabled in production.</p> <p><b>WARN</b>, <b>WARNING</b>, <b>W</b></p>
<p>Unexpected situations which still allow the execution to continue.</p><p>This level should be enabled in production.</p> <p><b>INFO</b>, <b>I</b></p>
<p>Informational messages that highlight progress or important states of the application, plugins, or library.</p><p>This level can be enabled in production.</p> <p><b>DEBUG</b>, <b>D</b></p>
<p>Debugging information, with a higher level of details than the <b>TRACE</b> level.</p><p>This level should NOT be enabled in production.</p> <p><b>TRACE</b>, <b>T</b></p>
<p>Low-level debugging context information.</p><p>This level should NOT be enabled in production.</p> <p><b>BABELTRACE_CLI_WARN_COMMAND_NAME_DIRECTORY_CLASH</b>=<b>0</b></p>
<p>Disable the warning message which <b>babeltrace2-convert</b>(1) prints when you convert a trace with a relative path that’s also the name of a <b>babeltrace2</b> command.</p>
<p><b>BABELTRACE_DEBUG</b>=<b>1</b></p>
<p>Legacy variable: equivalent to setting the <b>--log-level</b> option to <b>TRACE</b>.</p>
<p><b>BABELTRACE_VERBOSE</b>=<b>1</b></p>
<p>Legacy variable: equivalent to setting the <b>--log-level</b> option to <b>INFO</b>.</p> <h2>FILES</h2>
<p><b>$HOME/.local/lib/babeltrace2/plugins</b></p>
<p>User plugin directory.</p>
<p><b>/usr/lib/babeltrace2/plugins</b></p>
<p>System plugin directory.</p>
<p><b>/usr/lib/babeltrace2/plugin-providers</b></p>
<p>System plugin provider directory.</p> <h2>EXIT STATUS</h2>
<p><b>0</b> on success, <b>1</b> otherwise.</p> <h2>BUGS</h2>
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
<p>This command is part of the Babeltrace 2 project.</p>
<p>Babeltrace is distributed under the MIT license (see &lt;https://opensource.org/licenses/MIT&gt;).</p> <h2>SEE ALSO</h2>
<p><b>babeltrace2-intro</b>(7), <b>babeltrace2</b>(1)</p>
