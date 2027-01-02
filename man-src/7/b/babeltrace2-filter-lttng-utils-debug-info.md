---
title: "babeltrace2-filter.lttng-utils.debug-info(7)"
name: "babeltrace2-filter-lttng-utils-debug-info"
section: "7"
letter: "b"
url: "/docs/linux/man/7-babeltrace2-filter-lttng-utils-debug-info/"
description: "babeltrace2-filter.lttng-utils.debug-info – Babeltrace 2: Debugging information filter component class for LTTng traces"
---

<p>babeltrace2-filter.lttng-utils.debug-info – Babeltrace 2: Debugging information filter component class for LTTng traces</p> <h2>DESCRIPTION</h2>
<p>A Babeltrace 2 <b>filter.lttng-utils.debug-info</b> message iterator creates and emits copies of upstream messages, augmenting LTTng event messages with debugging information when it’s available and possible.</p>
 <pre>Messages without
debugging information
  |
  |  +----------------------------+
  |  | flt.lttng-utils.debug-info |
  |  |                            |
  '-&gt;@ in                     out @--&gt; Messages with
     +----------------------------+    debugging information</pre> <p>See <b>babeltrace2-intro</b>(7) to learn more about the Babeltrace 2 project and its core concepts.</p>
<p>A <b>filter.lttng-utils.debug-info</b> message iterator uses the LTTng state dump events as well as the <b>ip</b> (instruction pointer) and <b>vpid</b> (process ID) common context fields of the event to locate and read the corresponding debugging information. The message iterator can find the extra debugging information in an executable file or in a directory containing debugging information which the compiler creates.</p>
<p>The new LTTng events (copies of the original ones with added debugging information) contain, when possible, a new event common context structure field (besides the <b>ip</b> field) named <b>debug_info</b> by default (you can use the <b>debug-info-field-name</b> parameter to choose another name). This structure field contains the following fields:</p>
<p><b>bin</b> [string]</p>
<p>Executable path or name followed with <b>@ADDR</b> or <b>+ADDR</b>, where <b>ADDR</b> is the address (hexadecimal) where it was loaded while being traced.</p><p><b>@ADDR</b> means <b>ADDR</b> is an absolute address, and <b>+ADDR</b> means <b>ADDR</b> is a relative address.</p>
<p>Examples: <b>my-program@0x4b7fdd23</b>, <b>my-program+0x18d7c</b>.</p> <p><b>func</b> [string]</p>
<p>Function name followed with <b>+OFFSET</b>, where <b>OFFSET</b> is the offset (hexadecimal) from the beginning of the function symbol in the executable file.</p><p>Example: <b>load_user_config+0x194</b>.</p> <p><b>src</b> [string]</p>
<p>Source file path or name followed with <b>:LINE</b>, where <b>LINE</b> is the line number in this source file at which the event occurred.</p><p>Example: <b>user-config.c:1025</b>.</p> <p>Any of the previous fields can be an empty string if the debugging information was not available for the analyzed original LTTng event.</p>
<p>A <b>filter.lttng-utils.debug-info</b> message iterator systematically copies the upstream messages, but it only augments compatible LTTng event classes. This means that the message iterator copies messages of non-LTTng trace (see “LTTng prerequisites”) without alteration.</p> <h3>Compile an executable for debugging information analysis</h3>
<p>With GCC or Clang, you need to compile the program or library source files in debug mode with the <b>-g</b> option. This option makes the compiler generate debugging information in the native format of the operating system. This format is recognized by a <b>filter.lttng-utils.debug-info</b> component: it can translate the instruction pointer field of an event common context to a source file and line number, along with the name of the surrounding function.</p>

<p><br/>
<b>Important</b></p><p>This component class only supports the debugging information in DWARF format, version 2 or later. Use the <b>-gdwarf</b> or <b>-gdwarf-VERSION</b> (where <b>VERSION</b> is the DWARF version) compiler options to explicitly generate DWARF debugging information.</p>
 <p>If you don’t compile the source files of the executable with the <b>-g</b> option or with an equivalent option, then no DWARF information is available: the message iterator uses ELF symbols from the executable file instead. In this case, the events that the message iterator creates don’t contain the source file and line number (see the <b>src</b> field), but only the name of the nearest function symbol with an offset in bytes to the location in the executable from which the LTTng event occurred (see the <b>func</b> field).</p>
