---
title: "babeltrace2-run(1)"
name: "babeltrace2-run"
section: "1"
letter: "b"
url: "/docs/linux/man/1-babeltrace2-run/"
description: "babeltrace2-run – Create a Babeltrace 2 trace processing graph and run it"
---

<p>babeltrace2-run – Create a Babeltrace 2 trace processing graph and run it</p> <h2>SYNOPSIS</h2>
<pre><code>babeltrace2 [GENERAL OPTIONS] run [--retry-duration=TIME-US]
            [--allowed-mip-versions=VERSION]
            --connect=CONN-RULE... COMPONENTS</code></pre><h2>DESCRIPTION</h2>
<p>The <b>run</b> command creates a Babeltrace 2 trace processing graph and runs it.</p>
<p>See <b>babeltrace2-intro</b>(7) to learn more about the Babeltrace 2 project and its core concepts.</p>
<p>The <b>run</b> command dynamically loads Babeltrace 2 plugins which supply component classes. With the <b>run</b> command, you specify which component classes to instantiate as components and how to connect them.</p>
<p>The steps to write a <b>babeltrace2 run</b> command line are:</p>

<p>1.Specify which component classes to instantiate as components with many <b>--component</b> options and how to configure them.</p><p>This is the <i>COMPONENTS</i> part of the synopsis. See “Create components” to learn more.</p> 
<p>2.Specify how to connect components together with one or more <b>--connect</b> options.</p><p>See “Connect components” to learn more.</p> 
<p><br/>
<b>Note</b></p><p>The <b>babeltrace2-convert</b>(1) command is a specialization of the <b>run</b> command for the very common case of converting one or more traces: it generates a <b>run</b> command line and executes it. You can use its <b>--run-args</b> or <b>--run-args-0</b> option to make it print the equivalent <b>run</b> command line instead.</p>
 <h3>Create components</h3>
<p>To create a component, use the <b>--component</b> option. This option specifies:</p>

<p>•The name of the component, unique amongst all the component names of the trace processing graph.</p>

<p>•The type of the component class to instantiate: source, filter, or sink.</p>

<p>•The name of the plugin in which to find the component class to instantiate.</p>

<p>•The name of the component class to instantiate.</p>
<p>Use the <b>--component</b> option multiple times to create multiple components. You can instantiate the same component class multiple times as different components.</p>
<p>At any point in the command line, the <b>--base-params</b> sets the current base initialization parameters and the <b>--reset-base-params</b> resets them. When you specify a <b>--component</b> option, its initial initialization parameters are a copy of the current base initialization parameters.</p>
<p>Immediately following a <b>--component</b> option on the command line, the created component is known as the <i>current component</i> (until the next <b>--component</b> option).</p>
<p>The <b>--params</b>=<i>PARAMS</i> option adds parameters to the initialization parameters of the current component. If <i>PARAMS</i> contains a key which exists in the initialization parameters of the current component, then this parameter is replaced.</p> <h3>Connect components</h3>
<p>The components which you create from component classes with the <b>--component</b> option (see “Create components”) add input and output <i>ports</i> depending on their type. An output port is from where messages, like trace events, are sent. An input port is where messages are received. For a given component, each port has a unique name.</p>
<p>The purpose of the <b>run</b> command is to create a trace processing graph, that is, to know which component ports to connect together. The command achieves this with the help of the connection rules that you provide with one or more <b>--connect</b>=<i>CONN-RULE</i> options.</p>
<p>The format of <i>CONN-RULE</i> is:</p>
 <pre><i>UP-COMP-PAT</i>[.<i>UP-PORT-PAT</i>]:<i>DOWN-COMP-PAT</i>[.<i>DOWN-PORT-PAT</i>]</pre> <p><i>UP-COMP-PAT</i></p>
<p>Upstream component name pattern.</p>
<p><i>UP-PORT-PAT</i></p>
<p>Upstream (output) port name pattern.</p>
<p><i>DOWN-COMP-PAT</i></p>
<p>Downstream component name pattern.</p>
<p><i>DOWN-PORT-PAT</i></p>
<p>Downstream (input) port name pattern.</p>
<p>When a source or filter component adds a new output port within the processing graph, the <b>run</b> command does the following to find an input port to connect it to:</p>
 <pre>For each connection rule (--connect options, in order):
  If the component name of the output port matches UP-COMP-PAT and the
  output port name matches UP-PORT-PAT:
    For each component COMP in the trace processing graph:
      If the name of COMP matches DOWN-COMP-PAT:
        Select the first input port of COMP of which the name matches
        DOWN-PORT-PAT, or fail with no match.
