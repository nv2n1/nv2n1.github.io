---
title: "babeltrace2(1)"
name: "babeltrace2"
section: "1"
letter: "b"
url: "/docs/linux/man/1-babeltrace2/"
description: "babeltrace2 – Convert or process one or more traces, and more"
---

<p>babeltrace2 – Convert or process one or more traces, and more</p> <h2>SYNOPSIS</h2>
<pre><code>babeltrace2 [--debug | --verbose | --log-level=LVL]
            [--omit-home-plugin-path] [--omit-system-plugin-path]
            [--plugin-path=PATH[:PATH]...] [CMD] [CMD ARGS]</code></pre><h2>DESCRIPTION</h2>
<p><b>babeltrace2</b> is an open-source trace converter and processor command-line program. The tool can open one or more traces and convert between multiple formats, possibly with one or more filters in the conversion path, and perform other operations depending on the command <i>CMD</i> (see “COMMANDS”).</p>

<p><br/>
<b>Note</b></p><p>You might be looking for the manual page of the <b>babeltrace2-convert</b>(1); the <b>convert</b> command is the default command of <b>babeltrace2</b> and is backward compatible with <b><a href="/docs/linux/man/1-babeltrace/">babeltrace</a></b>(1).</p>
<p>See “EXAMPLES” for <b>convert</b> command examples.</p>
 <p>See <b>babeltrace2-intro</b>(7) to learn more about the Babeltrace 2 project and its core concepts.</p>
<p>Most of the <b>babeltrace2</b> commands load Babeltrace 2 plugins to perform their operation. The search path for Babeltrace 2 plugins is, in this order:</p>

<p>1.The colon-separated (or semicolon, on Windows) list of directories in the <b>BABELTRACE_PLUGIN_PATH</b> environment variable.</p>

<p>2.The colon-separated (or semicolon, on Windows) list of directories in the <b>--plugin-path</b> option.</p>

<p>3.<b>$HOME/.local/lib/babeltrace2/plugins</b></p>

<p>4.<b>/usr/lib/babeltrace2/plugins</b></p>
<p>You can use the <b>babeltrace2-list-plugins</b>(1) command to dynamically list the available plugins and what they offer. See “PROJECT’S PLUGINS” for a list of plugins shipped with Babeltrace 2.</p> <h2>OPTIONS</h2>
<p><b>-d</b>, <b>--debug</b></p>
<p>Legacy option: this is equivalent to <b>--log-level</b>=<b>TRACE</b>.</p>
<p><b>-l</b> <i>LVL</i>, <b>--log-level</b>=<i>LVL</i></p>
<p>Set the log level of all known Babeltrace 2 loggers to <i>LVL</i>, including individual components for the <b>babeltrace2-convert</b>(1) and <b>babeltrace2-run</b>(1) commands.</p><p>You can override the log level of a specific component with the <b>--log-level</b> option of the <b>babeltrace2-convert</b>(1) or <b>babeltrace2-run</b>(1) commands.</p>
<p>You can override the log level of the library with the <b>LIBBABELTRACE2_INIT_LOG_LEVEL</b> environment variable.</p>
<p>You can override the log level of the CLI with the <b>BABELTRACE_CLI_LOG_LEVEL</b> environment variable.</p>
<p>You can override the log level of the Babeltrace 2 Python bindings with the <b>BABELTRACE_PYTHON_BT2_LOG_LEVEL</b> environment variable.</p>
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
<p>Low-level debugging context information.</p><p>This level should NOT be enabled in production.</p> <p><b>--omit-home-plugin-path</b></p>
<p>Don’t search for plugins in <b>$HOME/.local/lib/babeltrace2/plugins</b>.</p>
<p><b>--omit-system-plugin-path</b></p>
<p>Don’t search for plugins in <b>/usr/lib/babeltrace2/plugins</b>.</p>
<p><b>--plugin-path</b>=<i>PATH</i>[:<i>PATH</i>]...</p>
<p>Add <i>PATH</i> to the list of paths in which plugins can be found.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Legacy option: this is equivalent to <b>--log-level</b>=<b>INFO</b>.</p><p>If <i>CMD</i> is <b>convert</b> or is missing, then this also sets the <b>verbose</b> parameter of the implicit <b>sink.text.pretty</b> component (see <b>babeltrace2-sink.text.pretty</b>(7)) to true.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Show help and quit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Show version and quit.</p> <h2>COMMANDS</h2>
<p>The following commands also have their own <b>--help</b> option.</p>
<p><b>convert</b></p>
<p>Convert one or more traces to a given format, possibly with filters in the conversion path.</p><p>This is the default command: you don’t need to explicitly specify the name of this command to use it.</p>
<p>This command is backward compatible with the <b><a href="/docs/linux/man/1-babeltrace/">babeltrace</a></b>(1) program.</p>
<p>See <b>babeltrace2-convert</b>(1).</p> <p><b>help</b></p>
<p>Get help for a specific plugin or component class.</p><p>See <b>babeltrace2-help</b>(1).</p> <p><b>list-plugins</b></p>
<p>List the available Babeltrace 2 plugins and their component classes.</p><p>See <b>babeltrace2-list-plugins</b>(1).</p> <p><b>query</b></p>
<p>Query an object from a component class.</p><p>See <b>babeltrace2-query</b>(1).</p> <p><b>run</b></p>
<p>Build a trace processing graph and run it.</p><p>See <b>babeltrace2-run</b>(1).</p> <h2>PROJECT’S PLUGINS</h2>
<p>The following plugins are provided by the Babeltrace 2 project itself.</p>
<p><b>babeltrace2-plugin-ctf</b>(7)</p>
<p>CTF trace input (from the file system and from the LTTng-live protocol) and output to the file system.</p><p>Component classes:</p>