<p>If the executable file has neither ELF symbols nor DWARF information, then the <b>filter.lttng-utils.debug-info</b> message iterator cannot map the event to its source location: the message iterator still copies the upstream messages but without altering them.</p> <h3>LTTng prerequisites</h3>
<p>A <b>filter.lttng-utils.debug-info</b> message iterator can only analyze user space events which LTTng (see &lt;https://lttng.org&gt;) 2.8.0 or later generates.</p>
<p>To get debugging information for LTTng-UST events which occur in executables and libraries which the system loader loads (what you can see with <b><a href="/docs/linux/man/1-ldd/">ldd</a></b>(1)):</p>

<p>1.Add the <b>ip</b> and <b>vpid</b> context fields to user space event records:</p> <pre>$ lttng add-context --userspace --type=ip --type=vpid</pre> <p>See <b><a href="/docs/linux/man/1-lttng-add-context/">lttng-add-context</a></b>(1) for more details.</p> 
<p>2.Enable the LTTng-UST state dump events:</p> <pre>$ lttng enable-event --userspace 'lttng_ust_statedump:*'</pre> <p>See <b><a href="/docs/linux/man/1-lttng-enable-event/">lttng-enable-event</a></b>(1) and <b><a href="/docs/linux/man/3-lttng-ust/">lttng-ust</a></b>(3) for more details.</p> <p>To get debugging information for LTTng-UST events which occur in dynamically loaded objects, for example plugins:</p>

<p>1.Do the previous steps (add context fields and enable the LTTng-UST state dump events).</p>

<p>2.Enable the LTTng-UST dynamic linker tracing helper events:</p> <pre>$ lttng enable-event --userspace 'lttng_ust_dl:*'</pre> <p>See <b><a href="/docs/linux/man/3-lttng-ust-dl/">lttng-ust-dl</a></b>(3) for more details.</p> 
<p>3.When you are ready to trace, start your application with the <b>LD_PRELOAD</b> environment variable set to <b>liblttng-ust-dl.so</b>:</p> <pre>$ LD_PRELOAD=liblttng-ust-dl.so my-app</pre> <h3>Separate debugging information</h3>
<p>You can store DWARF debugging information outside the executable itself, whether it’s to reduce the file size of the executable or simply to facilitate sharing the debugging information.</p>
<p>This is usually achieved via one of two mechanisms, namely <i>build ID</i> and <i>debug link</i>. Their use and operation is described in the Debugging Information in Separate Files (see &lt;https://sourceware.org/gdb/onlinedocs/gdb/Separate-Debug-Files.html&gt;) section of GDB’s documentation.</p>
<p>A <b>filter.lttng-utils.debug-info</b> message iterator can find separate debugging information files automatically, as long as they meet the requirements stated in this manual page.</p>
<p>The debugging information lookup order is the same as GDB’s, namely:</p>

<p>1.Within the executable file itself.</p>

<p>2.Through the build ID method in the <b>/usr/lib/debug/.build-id</b> directory.</p>

<p>3.In the various possible debug link locations.</p>
<p>The message iterator uses the first debugging information file that it finds.</p>
<p>You can use the <b>debug-info-dir</b> initialization parameter to override the default <b>/usr/lib/debug</b> directory used in the build ID and debug link methods.</p>

<p><br/>
<b>Note</b></p><p>It’s currently not possible to make this component search for debugging information in multiple directories.</p>
 <h3>Target prefix</h3>
<p>The debugging information analysis that a <b>filter.lttng-utils.debug-info</b> message iterator performs uses the paths to the executables as collected during tracing as the default mechanism to resolve DWARF and ELF information.</p>
<p>If the trace was recorded on a separate machine, however, then you can use the <b>target-prefix</b> parameter to specify a prefix directory, that is, the root of the target file system.</p>
<p>For example, if the path of an instrumented executable is <b>/usr/bin/foo</b> on the target system, then you can place this file at <b>/home/user/target/usr/bin/foo</b> on the system on which you use a <b>filter.lttng-utils.debug-info</b> component. In this case, the target prefix to use is <b>/home/user/target</b>.</p> <h2>INITIALIZATION PARAMETERS</h2>
<p><b>debug-info-dir</b>=<i>DIR</i> [optional string]</p>
<p>Use <i>DIR</i> as the directory from which to load debugging information with the build ID and debug link methods instead of <b>/usr/lib/debug</b>.</p>
<p><b>debug-info-field-name</b>=<i>NAME</i> [optional string]</p>
<p>Name the debugging information structure field in the common context of the created events <i>NAME</i> instead of the default <b>debug_info</b>.</p>
<p><b>full-path</b>=<i>VAL</i> [optional boolean]</p>
<p>If <i>VAL</i> is true, then use the full path when writing the executable name (<b>bin</b>) and source file name (<b>src</b>) fields in the <b>debug_info</b> context field of the created events.</p><p>Default: false.</p> <p><b>target-prefix</b>=<i>DIR</i> [optional string]</p>
<p>Use <i>DIR</i> as the root directory of the target file system instead of <b>/</b>.</p> <h2>PORTS</h2> <pre>+----------------------------+
| flt.lttng-utils.debug-info |
|                            |
@ in                     out @
+----------------------------+</pre> <h3>Input</h3>
<p><b>in</b></p>
<p>Single input port.</p> <h3>Output</h3>
<p><b>out</b></p>
<p>Single output port.</p> <h2>BUGS</h2>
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
<p><b>babeltrace2-intro</b>(7), <b>babeltrace2-plugin-lttng-utils</b>(7), <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1), <b><a href="/docs/linux/man/1-lttng-add-context/">lttng-add-context</a></b>(1)</p>
