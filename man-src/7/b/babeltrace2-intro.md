---
title: "babeltrace2-intro(7)"
name: "babeltrace2-intro"
section: "7"
letter: "b"
url: "/docs/linux/man/7-babeltrace2-intro/"
description: "babeltrace2-intro – Introduction to Babeltrace 2"
---

<p>babeltrace2-intro – Introduction to Babeltrace 2</p> <h2>DESCRIPTION</h2>
<p>This manual page is an introduction to the Babeltrace 2 project.</p>
<p>The “WHAT IS BABELTRACE 2?” section describes the parts of the project and shows the major changes from Babeltrace 1 to Babeltrace 2 while the “BABELTRACE 2 CONCEPTS” section defines the core concepts of Babeltrace 2.</p>
<p>The “TRACE PROCESSING GRAPH REPRESENTATION” section shows how some concepts are visually represented in other Babeltrace 2 manual pages.</p> <h2>WHAT IS BABELTRACE 2?</h2>
<p>Babeltrace 2 is an open-source software project of which the purpose is to process or convert traces (see &lt;https://en.wikipedia.org/wiki/Tracing_(software)&gt;).</p>
<p>The Babeltrace 2 project includes the following parts:</p>
<p>Babeltrace 2 library (libbabeltrace2)</p>
<p>A shared library with a C API.</p><p>With libbabeltrace2, you can programmatically create plugins and component classes, build and run trace processing graphs, and more (see the “BABELTRACE 2 CONCEPTS” section for more details about those concepts).</p>
<p>All the other Babeltrace 2 parts rely on this library.</p> <p><b>babeltrace2</b> command-line program</p>
<p>A command-line interface which uses libbabeltrace2 to load plugins, create a trace processing graph, create components, connect their ports correctly, and run the graph.</p><p>You can also use <b>babeltrace2</b> to list the available plugins or to query an object from a component class.</p>
<p>See <b>babeltrace2</b>(1).</p> <p>Babeltrace 2 Python bindings</p>
<p>A Python 3 package (<b>bt2</b>) which offers a Pythonic interface of libbabeltrace2.</p><p>You can perform the same operations which are available in libbabeltrace2 with the Python bindings, but more conveniently and with less code. However, the Python bindings are less performant than libbabeltrace2.</p> <p>Babeltrace 2 project plugins</p>
<p>The Babeltrace 2 plugins shipped with the project.</p><p>Those plugins aren’t special in that they only rely on libbabeltrace2 and you don’t need them to use libbabeltrace2, <b>babeltrace2</b>(1), or the Python bindings. However, the project plugins provide many widely used trace format encoders/decoders as well as common trace processing graph utilities.</p>
<p>The Babeltrace 2 project plugins are:</p>
<p><b>ctf</b></p>
<p>Common Trace Format (see &lt;https://diamon.org/ctf/&gt;) (CTF) input/output, including the LTTng live source.</p><p>See <b>babeltrace2-plugin-ctf</b>(7).</p> <p><b>lttng-utils</b></p>
<p>Graph utilities specific to LTTng (see &lt;https://lttng.org/&gt;) traces.</p><p>See <b>babeltrace2-plugin-lttng-utils</b>(7).</p> <p><b>text</b></p>
<p>Plain text input/output.</p><p>See <b>babeltrace2-plugin-text</b>(7).</p> <p><b>utils</b></p>
<p>Common graph utilities (muxer, trimmer, counter, dummy sink).</p><p>See <b>babeltrace2-plugin-utils</b>(7).</p> <h3>Changes since Babeltrace 1</h3>
<p>This manual page is an introduction to Babeltrace 2, a rewrite of Babeltrace 1 with a focus on extensibility, flexibility, and interoperability.</p>
<p>Babeltrace 1 exists since 2010.</p>
<p>You can install both projects on the same file system as there are no file name conflicts.</p>
<p>The major improvements brought by Babeltrace 2 are:</p>
<p>General</p> 
<p>•Full plugin support: any user can distribute a Babeltrace 2 plugin and, as long as libbabeltrace2 finds it, any application linked to libbabeltrace2 can load it and use it.</p><p>Plugins aren’t just trace format encoders and decoders: they package source, filter, and sink component classes so that you can connect specialized, reusable components together in a trace processing graph to create a customized trace conversion or analysis device.</p>
<p>This modular strategy is much like how the FFmpeg (see &lt;https://www.ffmpeg.org/&gt;), GStreamer (see &lt;https://gstreamer.freedesktop.org/&gt;), and DirectShow (see &lt;https://en.wikipedia.org/wiki/DirectShow&gt;) projects approach media stream processing.</p> 
<p>•All the parts of the Babeltrace 2 project run on the major operating systems, including Windows and macOS.</p>

<p>•Some component classes, such as <b>sink.text.pretty</b> (similar to the <b>text</b> output format of <b><a href="/docs/linux/man/1-babeltrace/">babeltrace</a></b>(1)) and <b>sink.text.details</b>, can write color codes to the standard output when it’s connected to a color-enabled terminal.</p><p>The Babeltrace 2 log, printed to the standard output, can also be colorized.</p> <p>Command-line interface</p> 
<p>•Whereas you can convert traces from one format to another with the Babeltrace 1 CLI tool, <b><a href="/docs/linux/man/1-babeltrace/">babeltrace</a></b>(1), you can also execute a custom trace manipulation task with <b>babeltrace2</b>(1) thanks to the <b>babeltrace2-run</b>(1) command.</p>

<p>•The <b>babeltrace2-convert</b>(1) command features an automatic source component discovery algorithm to find the best suited components to create for a given non-option argument (file or directory path, or custom string like an LTTng live (see &lt;https://lttng.org&gt;) URL).</p><p>For example:</p>
 <pre>$ babeltrace2 /path/to/ctf/trace</pre>  <pre>$ babeltrace2 net://localhost/host/myhost/my-session</pre> <p>CTF (see &lt;https://diamon.org/ctf/&gt;) 1.8 and 2 input/output</p> 
<p>•The <b>source.ctf.fs</b> component class, which is more or less the equivalent of the Babeltrace 1 <b>ctf</b> input format, has features not found in Babeltrace 1:</p>
<p>•The component handles many trace quirks which are the results of known tracer bugs and corner cases (LTTng-UST, LTTng-modules, and barectf (see &lt;https://github.com/efficios/barectf&gt;)), making it possible to decode malformed packets.</p>

<p>•The component merges CTF traces sharing the same identity into a single, logical trace.</p><p>This feature supports LTTng 2.11’s tracing session rotation trace chunks.</p> 
<p>•With a <b>sink.ctf.fs</b> component, you can create CTF traces on the file system.</p><p>With <b>babeltrace2</b>(1), you can use the <b>--output-format=ctf</b> and <b>--output</b> options to create an implicit <b>sink.ctf.fs</b> component.</p>
<p>For example:</p>
 <pre>$ babeltrace2 /path/to/input/trace \
              --output-format=ctf --output=trace-dir</pre> <p>LTTng live (see &lt;https://lttng.org&gt;) input</p> 
<p>•The <b><a href="/docs/linux/man/1-babeltrace/">babeltrace</a></b>(1) command exits successfully when it cannot find an LTTng live (<b>--input-format=lttng-live</b> option) tracing session.</p><p>The <b>session-not-found-action</b> initialization parameter controls what a <b>source.ctf.lttng-live</b> message iterator does when it cannot find the remote tracing session.</p>
<p>If the action is <b>end</b>, then the message iterator does like <b><a href="/docs/linux/man/1-babeltrace/">babeltrace</a></b>(1) and simply ends successfully.</p>
<p>If the action is <b>continue</b> (the default), then the message iterator never ends: it keeps on trying until the tracing session exists, indeed subscribing to the session.</p> <p>Library</p> 
<p>•libbabeltrace2 shares nothing with libbabeltrace.</p><p>The Babeltrace 2 library C API has features such as:</p>

<p>•A single header file.</p>

<p>•Function precondition and postcondition checking.</p>

<p>•Object-oriented model with shared and unique objects.</p>

<p>•Strict C typing and <b>const</b> correctness.</p>

<p>•User-extensible classes.</p>

<p>•Rich, thread-safe error reporting.</p>

<p>•Per-component and per-subsystem logging levels.</p>

<p>•Trace intermediate representation (IR) objects to make the API trace-format-agnostic.</p>

<p>•A versioned protocol for message interchange between components to enable forward and backward compatibility.</p> 
<p>•You can build the library in developer mode to enable an extensive set of function precondition and postcondition checks.</p><p>The developer mode can help detect programming errors early when you develop a Babeltrace 2 plugin or an application using libbabeltrace2.</p>
<p>See the project <b>README</b> for build-time requirements and detailed build instructions.</p> <h2>BABELTRACE 2 CONCEPTS</h2>
<p>This section defines the main concepts of the Babeltrace 2 project.</p>
<p>These concepts translate into types and functions in libbabeltrace2 and its Python bindings, but also as command-line actions and options in the <b>babeltrace2</b> program. The other Babeltrace 2 manual pages assume that you are familiar with the following definitions.</p>
<p>Some Babeltrace 2 concepts are interdependent: it’s normal to jump from one definition to another to understand the big picture.</p>
<p>Component class</p>
<p>A reusable class which you can instantiate as one or more components within a trace processing graph.</p><p>There are three types of component classes used to create the three types of components: source, filter, and sink.</p>
<p>A component class implements methods, one of which is an initialization method, or constructor, to create a component. You pass <i>initialization parameters</i> to this method to customize the created component. For example, the initialization method of the <b>source.ctf.fs</b> component class accepts a mandatory <b>inputs</b> parameter which is an array of file system path(s) to the CTF trace(s). It also accepts an optional <b>clock-class-offset-ns</b> parameter which is an offset, in nanoseconds, to add to all the clock classes (descriptors of stream clocks) found in the metadata stream of the traces.</p>
<p>A component class can have a description and a help text.</p> <p>Component</p>
<p>A node within a trace processing graph.</p><p>There are three types of components:</p>
<p>Source component</p>
<p>An input component which produces messages.</p><p>Examples: CTF files input, log file input, LTTng live input, random event generator.</p> <p>Filter component</p>
<p>An intermediate component which can transform the messages it consumes, augment them, sort them, discard them, or create new ones.</p><p>Examples: filter which removes messages based on an expression, filter which adds debugging information to selected events, message muxer, trace trimmer.</p> <p>Sink component</p>
<p>An output component which consumes messages and usually writes them to one or more formatted files.</p><p>Examples: log file output, CTF files output, pretty-printed plain text output.</p> <p>Components are connected together within a trace processing graph through their ports. Source components have output ports, sink components have input ports, and filter components have both.</p>
<p>A component is the instance of a component class. The terms <i>component</i> and <i>component class instance</i> are equivalent.</p>
<p>Within a trace processing graph, each component has a unique name. This isn’t the name of its component class, but an instance name. If <b>human</b> is a component class name, then <b>Nancy</b> and <b>John</b> could be component names.</p>
<p>Once a graph is configured (the first time it runs), you cannot add components to it for the remaining graph lifetime.</p> <p>Port</p>
<p>A connection point, on a component, from which are sent or where are received messages when the trace processing graph runs.</p><p>An output port is from where messages are sent. An input port is where messages are received. Source components have output ports, sink components have input ports, and filter components have both.</p>
<p>You can only connect an output port to a single input port.</p>
<p>All ports don’t need to be connected.</p>
<p>A filter or sink component receiving messages from its input ports is said to <i>consume</i> messages.</p>
<p>The link between an output port and input port is a connection.</p>
<p>Once a graph is configured (the first time it runs), you cannot connect ports for the remaining graph lifetime.</p> <p>Connection</p>
<p>The link between an output port and an input port through which messages flow when a trace processing graph runs.</p>
<p>Message iterator</p>
<p>An iterator on an input port of which the returned elements are messages.</p><p>A component or another message iterator can create many message iterators on a single input port, before or while the trace processing graph runs.</p> <p>Message</p>
<p>The element of a message iterator.</p><p>Messages flow from output ports to input ports.</p>
<p>A source component message iterator produces messages, while a sink component consumes them. A filter component message iterator can both consume and produce messages.</p>
<p>The main types of messages are:</p>
<p>Event</p>
<p>A trace event record within a packet or within a stream.</p>
<p>Packet beginning</p>
<p>The beginning of a packet within a stream.</p><p>A packet is a conceptual container of events.</p> <p>Packet end</p>
<p>The end of a packet within a stream.</p>
<p>Stream beginning</p>
<p>The beginning of a stream.</p><p>A stream is a conceptual container of packets and/or events.</p>
<p>Usually, a given source component output port sends packet and event messages which belong to a single stream, but it’s not required.</p> <p>Stream end</p>
<p>The end of a stream.</p>
<p>Discarded events</p>
<p>A count of discarded events within a given time interval for a given stream.</p>
<p>Discarded packets</p>
<p>A count of discarded packets within a given time interval for a given stream.</p>
<p>The <i>Message Interchange Protocol</i> (MIP) dictates the expected types, order, and contents of messages. When you create a trace processing graph, you specify a MIP version, and all the components of said graph must comply with the selected protocol. This feature is what makes forward and backward compatibility possible when a Babeltrace 2 release changes the libbabeltrace2 API.</p> <p>Trace processing graph</p>
<p>A filter graph (see &lt;https://en.wikipedia.org/wiki/Filter_graph&gt;) where nodes are components and messages flow from output ports to input ports.</p><p>You can build a trace processing graph with libbabeltrace2, with the Babeltrace 2 Python bindings, or with the <b>babeltrace2-run</b>(1) and <b>babeltrace2-convert</b>(1) CLI commands.</p>
<p>When a trace processing graph <i>runs</i>, the sink components consume messages from their input ports, making all the graph message iterators work one message at a time to perform the trace conversion or analysis duty.</p> <p>Plugin</p>
<p>A container, or package, of component classes as a shared library or Python module.</p><p>Each component class within a plugin has a type (source, filter, or sink) and a name. The type and name pair is unique within a given plugin.</p>
<p>libbabeltrace2 can load a plugin (<b>.so</b>, <b>.dll</b>, or <b>.py</b> file) at run time: the result is a plugin object in which you can find a specific component class and instantiate it within a trace processing graph as a component.</p>
<p>The <b>babeltrace2</b> program uses the <i>COMP-CLS-TYPE.PLUGIN-NAME.COMP-CLS-NAME</i> format to identify a specific component class within a specific plugin. <i>COMP-CLS-TYPE</i> is either <b>source</b> (or <b>src</b>), <b>filter</b> (or <b>flt</b>), or <b>sink</b>.</p>
<p>You can list the available Babeltrace 2 plugins with the <b>babeltrace2-list-plugins</b>(1) command.</p> <p>Query</p>
<p>An operation with which you can get a named object from a component class, possibly with custom query parameters.</p><p>The plain text metadata stream of a CTF trace and the available LTTng live sessions of a given LTTng relay daemon are examples of query objects.</p>
<p>You can use libbabeltrace2, the Babeltrace 2 Python bindings, or the <b>babeltrace2-query</b>(1) CLI command to query a component class object.</p> <h2>TRACE PROCESSING GRAPH REPRESENTATION</h2>
<p>In the Babeltrace 2 manual pages, a component is represented with a box. The box has the component class type, plugin name, and component class name at the top. Just below, between square brackets, is its component name within the trace processing graph. Each port is represented with an <b>@</b> symbol on the border(s) of the component box with its name inside the box. Output ports are on the right border of the box while input ports are on its left border.</p>
<p>For example, here’s a source component box:</p>
 <pre>+------------+
| src.ctf.fs |
|  [my-src]  |
|            |
|    stream0 @
|    stream1 @
|    stream2 @
+------------+</pre> <p>This one is an instance of the <b>source.ctf.fs</b> component class named <b>my-src</b>. It has three output ports named <b>stream0</b>, <b>stream1</b>, and <b>stream2</b>.</p>
<p>A trace processing graph is represented with multiple component boxes connected together. The connections are arrows from output ports to input ports.</p>
<p>For example, here’s a simple conversion graph:</p>
 <pre>+------------+    +-----------------+    +------------------+
| src.ctf.fs |    | flt.utils.muxer |    | sink.text.pretty |
|    [ctf]   |    |     [muxer]     |    |      [text]      |
|            |    |                 |    |                  |
|    stream0 @---&gt;@ in0         out @---&gt;@ in               |
|    stream1 @---&gt;@ in1             |    +------------------+
|    stream2 @---&gt;@ in2             |
+------------+    @ in3             |
                  +-----------------+</pre> <p>Note that input port <b>in3</b> of component <b>muxer</b> isn’t connected in this example.</p>
<p>Sometimes, we symbolically represent other resources which are consumed from or produced by components. In this case, arrows are used, but they don’t go to or from port symbols (<b>@</b>), except for messages. For example, in the graph above, the <b>ctf</b> source component consumes a CTF trace and the <b>text</b> sink component prints plain text to the terminal, so here’s a more complete diagram:</p>
 <pre>CTF trace
  |
  |   +------------+    +-----------------+    +------------------+
  |   | src.ctf.fs |    | flt.utils.muxer |    | sink.text.pretty |
  '--&gt;|    [ctf]   |    |     [muxer]     |    |      [text]      |
      |            |    |                 |    |                  |
      |    stream0 @---&gt;@ in0         out @---&gt;@ in               |
      |    stream1 @---&gt;@ in1             |    +-----+------------+
      |    stream2 @---&gt;@ in2             |          |
      +------------+    @ in3             |          '--&gt; Terminal
                        +-----------------+</pre> <p>Here’s another example of a more complex graph which splits a specific stream using some criteria:</p>
 <pre>+------------+    +-----------------+    +------------------+
| src.ctf.fs |    | flt.utils.muxer |    | sink.text.pretty |
|  [ctf-in]  |    |     [muxer]     |    |      [text]      |
|            |    |                 |    |                  |
|    stream0 @---&gt;@ in0         out @---&gt;@ in               |
|    stream1 @---&gt;@ in1             |    +------------------+
|    stream2 @-.  @ in2             |
+------------+ |  +-----------------+      +-------------+
               |                           | sink.ctf.fs |
               |                           |  [ctf-out0] |
               |  +-------------------+    |             |
               |  | flt.some.splitter | .-&gt;@ in          |
               |  |     [splitter]    | |  +-------------+
               |  |                   | |
               '-&gt;@ in              A @-'  +-------------+
                  |                 B @-.  | sink.ctf.fs |
                  +-------------------+ |  |  [ctf-out1] |
                                        |  |             |
                                        '-&gt;@ in          |
                                           +-------------+</pre> <h2>BUGS</h2>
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
<p>This manual page is part of the Babeltrace 2 project.</p>
<p>Babeltrace is distributed under the MIT license (see &lt;https://opensource.org/licenses/MIT&gt;).</p> <h2>SEE ALSO</h2>
<p><b>babeltrace2</b>(1)</p>