<p>•<b>babeltrace2-source.ctf.fs</b>(7)</p>

<p>•<b>babeltrace2-source.ctf.lttng-live</b>(7)</p>

<p>•<b>babeltrace2-sink.ctf.fs</b>(7)</p> <p><b>babeltrace2-plugin-lttng-utils</b>(7)</p>
<p>Processing graph utilities for LTTng traces.</p><p>Component class:</p>

<p>•<b>babeltrace2-filter.lttng-utils.debug-info</b>(7)</p> <p><b>babeltrace2-plugin-text</b>(7)</p>
<p>Plain text input and output.</p><p>Component classes:</p>

<p>•<b>babeltrace2-source.text.dmesg</b>(7)</p>

<p>•<b>babeltrace2-sink.text.details</b>(7)</p>

<p>•<b>babeltrace2-sink.text.pretty</b>(7)</p> <p><b>babeltrace2-plugin-utils</b>(7)</p>
<p>Processing graph utilities.</p><p>Component classes:</p>

<p>•<b>babeltrace2-filter.utils.muxer</b>(7)</p>

<p>•<b>babeltrace2-filter.utils.trimmer</b>(7)</p>

<p>•<b>babeltrace2-sink.utils.counter</b>(7)</p>

<p>•<b>babeltrace2-sink.utils.dummy</b>(7)</p> <h2>EXAMPLES</h2>
<p>The following examples are the same as the ones of the <b>babeltrace2-convert</b>(1) manual page because <b>convert</b> is the default command of the <b>babeltrace2</b> program.</p>
<p><b>Example 1. Pretty-print the events, in order, of one or more CTF traces.</b></p>
 <pre>$ babeltrace2 my-ctf-traces</pre>  <pre>$ babeltrace2 my-ctf-traces</pre>  <pre>$ babeltrace2 my-ctf-trace-1 my-ctf-trace-2 my-ctf-trace-3</pre> <p><b>Example 2. Trim a CTF trace and pretty-print the events.</b></p>
 <pre>$ babeltrace2 my-ctf-trace --begin=22:55:43.658582931 \
                           --end=22:55:46.967687564</pre>  <pre>$ babeltrace2 my-trace --begin=22:55:43.658582931</pre>  <pre>$ babeltrace2 my-trace --end=22:55:46.967687564</pre>  <pre>$ babeltrace2 my-trace --timerange=22:55:43,22:55:46.967687564</pre> <p><b>Example 3. Trim a CTF trace, enable the stream intersection mode, and write a CTF trace.</b></p>
 <pre>$ babeltrace2 my-ctf-trace --stream-intersection \
              --timerange=22:55:43,22:55:46.967687564 \
              --output-format=ctf --output=out-ctf-trace</pre> <p><b>Example 4. Print the available remote LTTng sessions (through LTTng live).</b></p>
 <pre>$ babeltrace2 --input-format=lttng-live net://localhost</pre> <p><b>Example 5. Pretty-print LTTng live events.</b></p>
 <pre>$ babeltrace2 net://localhost/host/myhostname/my-session-name</pre> <p><b>Example 6. Record LTTng live traces to the file system (as CTF 1.8 traces).</b></p>
 <pre>$ babeltrace2 net://localhost/host/myhostname/my-session-name \
              --params=session-not-found-action=end \
              --component=sink.ctf.fs \
              --params='path=&quot;out-ctf-traces&quot;,ctf-version=&quot;1&quot;'</pre> <p><b>Example 7. Read a CTF trace as fast as possible using a dummy output.</b></p>
 <pre>$ babeltrace2 my-trace --output-format=dummy</pre> <p><b>Example 8. Read three CTF traces in stream intersection mode, add debugging information, and pretty-print them to a file.</b></p>
 <pre>$ babeltrace2 ctf-trace1 ctf-trace2 ctf-trace3 --stream-intersection \
              --debug-info --output=pretty-out</pre> <p><b>Example 9. Pretty-print a CTF trace and traces from an explicit source component, with the event times showed in seconds since the Unix epoch.</b></p>
 <pre>$ babeltrace2 ctf-trace --component=src.my-plugin.my-src \
              --params='path=&quot;spec-trace&quot;,output-some-event-type=yes' \
              --clock-seconds</pre> <p><b>Example 10. Send LTTng live events to an explicit sink component.</b></p>
 <pre>$ babeltrace2 net://localhost/host/myhostname/mysession \
              --component=sink.my-plugin.my-sink</pre> <p><b>Example 11. Trim a CTF trace, add debugging information, apply an explicit filter component, and write as a CTF trace.</b></p>
 <pre>$ babeltrace2 /path/to/ctf/trace --timerange=22:14:38,22:15:07 \
              --debug-info --component=filter.my-plugin.my-filter \
              --params=criteria=xyz,ignore-abc=yes \
              --output-format=ctf --output=out-ctf-trace</pre> <p><b>Example 12. Print the metadata text of a CTF trace.</b></p>
 <pre>$ babeltrace2 /path/to/ctf/trace --output-format=ctf-metadata</pre> <h2>ENVIRONMENT VARIABLES</h2> <h3>Babeltrace 2 library</h3>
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
<p>This program is part of the Babeltrace 2 project.</p>
<p>Babeltrace is distributed under the MIT license (see &lt;https://opensource.org/licenses/MIT&gt;).</p> <h2>SEE ALSO</h2>
<p><b>babeltrace2-intro</b>(7), <b>babeltrace2-convert</b>(1), <b>babeltrace2-help</b>(1), <b>babeltrace2-list-plugins</b>(1), <b>babeltrace2-query</b>(1), <b>babeltrace2-run</b>(1)</p>
