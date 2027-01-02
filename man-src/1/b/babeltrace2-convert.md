---
title: "babeltrace2-convert(1)"
name: "babeltrace2-convert"
section: "1"
letter: "b"
url: "/docs/linux/man/1-babeltrace2-convert/"
description: "babeltrace2-convert – Convert one or more traces to a given format"
---

<p>babeltrace2-convert – Convert one or more traces to a given format</p> <h2>SYNOPSIS</h2>
<p>Pretty-print (plain text) the events, in order, of one or more traces:</p><pre><code>babeltrace2 [GENERAL OPTIONS] [convert] [--retry-duration=TIME-US]
            [--allowed-mip-versions=VERSION] TRACE-PATH...</code></pre><p>Convert one or more traces to a given format:</p><pre><code>babeltrace2 [GENERAL OPTIONS] [convert] [--retry-duration=TIME-US]
            [--allowed-mip-versions=VERSION] CONVERSION ARGS</code></pre><p>Get the equivalent babeltrace2-run(1) command arguments to convert one or more traces to a given format:</p><pre><code>babeltrace2 [GENERAL OPTIONS] [convert] [--retry-duration=TIME-US]
            [--allowed-mip-versions=VERSION]
            (--run-args | --run-args-0) CONVERSION ARGS</code></pre><p>Print the metadata text of a CTF trace:</p><pre><code>babeltrace2 [GENERAL OPTIONS] [convert] [--output=OUTPATH]
            --output-format=ctf-metadata TRACE-PATH</code></pre><p>Print the available remote LTTng tracing sessions (see &lt;https://lttng.org/docs/#doc-lttng-live&gt;):</p><pre><code>babeltrace2 [GENERAL OPTIONS] [convert] [--output=OUTPATH]
            --input-format=lttng-live URL</code></pre><h2>DESCRIPTION</h2>
<p>The <b>convert</b> command converts one or more traces to a given format, possibly with filters in the conversion path.</p>
<p>See <b>babeltrace2-intro</b>(7) to learn more about the Babeltrace 2 project and its core concepts.</p>

<p><br/>
<b>Note</b></p><p><b>convert</b> is the default <b>babeltrace2</b>(1) command: you generally don’t need to specify its name. The following commands are equivalent if the <b>...</b> part doesn’t start with the name of another <b>babeltrace2</b>(1) command, like <b>run</b> or <b>list-plugins</b>:</p>
 <pre>$ babeltrace2 convert ...
$ babeltrace2 ...</pre> <p>If you need to make sure that you are executing the <b>convert</b> command, then use <b>babeltrace2 convert</b> explicitly.</p>
 <p>More specifically, the <b>convert</b> command creates a conversion graph.</p>
<p>A conversion graph is a specialized trace processing graph focused on the conversion of one or more traces to another format, possibly filtering or modifying their events and other messages in the process. A conversion graph is a linear chain of components once the source streams are merged:</p>
 <pre>+----------+
| source 1 @-.
+----------+ |
             |  +-------+
+----------+ '-&gt;@       |    +---------+    +------------+
| source 2 @---&gt;@ muxer @---&gt;@ trimmer @---&gt;@ debug-info @-.
+----------+ .-&gt;@       |    +---------+    +------------+ |
             |  +-------+                                  |
+----------+ |    .----------------------------------------'
|   ...    @-'    |  +---------------+    +------+
+----------+      '-&gt;@ other filters |---&gt;@ sink |
                     +---------------+    +------+</pre> <p>Note that the trimmer, debugging information, and other filters are optional. See “Create implicit components from options” to learn how to enable them.</p>
<p>If you need another trace processing graph layout, then use the more flexible <b>babeltrace2-run</b>(1) command.</p>
<p>Like with the <b>babeltrace2-run</b>(1) command, you can create components explicitly with the <b>--component</b> option (see “Create explicit components”). You can also use one of the many specific <b>convert</b> command options (see “Create implicit components from options”) and non-option arguments (see “Create implicit components from non-option arguments”) to create implicit components.</p>
<p>An <i>implicit component</i> is a component which is created and added to the conversion graph without an explicit instantiation through the <b>--component</b> option. An implicit component is easier to create than an explicit component: this is why the <b>convert</b> command exists, as you can also create and run a conversion graph with the generic <b>babeltrace2-run</b>(1) command.</p>
<p>For example, you can specify one or more CTF trace path as non-option arguments to pretty-print the merged events to the standard output:</p>
 <pre>$ babeltrace2 /path/to/trace /path/to/other/trace</pre> <p>This is the equivalent of creating and connecting together:</p>

<p>•One <b>source.ctf.fs</b> components with its <b>inputs</b> initialization parameter set to <b>/path/to/trace</b>.</p>

<p>•One <b>source.ctf.fs</b> components with its <b>inputs</b> initialization parameter set to <b>/path/to/other/trace</b>.</p>

<p>•A <b>filter.utils.muxer</b> component.</p>

<p>•A <b>sink.text.pretty</b> component.</p>
<p>This creates the following conversion graph:</p>
 <pre>+------------+    +-----------------+    +------------------+
| src.ctf.fs |    | flt.utils.muxer |    | sink.text.pretty |
|  [ctf-fs]  |    |     [muxer]     |    |     [pretty]     |
|            |    |                 |    |                  |
|    stream0 @---&gt;@ in0         out @---&gt;@ in               |
|    stream1 @---&gt;@ in1             |    +------------------+
|    stream2 @---&gt;@ in2             |
|    stream3 @---&gt;@ in3             |
+------------+    |                 |
                  |                 |
+------------+    |                 |
| src.ctf.fs |    |                 |
| [ctf-fs-2] |    |                 |
|            |    |                 |
|    stream0 @---&gt;@ in4             |
|    stream1 @---&gt;@ in5             |
+------------+    @ in6             |
                  +-----------------+</pre> <p>It’s equivalent to the following <b>babeltrace2-run</b>(1) command line:</p>
 <pre>$ babeltrace2 run --component=ctf-fs:src.ctf.fs \
                  --params='inputs=[&quot;/path/to/trace&quot;] \
                  --component=ctf-fs-2:src.ctf.fs \
                  --params='inputs=[&quot;/path/to/other/trace&quot;] \
                  --component=muxer:filter.utils.muxer \
                  --component=pretty:sink.text.pretty \
                  --connect=ctf*:muxer --connect=muxer:pretty</pre> <p>You can use the <b>--run-args</b> option to make the <b>convert</b> command print its equivalent <b>run</b> command arguments instead of creating and running the conversion graph. The printed arguments are escaped for shells, which means you can use them as is on the command line and possibly add more options to the <b>run</b> command:</p>
 <pre>$ babeltrace2 run $(babeltrace2 --run-args /path/to/trace) ...</pre> <p>The <b>--run-args-0</b> option is like the <b>--run-args</b> option, but the printed arguments are NOT escaped and they’re separated by a null character instead of a space. This is useful if the resulting arguments aren’t the direct input of a shell, for example if passed to <b>xargs -0</b>.</p>
<p>See “EXAMPLES” for usage examples.</p> <h3>Create explicit components</h3>
<p>To explicitly create a component, use the <b>--component</b> option. This option specifies:</p>

<p>•<b>Optional</b>: The name of the component.</p>

<p>•The type of the component class to instantiate: source, filter, or sink.</p>

<p>•The name of the plugin in which to find the component class to instantiate.</p>

<p>•The name of the component class to instantiate.</p>
<p>You can use the <b>--component</b> option multiple times to create multiple components. You can instantiate the same component class multiple times as different component instances.</p>
<p>Immediately following a <b>--component</b> option on the command line, the created component is known as the <i>current component</i> (until the next <b>--component</b> option or non-option argument).</p>
<p>The following command-line options apply to the current component:</p>
<p><b>--log-level</b>=<i>LVL</i></p>
<p>Set the log level of the current component to <i>LVL</i>.</p>
<p><b>--params</b>=<i>PARAMS</i></p>
<p>Add <i>PARAMS</i> to the initialization parameters of the current component.</p><p>If <i>PARAMS</i> contains a key which exists in the initialization parameters of the current component, then replace the parameter.</p> <p>See “EXAMPLES” for usage examples.</p> <h3>Create implicit components from non-option arguments</h3>
<p>When you specify a non-option argument to the <b>convert</b> command, it tries to find one or more components which can handle this argument.</p>
<p>For example, with this command line:</p>
 <pre>$ babeltrace2 /path/to/trace</pre> <p>If <b>/path/to/trace</b> is a CTF trace directory, then the <b>convert</b> command creates a <b>source.ctf.fs</b> component to handle this specific trace.</p>
<p>This automatic source component discovery mechanism is possible thanks to component classes which support the <b>babeltrace.support-info</b> query object (see <b>babeltrace2-query-babeltrace.support-info</b>(7)).</p>
<p>The non-option argument can be a directory. If no component can handle that specific directory, then the <b>convert</b> command traverses that directory and recursively tries to find compatible components for each file and subdirectory. This means that a single non-option argument can lead to the creation of many implicit components.</p>
<p>The following command-line options apply to ALL the implicit components created from the last non-option argument:</p>
<p><b>--log-level</b>=<i>LVL</i></p>
<p>Set the log level of those implicit components to <i>LVL</i>.</p>
<p><b>--params</b>=<i>PARAMS</i></p>
<p>Add <i>PARAMS</i> to the initialization parameters of those implicit components.</p><p>For a given implicit component, if <i>PARAMS</i> contains a key which exists in the initialization parameters of this component, then replace the parameter.</p> <p>Note that it’s also possible for two non-option arguments to cause the creation of a single implicit component. For example, if you specify:</p>
 <pre>$ babeltrace2 /path/to/chunk1 /path/to/chunk2</pre> <p>where <b>/path/to/chunk1</b> and <b>/path/to/chunk2</b> are paths to chunks of the same logical CTF trace, then the <b>convert</b> command creates a single <b>source.ctf.fs</b> component which receives both paths at initialization time. When this happens, any <b>--log-level</b> or <b>--params</b> option that you specify to one of them applies to the single implicit component. For example:</p>
 <pre>$ babeltrace2 /path/to/chunk1 --params=clock-class-offset-s=450 \
              /path/to/chunk2 --params=clock-class-offset-ns=98 \
              --log-level=INFO</pre> <p>Here, the single implicit component gets both <b>clock-class-offset-s</b> and <b>clock-class-offset-ns</b> initialization parameters, as well as the INFO log level.</p>
<p>For backward compatibility with the <b><a href="/docs/linux/man/1-babeltrace/">babeltrace</a></b>(1) program, the <b>convert</b> command ignores any non-option argument which does not cause the creation of any component. In that case, it emits a warning log statement and continues.</p> <h3>Create implicit components from options</h3>
<p>There are many ways to create implicit components from options with the <b>convert</b> command:</p>

<p>•To create an implicit <b>filter.utils.trimmer</b> component (stream trimmer), specify the <b>--begin</b>, <b>--end</b>, or <b>--timerange</b> option.</p><p>Examples:</p>
 <pre>$ babeltrace2 /path/to/trace --begin=22:14:38 --end=22:15:07</pre>  <pre>$ babeltrace2 /path/to/trace --timerange=22:14:38,22:15:07</pre>  <pre>$ babeltrace2 /path/to/trace --end=12:31:04.882928015</pre> 
<p>•To create an implicit <b>filter.lttng-utils.debug-info</b> (add debugging information to compatible LTTng events), specify any of the <b>--debug-info</b>, <b>--debug-info-dir</b>, <b>--debug-info-full-path</b>, or <b>--debug-info-target-prefix</b> options.</p><p>Examples:</p>
 <pre>$ babeltrace2 /path/to/trace --debug-info</pre>  <pre>$ babeltrace2 /path/to/trace \
              --debug-info-target-prefix=/tmp/tgt-root</pre>  <pre>$ babeltrace2 /path/to/trace --debug-info-full-path</pre> 
<p>•To create an implicit <b>sink.text.pretty</b> component (pretty-printing text output to the standard output or to a file), specify no other sink components, explicit or implicit.</p><p>The implicit <b>sink.text.pretty</b> component exists by default. If any other explicit or implicit sink component exists, then the <b>convert</b> command doesn’t automatically create the implicit <b>sink.text.pretty</b> component.</p>
<p>The <b>--clock-cycles</b>, <b>--clock-date</b>, <b>--clock-gmt</b>, <b>--clock-seconds</b>, <b>--color</b>, <b>--fields</b>, <b>--names</b>, and <b>--no-delta</b> options all apply to the implicit <b>sink.text.pretty</b> component.</p>
<p>The <b>--output</b> option without <b>--output-format</b>=<b>ctf</b> makes the implicit <b>sink.text.pretty</b> component write its content to a file, except the warnings for backward compatibility with the <b><a href="/docs/linux/man/1-babeltrace/">babeltrace</a></b>(1) program.</p>
<p>Examples:</p>
 <pre>$ babeltrace2 /path/to/trace</pre>  <pre>$ babeltrace2 /path/to/trace --no-delta</pre>  <pre>$ babeltrace2 /path/to/trace --output=/tmp/pretty-out</pre> 
<p>•To create an implicit <b>sink.utils.dummy</b> component (no output), specify the <b>--output-format</b>=<b>dummy</b> option.</p><p>Example:</p>
 <pre>$ babeltrace2 /path/to/trace --output-format=dummy</pre> 
<p>•To create an implicit <b>sink.ctf.fs</b> component (CTF traces written to the file system), specify the <b>--output-format</b>=<b>ctf</b> and the <b>--output</b>=<i>DIR</i> (base output directory) options.</p><p>Example:</p>
 <pre>$ babeltrace2 /path/to/input/trace --output-format=ctf \
              --output=my-traces</pre> <p>As of this version, a <b>sink.ctf.fs</b> component generates CTF 2 (see &lt;https://diamon.org/ctf/&gt;) traces by default. To write CTF 1.8 (see &lt;https://diamon.org/ctf/v1.8.3/&gt;) traces, create an explicit <b>sink.ctf.fs</b> component (see “Create explicit components”) and use the <b>ctf-version=&quot;1&quot;</b> initialization parameter:</p>
 <pre>$ babeltrace2 /path/to/input/trace --component=sink.ctf.fs \
              --params='path=&quot;my-traces&quot;,ctf-version=&quot;1&quot;'</pre> <p>You can combine multiple methods to create multiple implicit components. For example, you can trim an LTTng (CTF) trace, add debugging information to it, and write it as another CTF trace:</p>
 <pre>$ babeltrace2 /path/to/input/trace --timerange=22:14:38,22:15:07 \
              --debug-info --output-format=ctf --output=out-dir</pre> <p>The equivalent <b>babeltrace2-run</b>(1) command of this <b>convert</b> command is:</p>
 <pre>$ babeltrace2 run --component=auto-disc-source-ctf-fs:source.ctf.fs \
                  --params='inputs=[&quot;/path/to/input/trace&quot;]' \
                  --component=sink-ctf-fs:sink.ctf.fs \
                  --params='path=&quot;out-dir&quot;' \
                  --component=muxer:filter.utils.muxer \
                  --component=trimmer:filter.utils.trimmer \
                  --params='begin=&quot;22:14:38&quot;' \
                  --params='end=&quot;22:15:07&quot;' \
                  --component=debug-info:filter.lttng-utils.debug-info \
                  --connect=auto-disc-source-ctf-fs:muxer \
                  --connect=muxer:trimmer \
                  --connect=trimmer:debug-info \
                  --connect=debug-info:sink-ctf-fs</pre> <p>The order of the implicit component options documented in this subsection isn’t significant.</p>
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
<p>Legacy option: this is equivalent to <b>--log-level</b>=<b>INFO</b>.</p> <h3>Explicit component creation</h3>
<p>See “Create explicit components” to learn how to use the following option.</p>
<p><b>-c</b> [<i>NAME</i>:]<i>COMP-CLS-TYPE</i>.<i>PLUGIN-NAME</i>.<i>COMP-CLS-NAME</i>, <b>--component</b>=[<i>NAME</i>:]<i>COMP-CLS-TYPE</i>.<i>PLUGIN-NAME</i>.<i>COMP-CLS-NAME</i></p>
<p>Create a component named <i>NAME</i> (if specified) from the component class of type <i>COMP-CLS-TYPE</i> named <i>COMP-CLS-NAME</i> found in the plugin named <i>PLUGIN-NAME</i>, and set it as the current component.</p><p>The available values for <i>COMP-CLS-TYPE</i> are:</p>
<p><b>source</b>, <b>src</b></p>
<p>Source component class.</p>
<p><b>filter</b>, <b>flt</b></p>
<p>Filter component class.</p>
<p><b>sink</b></p>
<p>Sink component class.</p> <h3>Common component creation</h3>
<p>See “Create explicit components” and “Create implicit components from non-option arguments” to learn how to use the following options.</p>
<p>The following options apply to either the current explicit component (last <b>--component</b> option) or to ALL the implicit components created from the last non-option argument.</p>
<p><b>-l</b> <i>LVL</i>, <b>--log-level</b>=<i>LVL</i></p>
<p>Set the log level of the current component(s) to <i>LVL</i>.</p><p>The available values for <i>LVL</i> are:</p>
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
<p>Add <i>PARAMS</i> to the initialization parameters of the current component(s).</p><p>If <i>PARAMS</i> contains a key which exists in the initialization parameters of the current component(s), then replace the parameter.</p>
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
Like in the example above, make sure to single-quote the whole argument when you run this command from a shell, as it can contain many special characters.</p> <h3>Legacy options to create implicit components</h3>
<p><b>-i</b> <i>FORMAT</i>, <b>--input-format</b>=<i>FORMAT</i></p>
<p>Force the <b>convert</b> command to create components from a specific component class for non-option arguments (see “Create implicit components from non-option arguments”), or list available remote LTTng tracing sessions.</p><p>The available values for <i>FORMAT</i> are:</p>
<p><b>ctf</b></p>
<p>Use the <b>source.ctf.fs</b> component class.</p><p>Each non-option argument of the command line is a CTF trace or CTF trace chunk.</p>
<p>See <b>babeltrace2-source.ctf.fs</b>(7) to learn more about this component class.</p> <p><b>lttng-live</b></p>
<p>Depending on the format of the first non-option argument:</p><p><b>net[4]://RDHOST[:RDPORT]</b></p>
<p>List the available remote LTTng tracing sessions for the LTTng relay daemon at the address <b>RDHOST</b> and port <b>RDPORT</b> (5344 if not specified), and then exit.</p>
<p><b>net[4]://RDHOST[:RDPORT]/host/TGTHOST/SESSION</b></p>
<p>Use the <b>source.ctf.lttng-live</b> component class.</p><p>See <b>babeltrace2-source.ctf.lttng-live</b>(7) to learn more about this component class and the URL format.</p> <p>You can specify at most one <b>--input-format</b> option.</p> <p><b>-o</b> <i>FORMAT</i>, <b>--output-format</b>=<i>FORMAT</i></p>
<p>Create an implicit sink component with format <i>FORMAT</i> or print the metadata text of a CTF trace.</p><p>The available values for <i>FORMAT</i> are:</p>
<p><b>text</b></p>
<p>Create an implicit <b>sink.text.pretty</b> component.</p><p>See “Implicit <b>sink.text.pretty</b> component”.</p>
<p>See <b>babeltrace2-sink.text.pretty</b>(7) to learn more about this component class.</p> <p><b>ctf</b></p>
<p>Create an implicit <b>sink.ctf.fs</b> component. Specify the base output path with the <b>--output</b> option.</p><p>As of this version, a <b>sink.ctf.fs</b> component generates CTF 2 (see &lt;https://diamon.org/ctf/&gt;) traces by default. To write CTF 1.8 (see &lt;https://diamon.org/ctf/v1.8.3/&gt;) traces, create an explicit <b>sink.ctf.fs</b> component (see “Create explicit components”) and use the <b>ctf-version=&quot;1&quot;</b> initialization parameter.</p>
<p>See <b>babeltrace2-sink.ctf.fs</b>(7) to learn more about this component class.</p> <p><b>dummy</b></p>
<p>Create an implicit <b>sink.utils.dummy</b> component.</p><p>See <b>babeltrace2-sink.utils.dummy</b>(7) to learn more about this component class.</p> <p><b>ctf-metadata</b></p>
<p>Print the metadata text of a CTF trace and exit.</p><p>The first non-option argument specifies the path to the CTF trace.</p> <p>You can specify at most one <b>--output-format</b> option.</p> <h3>Implicit source.ctf.fs component(s)</h3>
<p>See <b>babeltrace2-source.ctf.fs</b>(7) to learn more about this component class.</p>
<p><b>--clock-force-correlate</b></p>
<p>Set the <b>force-clock-class-origin-unix-epoch</b> initialization parameter of all the implicit <b>source.ctf.fs</b> components to true.</p><p>The <b>force-clock-class-origin-unix-epoch</b> initialization parameter makes all the created clock classes have a Unix epoch origin. This is useful to force the clock classes of multiple traces to be compatible even if they’re not inherently.</p> <p><b>--clock-offset</b>=<i>SEC</i></p>
<p>Set the <b>clock-class-offset-s</b> initialization parameter of all the implicit <b>source.ctf.fs</b> components to <i>SEC</i>.</p><p>The <b>clock-class-offset-s</b> initialization parameter adds <i>SEC</i> seconds to the offsets of all the clock classes that the component creates.</p>
<p>You can combine this option with <b>--clock-offset-ns</b>.</p> <p><b>--clock-offset-ns</b>=<i>NS</i></p>
<p>Set the <b>clock-class-offset-ns</b> initialization parameter of all the implicit <b>source.ctf.fs</b> components to <i>NS</i>.</p><p>The <b>clock-class-offset-ns</b> initialization parameter adds <i>NS</i> nanoseconds to the offsets of all the clock classes that the component creates.</p>
<p>You can combine this option with <b>--clock-offset-s</b>.</p> <h3>Implicit filter.utils.trimmer component</h3>
<p>If you specify at least one of the following options, you create an implicit <b>filter.utils.trimmer</b> component.</p>
<p>See <b>babeltrace2-filter.utils.trimmer</b>(7) to learn more about this component class.</p>
<p><b>--begin</b>=<i>TIME</i></p>
<p>Set the <b>begin</b> initialization parameter of the component to <i>TIME</i>.</p><p>You cannot use this option with the <b>--timerange</b> option.</p>
<p>The format of <i>TIME</i> is one of:</p>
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
<p>Seconds since origin.</p> <p><b>--end</b>=<i>TIME</i></p>
<p>Set the <b>end</b> initialization parameter of the component to <i>TIME</i>.</p><p>You cannot use this option with the <b>--timerange</b> option.</p>
<p>See the <b>--begin</b> option for the format of <i>TIME</i>.</p> <p><b>--timerange</b>=<i>BEGIN</i>,<i>END</i></p>
<p>Equivalent to <b>--begin</b>=<i>BEGIN</i> and <b>--end</b>=<i>END</i>.</p><p>You can also surround the whole argument with <b>[</b> and <b>]</b>.</p> <h3>Implicit filter.lttng-utils.debug-info component</h3>
<p>If you specify at least one of the following options, you create an implicit <b>filter.lttng-utils.debug-info</b> component. This component only alters compatible LTTng events.</p>
<p>See <b>babeltrace2-filter.lttng-utils.debug-info</b>(7) to learn more about this component class.</p>
<p><b>--debug-info</b></p>
<p>Create an implicit <b>filter.lttng-utils.debug-info</b> component.</p><p>This option is useless if you specify any of the options below.</p> <p><b>--debug-info-dir</b>=<i>DIR</i></p>
<p>Set the <b>debug-info-dir</b> initialization parameter of the component to <i>DIR</i>.</p><p>The <b>debug-info-dir</b> parameter indicates where the component should find the debugging information it needs if it’s not found in the actual executable files.</p> <p><b>--debug-info-full-path</b></p>
<p>Set the <b>full-path</b> initialization parameter of the component to true.</p><p>When the <b>full-path</b> parameter is true, the component writes the full (absolute) paths to files in its debugging information fields instead of just the short names.</p> <p><b>--debug-info-target-prefix</b>=<i>PREFIX</i></p>
<p>Set the <b>target-prefix</b> initialization parameter of the component to <i>PREFIX</i>.</p><p>The <b>target-prefix</b> parameter is a path to prepend to the paths to executables recorded in the trace. For example, if a trace contains the executable path <b>/usr/bin/ls</b> in its state dump events, and you specify <b>--debug-info-target-prefix</b>=<b>/home/user/boards/xyz/root</b>, then the component opens the <b>/home/user/boards/xyz/root/usr/bin/ls</b> file to find debugging information.</p> <h3>Implicit sink.text.pretty component</h3>
<p>If you specify at least one of the following options, then you force the sink component of the <b>convert</b> command to be an implicit <b>sink.text.pretty</b> component.</p>
<p>See <b>babeltrace2-sink.text.pretty</b>(7) to learn more about this component class.</p>
<p><b>--clock-cycles</b></p>
<p>Set the <b>clock-seconds</b> initialization parameter of the component to true.</p><p>The <b>clock-cycles</b> parameter makes the component print the event time in clock cycles.</p> <p><b>--clock-date</b></p>
<p>Set the <b>clock-date</b> initialization parameter of the component to true.</p><p>The <b>clock-date</b> parameter makes the component print the date and the time of events.</p> <p><b>--clock-gmt</b></p>
<p>Set the <b>clock-gmt</b> initialization parameter of the component to true.</p><p>The <b>clock-gmt</b> parameter makes the component not apply the local timezone to the printed times.</p> <p><b>--clock-seconds</b></p>
<p>Set the <b>clock-seconds</b> initialization parameter of the component to true.</p><p>The <b>clock-seconds</b> parameter makes the component print the event times in seconds since the Unix epoch.</p> <p><b>--color</b>=<i>WHEN</i></p>
<p>Set the <b>color</b> initialization parameter of the component to <i>WHEN</i>.</p><p>The available values for <i>WHEN</i> are:</p>
<p><b>auto</b></p>
<p>Only emit terminal color codes when the standard output and error streams are connected to a color-capable terminal.</p>
<p><b>never</b></p>
<p>Never emit terminal color codes.</p>
<p><b>always</b></p>
<p>Always emit terminal color codes.</p>
<p>The <b>auto</b> and <b>always</b> values have no effect if the <b>BABELTRACE_TERM_COLOR</b> environment variable is set to <b>NEVER</b>.</p> <p><b>--fields</b>=<i>FIELD</i>[,<i>FIELD</i>]...</p>
<p>For each <i>FIELD</i>, set the <b>field-FIELD</b> initialization parameter of the component to true.</p><p>For example, <b>--fields</b>=<b>trace,loglevel,emf</b> sets the <b>field-trace</b>, <b>field-loglevel</b>, and <b>field-emf</b> initialization parameters to true.</p>
<p>The available value for <i>FIELD</i> are:</p>

<p>•<b>trace</b></p>

<p>•<b>trace:hostname</b></p>

<p>•<b>trace:domain</b></p>

<p>•<b>trace:procname</b></p>

<p>•<b>trace:vpid</b></p>

<p>•<b>loglevel</b></p>

<p>•<b>emf</b></p>

<p>•<b>callsite</b></p> <p><b>--names</b>=<i>NAME</i>[,<i>NAME</i>]...</p>
<p>For each <i>NAME</i>, set the <b>name-NAME</b> initialization parameter of the component to true.</p><p>For example, <b>--names</b>=<b>payload,scope</b> sets the <b>name-payload</b> and <b>name-scope</b> initialization parameters to true.</p>
<p>The available value for <i>NAME</i> are:</p>

<p>•<b>payload</b></p>

<p>•<b>context</b></p>

<p>•<b>scope</b></p>

<p>•<b>header</b></p> <p><b>--no-delta</b></p>
<p>Set the <b>no-delta</b> initialization parameter of the component to true.</p><p>When the <b>no-delta</b> parameter is true, the component doesn’t print the duration since the last event on the line.</p> <h3>Shared options</h3>
<p><b>-w</b> <i>PATH</i>, <b>--output</b>=<i>PATH</i></p>
<p>With <b>--output-format</b>=<b>ctf-metadata</b> or <b>--input-format</b>=<b>lttng-live</b> (when printing the available remote LTTng tracing sessions), write the text to the file <i>PATH</i> instead of the standard output.</p><p>When you specify <b>--output-format</b>=<b>ctf</b>, set the <b>path</b> initialization parameter of the implicit <b>sink.ctf.fs</b> component to <i>PATH</i>.</p>
<p>Without any specified sink component, explicit or implicit, force the sink component of the <b>convert</b> command to be an implicit <b>sink.text.pretty</b> component and set its <b>path</b> initialization parameter to <i>PATH</i>.</p>
<p>See <b>babeltrace2-sink.ctf.fs</b>(7) and <b>babeltrace2-sink.text.pretty</b>(7) to learn more about those component classes.</p> <h3>Equivalent babeltrace2 run arguments</h3>
<p><b>--run-args</b></p>
<p>Print the equivalent <b>babeltrace2-run</b>(1) arguments instead of creating and running the conversion graph.</p><p>The printed arguments are space-separated and individually escaped for safe shell input.</p>
<p>You cannot use this option with the <b>--run-args-0</b> or <b>--stream-intersection</b> option.</p> <p><b>--run-args-0</b></p>
<p>Print the equivalent <b>babeltrace2-run</b>(1) arguments instead of creating and running the conversion graph.</p><p>The printed arguments are separated with a null character and NOT escaped for safe shell input.</p>
<p>You cannot use this option with the <b>--run-args</b> or <b>--stream-intersection</b> option.</p> <h3>Conversion graph configuration</h3>
<p><b>-m</b> <i>VERSION</i>, <b>--allowed-mip-versions</b>=<i>VERSION</i></p>
<p>Only allow the conversion graph to honour version <i>VERSION</i> (0 or 1) of the Message Interchange Protocol (MIP) instead of allowing both versions.</p>
<p><b>--retry-duration</b>=<i>TIME-US</i></p>
<p>Set the duration of a single retry to <i>TIME-US</i> µs when a sink component reports &quot;try again later&quot; (busy network or file system, for example).</p><p>Default: 100000 (100 ms).</p> <p><b>--stream-intersection</b></p>
<p>Enable the stream intersection mode.</p><p>In this mode, for each trace, the <b>convert</b> command filters out the events and other messages which aren’t in the time range where <i>all</i> the trace streams are active.</p>
<p>To use this option, all the source components, explicit and implicit, must have classes which support the <b>babeltrace.trace-infos</b> query object (see <b>babeltrace2-query-babeltrace.trace-infos</b>(7)). The only component class of the Babeltrace 2 project which supports this query object is <b>source.ctf.fs</b>.</p>
<p>You cannot use this option with the <b>--run-args</b> or <b>--run-args-0</b> option.</p> <h3>Other legacy options</h3>
<p>The following options exist for backward compatibility with the <b><a href="/docs/linux/man/1-babeltrace/">babeltrace</a></b>(1) program.</p>
<p><b>-d</b>, <b>--debug</b></p>
<p>Legacy option: this is equivalent to <b>--log-level</b>=<b>TRACE</b>, where <b>--log-level</b> is the general option (not the <b>--log-level</b> option of this command).</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Legacy option: this is equivalent to <b>--log-level</b>=<b>INFO</b>, where <b>--log-level</b> is the general option (not the <b>--log-level</b> option of this command).</p><p>This option also sets the <b>verbose</b> parameter of the implicit <b>sink.text.pretty</b> component (see <b>babeltrace2-sink.text.pretty</b>(7)) to true.</p> <h3>Command information</h3>
<p><b>-h</b>, <b>--help</b></p>
<p>Show the command help and quit.</p> <h2>EXAMPLES</h2>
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
<p>This command is part of the Babeltrace 2 project.</p>
<p>Babeltrace is distributed under the MIT license (see &lt;https://opensource.org/licenses/MIT&gt;).</p> <h2>SEE ALSO</h2>
<p><b>babeltrace2-intro</b>(7), <b>babeltrace2</b>(1), <b>babeltrace2-run</b>(1)</p>