No possible connection: fail with no match.</pre> <p><i>UP-COMP-PAT</i>, <i>UP-PORT-PAT</i>, <i>DOWN-COMP-PAT</i>, and <i>DOWN-PORT-PAT</i> are globbing patterns where only the wildcard character, <b>*</b>, is special: it matches zero or more characters. You must escape the <b>*</b>, <b>?</b>, <b>[</b>, <b>.</b>, <b>:</b>, and <b>\</b> characters with <b>\</b>.</p>
<p>When you don’t specify <i>UP-PORT-PAT</i> or <i>DOWN-PORT-PAT</i>, they’re equivalent to <b>*</b>.</p>
<p>You can leverage this connection mechanism to specify fallbacks with a careful use of wildcards, as the order of the <b>--connect</b> options on the command line is significant. For example:</p>
 <pre>--connect='A.out*:B.in*' --connect=A:B --connect='*:C'</pre> <p>With those connection rules, the <b>run</b> command connects:</p>

<p>•Any output port of which the name starts with <b>out</b> of component <b>A</b> to the first input port of which the name starts with <b>in</b> of component <b>B</b>.</p>

<p>•Any other output port of component <b>A</b> to the first available input port of component <b>B</b>.</p>

<p>•Any other output port (of any component except <b>A</b>) to the first available input port of component <b>C</b>.</p>
<p>The <b>run</b> command fails when it cannot find an input port to which to connect a given output port using the provided connection rules.</p>
<p>See “EXAMPLES” for more examples.</p> <h2>OPTIONS</h2> <h3>General</h3>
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
<p>Legacy option: this is equivalent to <b>--log-level</b>=<b>INFO</b>.</p> <h3>Component creation</h3>
<p>See “Create components” for more details.</p>
<p><b>-b</b> <i>PARAMS</i>, <b>--base-params</b>=<i>PARAMS</i></p>
<p>Set the current base parameters to <i>PARAMS</i>.</p><p>You can reset the current base parameters with the <b>--reset-base-params</b> option.</p>
<p>See the <b>--params</b> option for the format of <i>PARAMS</i>.</p> <p><b>-c</b> <i>NAME</i>:<i>COMP-CLS-TYPE</i>.<i>PLUGIN-NAME</i>.<i>COMP-CLS-NAME</i>, <b>--component</b>=<i>NAME</i>:<i>COMP-CLS-TYPE</i>.<i>PLUGIN-NAME</i>.<i>COMP-CLS-NAME</i></p>
<p>Create a component named <i>NAME</i> from the component class of type <i>COMP-CLS-TYPE</i> named <i>COMP-CLS-NAME</i> found in the plugin named <i>PLUGIN-NAME</i>, and set it as the current component.</p><p>The available values for <i>TYPE</i> are:</p>
<p><b>source</b>, <b>src</b></p>
<p>Source component class.</p>
<p><b>filter</b>, <b>flt</b></p>
<p>Filter component class.</p>
<p><b>sink</b></p>
<p>Sink component class.</p>
<p>The initial initialization parameters of this component are copied from the current base initialization parameters (see the <b>--base-params</b> option).</p> <p><b>-l</b> <i>LVL</i>, <b>--log-level</b>=<i>LVL</i></p>
<p>Set the log level of the current component to <i>LVL</i>.</p><p>The available values for <i>LVL</i> are:</p>
<p><b>NONE</b>, <b>N</b></p>
<p>Logging is disabled.</p>
<p><b>FATAL</b>, <b>F</b></p>
<p>Severe errors that lead the execution to abort immediately.</p><p>This level should be enabled in production.</p> <p><b>ERROR</b>, <b>E</b></p>
<p>Errors that might still allow the execution to continue.</p><p>Usually, once one or more errors are reported at this level, the application, plugin, or library won’t perform any more useful task, but it should still exit cleanly.</p>
<p>This level should be enabled in production.</p> <p><b>WARN</b>, <b>WARNING</b>, <b>W</b></p>
<p>Unexpected situations which still allow the execution to continue.</p><p>This level should be enabled in production.</p> <p><b>INFO</b>, <b>I</b></p>
<p>Informational messages that highlight progress or important states of the application, plugins, or library.</p><p>This level can be enabled in production.</p> <p><b>DEBUG</b>, <b>D</b></p>
<p>Debugging information, with a higher level of details than the <b>TRACE</b> level.</p><p>This level should NOT be enabled in production.</p> <p><b>TRACE</b>, <b>T</b></p>
<p>Low-level debugging context information.</p><p>This level should NOT be enabled in production.</p> <p><b>-p</b> <i>PARAMS</i>, <b>--params</b>=<i>PARAMS</i></p>
<p>Add <i>PARAMS</i> to the initialization parameters of the current component.</p><p>If <i>PARAMS</i> contains a key which exists in the initialization parameters of the current component, then replace the parameter.</p>
<p>The format of <i>PARAMS</i> is a comma-separated list of <i>NAME</i>=<i>VALUE</i> assignments:</p>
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
Like in the example above, make sure to single-quote the whole argument when you run this command from a shell, as it can contain many special characters.</p> <p><b>-r</b>, <b>--reset-base-params</b></p>
<p>Reset the current base parameters.</p><p>You can set the current base parameters with the <b>--base-params</b> option.</p> <h3>Component connection</h3>
<p><b>-x</b> <i>CONN-RULE</i>, <b>--connect</b>=<i>CONN-RULE</i></p>
<p>Add the connection rule <i>CONN-RULE</i>.</p><p>The format of <i>CONN-RULE</i> is:</p>
 <pre><i>UP-COMP-PAT</i>[.<i>UP-PORT-PAT</i>]:<i>DOWN-COMP-PAT</i>[.<i>DOWN-PORT-PAT</i>]</pre> <p><i>UP-COMP-PAT</i></p>
<p>Upstream component name pattern.</p>
<p><i>UP-PORT-PAT</i></p>
<p>Upstream (output) port name pattern.</p>
<p><i>DOWN-COMP-PAT</i></p>
<p>Downstream component name pattern.</p>
<p><i>DOWN-PORT-PAT</i></p>
<p>Downstream (input) port name pattern.</p>
<p>See “Connect components” to learn more.</p> <h3>Graph configuration</h3>
<p><b>-m</b> <i>VERSION</i>, <b>--allowed-mip-versions</b>=<i>VERSION</i></p>
<p>Only allow the graph to honour version <i>VERSION</i> (0 or 1) of the Message Interchange Protocol (MIP) instead of allowing both versions.</p>
<p><b>--retry-duration</b>=<i>TIME-US</i></p>
<p>Set the duration of a single retry to <i>TIME-US</i> µs when a sink component reports &quot;try again later&quot; (busy network or file system, for example).</p><p>Default: 100000 (100 ms).</p> <h3>Command information</h3>
<p><b>-h</b>, <b>--help</b></p>
<p>Show the command help and quit.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Create a single-port source component and a single-port sink component and connect them.</b></p>
 <pre>$ babeltrace2 run --component=A:src.plug.my-src \
                  --component=B:sink.plug.my-sink \
                  --connect=A:B</pre> <p>Possible resulting graph:</p>
 <pre>+-----------------+    +-------------------+
| src.plug.my-src |    | sink.plug.my-sink |
|       [A]       |    |         [B]       |
|                 |    |                   |
|             out @---&gt;@ in                |
+-----------------+    +-------------------+</pre> <p><b>Example 2. Use the --params option to set the initialization parameters of the current component.</b></p>
<p>In this example, the <b>--params</b> option only applies to component <b>the-source</b>.</p>
 <pre>$ babeltrace2 run --component=the-source:src.my-plugin.my-src \
                  --params=offset=123,flag=true \
                  --component=the-sink:sink.my-plugin.my-sink \
                  --connect=the-source:the-sink</pre> <p><b>Example 3. Use the --base-params and --reset-base-params options to set and reset the current base initialization parameters.</b></p>
<p>In this example, the effective initialization parameters of the created components are:</p>
<p>Component <b>A</b></p>
<p><b>offset=1203, flag=false</b></p>
<p>Component <b>B</b></p>
<p><b>offset=1203, flag=true, type=event</b></p>
<p>Component <b>C</b></p>
<p><b>ratio=0.25</b></p>
 <pre>$ babeltrace2 run --base-params=offset=1203,flag=false \
                  --component=A:src.plugin.compcls \
                  --component=B:flt.plugin.compcls \
                  --params=flag=true,type=event \
                  --reset-base-params \
                  --component=C:sink.plugin.compcls \
                  --params=ratio=0.25 \
                  --connect=A:B --connect=B:C</pre> <p><b>Example 4. Specify a component connection fallback rule.</b></p>
<p>In this example, any <b>A</b> output port of which the name starts with <b>foo</b> is connected to a <b>B</b> input port of which the name starts with <b>nin</b>. Any other <b>A</b> output port is connected to a <b>B</b> input port of which the name starts with <b>oth</b>.</p>
<p>The order of the <b>--connect</b> options is important here: the opposite order would create a system in which the first rule is always satisfied, and <i>any</i> <b>A</b> output port, whatever its name, would be connected to a <b>B</b> input port with a name that starts with <b>oth</b>.</p>
 <pre>$ babeltrace2 run --component=A:src.plug.my-src \
                  --component=B:sink.plug.my-sink \
                  --connect='A.foo*:B:nin*' --connect='A:B.oth*'</pre> <p>Possible resulting graph:</p>
 <pre>+-----------------+    +-------------------+
| src.plug.my-src |    | sink.plug.my-sink |
|       [A]       |    |        [B]        |
|                 |    |                   |
|            foot @---&gt;@ nine              |
|         foodies @---&gt;@ ninja             |
|       some-port @---&gt;@ othello           |
|           hello @---&gt;@ other             |
+-----------------+    +-------------------+</pre> <h2>ENVIRONMENT VARIABLES</h2> <h3>Babeltrace 2 library</h3>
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
<p><b>babeltrace2-intro</b>(7), <b>babeltrace2</b>(1), <b>babeltrace2-convert</b>(1)</p>
