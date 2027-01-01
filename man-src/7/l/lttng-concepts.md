---
title: "lttng-concepts(7)"
name: "lttng-concepts"
section: "7"
letter: "l"
url: "/docs/linux/man/7-lttng-concepts/"
description: "lttng-concepts – LTTng concepts"
---

<p>lttng-concepts – LTTng concepts</p> <h2>DESCRIPTION</h2>
<p>This manual page documents the concepts of LTTng.</p>
<p>Many other LTTng manual pages refer to this one so that you can understand what are the various LTTng objects and how they relate to each other.</p>
<p>The concepts of LTTng 2.15.1 are:</p>

<p>•Instrumentation point, event rule, and event</p>

<p>•Trigger</p>

<p>•Recording session</p>

<p>•Tracing domain</p>

<p>•Channel and ring buffer</p>

<p>•Recording event rule and event record</p> <h2>INSTRUMENTATION POINT, EVENT RULE, AND EVENT</h2>
<p>An <i>instrumentation point</i> is a point, within a piece of software, which, when executed, creates an LTTng <i>event</i>.</p>
<p>LTTng offers various types of instrumentation; see the “Instrumentation point types” section below to learn about them.</p>
<p>An <i>event rule</i> is a set of conditions to match a set of events.</p>
<p>When LTTng creates an event <i>E</i>, an event rule <i>ER</i> is said to <i>match</i> <i>E</i> when <i>E</i> satisfies <b>all</b> the conditions of <i>ER</i>. This concept is similar to a regular expression which matches a set of strings.</p>
<p>When an event rule matches an event, LTTng <i>emits</i> the event, therefore attempting to execute one or more actions.</p>
<p><b>Important</b> <br/>
</p> <p>The event creation and emission processes are documentation concepts to help understand the journey from an instrumentation point to the execution of actions.</p>
<p>The actual creation of an event can be costly because LTTng needs to evaluate the arguments of the instrumentation point.</p>
<p>In practice, LTTng implements various optimizations for the Linux kernel and user space tracing domains (see the “TRACING DOMAIN” section below) to avoid actually creating an event when the tracer knows, thanks to properties which are independent from the event payload and current context, that it would never emit such an event. Those properties are:</p>

<p>•The instrumentation point type (see the “Instrumentation point types” section below).</p>

<p>•The instrumentation point name.</p>

<p>•The instrumentation point log level.</p>

<p>•For a recording event rule (see the “RECORDING EVENT RULE AND EVENT RECORD” section below):</p>
<p>•The status of the rule itself.</p>

<p>•The status of the channel (see the “CHANNEL AND RING BUFFER” section below).</p>

<p>•The activity of the recording session (started or stopped; see the “RECORDING SESSION” section below).</p>

<p>•Whether or not the process for which LTTng would create the event is allowed to record events (see <b><a href="/docs/linux/man/1-lttng-track/">lttng-track</a></b>(1)).</p> <p>In other words: if, for a given instrumentation point <i>IP</i>, the LTTng tracer knows that it would never emit an event, executing <i>IP</i> represents a simple boolean variable check and, for a Linux kernel recording event rule, a few process attribute checks.</p>
 <p>As of LTTng 2.15.1, there are two places where you can find an event rule:</p>
<p>Recording event rule</p>
<p>A specific type of event rule of which the action is to record the matched event as an event record.</p><p>See the “RECORDING EVENT RULE AND EVENT RECORD” section below.</p>
<p>Create or enable a recording event rule with the <b><a href="/docs/linux/man/1-lttng-enable-event/">lttng-enable-event</a></b>(1) command.</p>
<p>List the recording event rules of a specific recording session and/or channel with the <b><a href="/docs/linux/man/1-lttng-list/">lttng-list</a></b>(1) and <b><a href="/docs/linux/man/1-lttng-status/">lttng-status</a></b>(1) commands.</p> <p>“Event rule matches” trigger condition (since LTTng 2.13)</p>
<p>When the event rule of the trigger condition matches an event, LTTng can execute user-defined actions such as sending an LTTng notification, starting a recording session, and more.</p><p>See <b><a href="/docs/linux/man/1-lttng-add-trigger/">lttng-add-trigger</a></b>(1) and <b>lttng-event-rule</b>(7).</p> <p>For LTTng to emit an event <i>E</i>, <i>E</i> must satisfy <b>all</b> the basic conditions of an event rule <i>ER</i>, that is:</p>

<p>•The instrumentation point from which LTTng creates <i>E</i> has a specific type.</p><p>See the “Instrumentation point types” section below.</p> 
<p>•A pattern matches the name of <i>E</i> while another pattern doesn’t.</p>

<p>•The log level of the instrumentation point from which LTTng creates <i>E</i> is at least as severe as some value, or is exactly some value.</p>

<p>•The fields of the payload of <i>E</i> and the current context fields satisfy a filter expression.</p>
<p>A recording event rule has additional, implicit conditions to satisfy. See the “RECORDING EVENT RULE AND EVENT RECORD” section below to learn more.</p> <h3>Instrumentation point types</h3>
<p>As of LTTng 2.15.1, the available instrumentation point types are, depending on the tracing domain (see the “TRACING DOMAIN” section below):</p>
<p>Linux kernel</p> <p>LTTng tracepoint</p>
<p>A statically defined point in the source code of the kernel image or of a kernel module using the LTTng-modules macros.</p><p>List the available Linux kernel tracepoints with <b>lttng list --kernel</b>. See <b><a href="/docs/linux/man/1-lttng-list/">lttng-list</a></b>(1) to learn more.</p> <p>Linux kernel system call</p>
<p>Entry, exit, or both of a Linux kernel system call.</p><p>List the available Linux kernel system call instrumentation points with <b>lttng list --kernel --syscall</b>. See <b><a href="/docs/linux/man/1-lttng-list/">lttng-list</a></b>(1) to learn more.</p> <p>Linux kprobe</p>
<p>A single probe dynamically placed in the compiled kernel code.</p><p>When you create such an instrumentation point, you set its memory address or symbol name.</p> <p>Linux user space probe</p>
<p>A single probe dynamically placed at the entry of a compiled user space application/library function through the kernel.</p><p>When you create such an instrumentation point, you set:</p>
<p>With the ELF method</p>
<p>Its application/library path and its symbol name.</p>
<p>With the USDT method</p>
<p>Its application/library path, its provider name, and its probe name.</p><p>“USDT” stands for SystemTap User-level Statically Defined Tracing, a DTrace-style marker.</p> <p>As of LTTng 2.15.1, LTTng only supports USDT probes which are NOT reference-counted.</p> <p>Linux kretprobe</p>
<p>Entry, exit, or both of a Linux kernel function.</p><p>When you create such an instrumentation point, you set the memory address or symbol name of its function.</p> <p>User space</p> <p>LTTng tracepoint</p>
<p>A statically defined point in the source code of a C/C++ application/library using the LTTng-UST macros.</p><p>List the available Linux kernel tracepoints with <b>lttng list --userspace</b>. See <b><a href="/docs/linux/man/1-lttng-list/">lttng-list</a></b>(1) to learn more.</p> <p><b>java.util.logging</b>, Apache log4j 1.x, Apache Log4j 2, and Python</p> <p>Java or Python logging statement</p>
<p>A method call on a Java or Python logger attached to an LTTng-UST handler.</p><p>List the available Java and Python loggers with <b>lttng list --jul</b>, <b>lttng list --log4j</b>, <b>lttng list --log4j2</b>, and <b>lttng list --python</b>. See <b><a href="/docs/linux/man/1-lttng-list/">lttng-list</a></b>(1) to learn more.</p> <h2>TRIGGER</h2>
<p>A <i>trigger</i> associates a condition to one or more actions.</p>
<p>When the condition of a trigger is satisfied, LTTng attempts to execute its actions.</p>
<p>As of LTTng 2.15.1, the available trigger conditions and actions are:</p>
<p>Conditions</p> 
<p>•The consumed buffer size of a given recording session (see the “RECORDING SESSION” section below) becomes greater than some value.</p>

<p>•The buffer usage of a given channel (see the “CHANNEL AND RING BUFFER” section below) becomes greater than some value.</p>

<p>•The buffer usage of a given channel becomes less than some value.</p>

<p>•There’s an ongoing recording session rotation (see the “Recording session rotation” section below).</p>

<p>•A recording session rotation becomes completed.</p>

<p>•An event rule matches an event.</p><p>As of LTTng 2.15.1, this is the only available condition when you add a trigger with the <b><a href="/docs/linux/man/1-lttng-add-trigger/">lttng-add-trigger</a></b>(1) command. The other ones are available through the liblttng-ctl C API.</p> <p>Actions</p> 
<p>•Send a notification to a user application.</p>

<p>•Start a given recording session, like <b><a href="/docs/linux/man/1-lttng-start/">lttng-start</a></b>(1) would do.</p>

<p>•Stop a given recording session, like <b><a href="/docs/linux/man/1-lttng-stop/">lttng-stop</a></b>(1) would do.</p>

<p>•Archive the current trace chunk of a given recording session (rotate), like <b><a href="/docs/linux/man/1-lttng-rotate/">lttng-rotate</a></b>(1) would do.</p>

<p>•Take a snapshot of a given recording session, like <b><a href="/docs/linux/man/1-lttng-snapshot/">lttng-snapshot</a></b>(1) would do.</p> <p>A trigger belongs to a session daemon (see <b><a href="/docs/linux/man/8-lttng-sessiond/">lttng-sessiond</a></b>(8)), not to a specific recording session. For a given session daemon, each Unix user has its own, private triggers. Note, however, that the <b>root</b> Unix user may, for the root session daemon:</p>

<p>•Add a trigger as another Unix user.</p>

<p>•List all the triggers, regardless of their owner.</p>

<p>•Remove a trigger which belongs to another Unix user.</p>
<p>For a given session daemon and Unix user, a trigger has a unique name.</p>
<p>Add a trigger to a session daemon with the <b><a href="/docs/linux/man/1-lttng-add-trigger/">lttng-add-trigger</a></b>(1) command.</p>
<p>List the triggers of your Unix user (or of all users if your Unix user is <b>root</b>) with the <b><a href="/docs/linux/man/1-lttng-list-triggers/">lttng-list-triggers</a></b>(1) command.</p>
<p>Remove a trigger with the <b><a href="/docs/linux/man/1-lttng-remove-trigger/">lttng-remove-trigger</a></b>(1) command.</p> <h2>RECORDING SESSION</h2>
<p>A <i>recording session</i> (named “tracing session” prior to LTTng 2.13) is a stateful dialogue between you and a session daemon (see <b><a href="/docs/linux/man/8-lttng-sessiond/">lttng-sessiond</a></b>(8)) for everything related to event recording.</p>
<p>Everything that you do when you control LTTng tracers to record events happens within a recording session. In particular, a recording session:</p>

<p>•Has its own name, unique for a given session daemon.</p>

<p>•Has its own set of trace files, if any.</p>

<p>•Has its own state of activity (started or stopped).</p><p>An active recording session is an implicit recording event rule condition (see the “RECORDING EVENT RULE AND EVENT RECORD” section below).</p> 
<p>•Has its own mode (local, network streaming, snapshot, or live).</p><p>See the “Recording session modes” section below to learn more.</p> 
<p>•Has its own channels (see the “CHANNEL AND RING BUFFER” section below) to which are attached their own recording event rules.</p>

<p>•Has its own process attribute inclusion sets (see <b><a href="/docs/linux/man/1-lttng-track/">lttng-track</a></b>(1)).</p>
<p>Those attributes and objects are completely isolated between different recording sessions.</p>
<p>A recording session is like an ATM session: the operations you do on the banking system through the ATM don’t alter the data of other users of the same system. In the case of the ATM, a session lasts as long as your bank card is inside. In the case of LTTng, a recording session lasts from the <b><a href="/docs/linux/man/1-lttng-create/">lttng-create</a></b>(1) command to the <b><a href="/docs/linux/man/1-lttng-destroy/">lttng-destroy</a></b>(1) command.</p>
<p>A recording session belongs to a session daemon (see <b><a href="/docs/linux/man/8-lttng-sessiond/">lttng-sessiond</a></b>(8)). For a given session daemon, each Unix user has its own, private recording sessions. Note, however, that the <b>root</b> Unix user may operate on or destroy another user’s recording session.</p>
<p>Create a recording session with the <b><a href="/docs/linux/man/1-lttng-create/">lttng-create</a></b>(1) command.</p>
<p>List the recording sessions of the connected session daemon with the <b><a href="/docs/linux/man/1-lttng-list/">lttng-list</a></b>(1) command.</p>
<p>Start and stop one or more recording session with the <b><a href="/docs/linux/man/1-lttng-start/">lttng-start</a></b>(1) and <b><a href="/docs/linux/man/1-lttng-stop/">lttng-stop</a></b>(1) commands.</p>
<p>Save and load a recording session with the <b><a href="/docs/linux/man/1-lttng-save/">lttng-save</a></b>(1) and <b><a href="/docs/linux/man/1-lttng-load/">lttng-load</a></b>(1) commands.</p>
<p>Archive the current trace chunk of (rotate) a recording session with the <b><a href="/docs/linux/man/1-lttng-rotate/">lttng-rotate</a></b>(1) command.</p>
<p>Destroy one or more recording sessions with the <b><a href="/docs/linux/man/1-lttng-destroy/">lttng-destroy</a></b>(1) command.</p> <h3>Current recording session</h3>
<p>When you run the <b><a href="/docs/linux/man/1-lttng-create/">lttng-create</a></b>(1) command, LTTng creates the <b>$LTTNG_HOME/.lttngrc</b> file if it doesn’t exist (<b>$LTTNG_HOME</b> defaults to <b>$HOME</b>).</p>
<p><b>$LTTNG_HOME/.lttngrc</b> contains the name of the <i>current recording session</i>.</p>
<p>When you create a new recording session with the <b>create</b> command, LTTng updates the current recording session.</p>
<p>The following <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1) commands select the current recording session if you don’t specify one:</p>

<p>•<b><a href="/docs/linux/man/1-lttng-add-context/">lttng-add-context</a></b>(1)</p>

<p>•<b><a href="/docs/linux/man/1-lttng-clear/">lttng-clear</a></b>(1)</p>

<p>•<b><a href="/docs/linux/man/1-lttng-destroy/">lttng-destroy</a></b>(1)</p>

<p>•<b><a href="/docs/linux/man/1-lttng-disable-channel/">lttng-disable-channel</a></b>(1)</p>

<p>•<b><a href="/docs/linux/man/1-lttng-disable-event/">lttng-disable-event</a></b>(1)</p>

<p>•<b><a href="/docs/linux/man/1-lttng-disable-rotation/">lttng-disable-rotation</a></b>(1)</p>

<p>•<b><a href="/docs/linux/man/1-lttng-enable-channel/">lttng-enable-channel</a></b>(1)</p>

<p>•<b><a href="/docs/linux/man/1-lttng-enable-event/">lttng-enable-event</a></b>(1)</p>

<p>•<b><a href="/docs/linux/man/1-lttng-enable-rotation/">lttng-enable-rotation</a></b>(1)</p>

<p>•<b><a href="/docs/linux/man/1-lttng-regenerate/">lttng-regenerate</a></b>(1)</p>

<p>•<b><a href="/docs/linux/man/1-lttng-reclaim-memory/">lttng-reclaim-memory</a></b>(1)</p>

<p>•<b><a href="/docs/linux/man/1-lttng-rotate/">lttng-rotate</a></b>(1)</p>

<p>•<b><a href="/docs/linux/man/1-lttng-save/">lttng-save</a></b>(1)</p>

<p>•<b><a href="/docs/linux/man/1-lttng-snapshot/">lttng-snapshot</a></b>(1)</p>

<p>•<b><a href="/docs/linux/man/1-lttng-start/">lttng-start</a></b>(1)</p>

<p>•<b><a href="/docs/linux/man/1-lttng-status/">lttng-status</a></b>(1)</p>

<p>•<b><a href="/docs/linux/man/1-lttng-stop/">lttng-stop</a></b>(1)</p>

<p>•<b><a href="/docs/linux/man/1-lttng-track/">lttng-track</a></b>(1)</p>

<p>•<b><a href="/docs/linux/man/1-lttng-untrack/">lttng-untrack</a></b>(1)</p>

<p>•<b><a href="/docs/linux/man/1-lttng-view/">lttng-view</a></b>(1)</p>
<p>Set the current recording session manually with the <b><a href="/docs/linux/man/1-lttng-set-session/">lttng-set-session</a></b>(1) command, without having to edit the <b>.lttngrc</b> file.</p> <h3>Recording session modes</h3>
<p>LTTng offers four recording session modes:</p>
<p>Local mode</p>
<p>Write the trace data to the local file system.</p>
<p>Network streaming mode</p>
<p>Send the trace data over the network to a listening relay daemon (see <b><a href="/docs/linux/man/8-lttng-relayd/">lttng-relayd</a></b>(8)).</p>
<p>Snapshot mode</p>
<p>Only write the trace data to the local file system or send it to a listening relay daemon (<b><a href="/docs/linux/man/8-lttng-relayd/">lttng-relayd</a></b>(8)) when LTTng takes a snapshot.</p><p>LTTng forces all the channels (see the “CHANNEL AND RING BUFFER” section below) to be created to be configured to be snapshot-ready.</p>
<p>LTTng takes a snapshot of such a recording session when any of the following is true:</p>

<p>•You run the <b><a href="/docs/linux/man/1-lttng-snapshot/">lttng-snapshot</a></b>(1) command.</p>

<p>•LTTng executes a <b>snapshot-session</b> trigger action (see the “TRIGGER” section above).</p> <p>Live mode</p>
<p>Send the trace data over the network to a listening relay daemon (see <b><a href="/docs/linux/man/8-lttng-relayd/">lttng-relayd</a></b>(8)) for live reading.</p><p>An LTTng live reader (for example, <b>babeltrace2</b>(1)) can connect to the same relay daemon to receive trace data while the recording session is active.</p> <h3>Recording session rotation</h3>
<p>A <i>recording session rotation</i> is the action of archiving the current trace chunk of the recording session to the file system.</p>
<p>Once LTTng archives a trace chunk, it does NOT manage it anymore: you can read it, modify it, move it, or remove it.</p>
<p>An <i>archived trace chunk</i> is a collection of metadata and data stream files which form a self-contained LTTng trace. See the “Trace chunk naming” section below to learn how LTTng names a trace chunk archive directory.</p>
<p>The <i>current trace chunk</i> of a given recording session includes:</p>

<p>•The stream files which LTTng already wrote to the file system, and which are not part of a previously archived trace chunk, since the most recent event amongst:</p>
<p>•The first time the recording session was started, either with the <b><a href="/docs/linux/man/1-lttng-start/">lttng-start</a></b>(1) command or with a <b>start-session</b> trigger action (see the “TRIGGER” section above).</p>

<p>•The last rotation, performed with:</p>
<p>•An <b><a href="/docs/linux/man/1-lttng-rotate/">lttng-rotate</a></b>(1) command.</p>

<p>•A rotation schedule previously set with <b><a href="/docs/linux/man/1-lttng-enable-rotation/">lttng-enable-rotation</a></b>(1).</p>

<p>•An executed <b>rotate-session</b> trigger action (see the “TRIGGER” section above).</p> 
<p>•The content of all the non-flushed sub-buffers of the channels of the recording session.</p> <h3>Trace chunk archive naming</h3>
<p>A trace chunk archive is a subdirectory of the <b>archives</b> subdirectory within the output directory of a recording session (see the <b>--output</b> option of the <b><a href="/docs/linux/man/1-lttng-create/">lttng-create</a></b>(1) command and of <b><a href="/docs/linux/man/8-lttng-relayd/">lttng-relayd</a></b>(8)).</p>
<p>A trace chunk archive contains, through tracing domain and possibly UID/PID subdirectories, metadata and data stream files.</p>
<p>A trace chunk archive is, at the same time:</p>

<p>•A self-contained LTTng trace.</p>

<p>•A member of a set of trace chunk archives which form the complete trace of a recording session.</p>
<p>In other words, an LTTng trace reader can read both the recording session output directory (all the trace chunk archives), or a single trace chunk archive.</p>
<p>When LTTng performs a recording session rotation, it names the resulting trace chunk archive as such, relative to the output directory of the recording session:</p>
 <pre>archives/<i>BEGIN</i>-<i>END</i>-<i>ID</i></pre> <p><i>BEGIN</i></p>
<p>Date and time of the beginning of the trace chunk archive with the ISO 8601-compatible <i>YYYYmmddTHHMMSS±HHMM</i> form, where <i>YYYYmmdd</i> is the date and <i>HHMMSS±HHMM</i> is the time with the time zone offset from UTC.</p><p>Example: <b>20171119T152407-0500</b></p> <p><i>END</i></p>
<p>Date and time of the end of the trace chunk archive with the ISO 8601-compatible <i>YYYYmmddTHHMMSS±HHMM</i> form, where <i>YYYYmmdd</i> is the date and <i>HHMMSS±HHMM</i> is the time with the time zone offset from UTC.</p><p>Example: <b>20180118T152407+0930</b></p> <p><i>ID</i></p>
<p>Unique numeric identifier of the trace chunk within its recording session.</p>
<p>Trace chunk archive name example:</p>
 <pre>archives/20171119T152407-0500-20171119T151422-0500-3</pre> <h2>TRACING DOMAIN</h2>
<p>A <i>tracing domain</i> identifies a type of LTTng tracer.</p>
<p>A tracing domain has its own properties and features.</p>
<p>There are currently five available tracing domains:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Tracing domain</b></td> <td style="vertical-align: top;"><b>“Event rule matches” trigger condition option</b></td> <td style="vertical-align: top;"><b>Option for other CLI commands</b></td> </tr> <tr> <td style="vertical-align: top;">Linux kernel</td> <td style="vertical-align: top;"><b>--type</b> option starts with <b>kernel:</b></td> <td style="vertical-align: top;"><b>--kernel</b></td> </tr> <tr> <td style="vertical-align: top;">User space</td> <td style="vertical-align: top;"><b>--type</b> option starts with <b>user:</b></td> <td style="vertical-align: top;"><b>--userspace</b></td> </tr> <tr> <td style="vertical-align: top;"><b>java.util.logging</b> (JUL)</td> <td style="vertical-align: top;"><b>--type</b> option starts with <b>jul:</b></td> <td style="vertical-align: top;"><b>--jul</b></td> </tr> <tr> <td style="vertical-align: top;">Apache log4j 1.x</td> <td style="vertical-align: top;"><b>--type</b> option starts with <b>log4j:</b></td> <td style="vertical-align: top;"><b>--log4j</b></td> </tr> <tr> <td style="vertical-align: top;">Apache Log4j 2</td> <td style="vertical-align: top;"><b>--type</b> option starts with <b>log4j2:</b></td> <td style="vertical-align: top;"><b>--log4j2</b></td> </tr> <tr> <td style="vertical-align: top;">Python</td> <td style="vertical-align: top;"><b>--type</b> option starts with <b>python:</b></td> <td style="vertical-align: top;"><b>--python</b></td> </tr>
</table>

<p>You must specify a tracing domain to target a type of LTTng tracer when using some <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1) commands to avoid ambiguity. For example, because the Linux kernel and user space tracing domains support named tracepoints as instrumentation points (see the “INSTRUMENTATION POINT, EVENT RULE, AND EVENT” section above), you need to specify a tracing domain when you create an event rule because both tracing domains could have tracepoints sharing the same name.</p>
<p>You can create channels (see the “CHANNEL AND RING BUFFER” section below) in the Linux kernel and user space tracing domains. The other tracing domains have a single, default channel.</p> <h2>CHANNEL AND RING BUFFER</h2>
<p>A <i>channel</i> is an object which is responsible for a set of ring buffers.</p>
<p>Each ring buffer is divided into multiple <i>sub-buffers</i>. When a recording event rule (see the “RECORDING EVENT RULE AND EVENT RECORD” section below) matches an event, LTTng can record it to one or more sub-buffers of one or more channels.</p>
<p>When you create a channel with the <b><a href="/docs/linux/man/1-lttng-enable-channel/">lttng-enable-channel</a></b>(1) command, you set its final attributes, that is:</p>

<p>•Its buffering scheme.</p><p>See the “Buffering scheme” section below.</p> 
<p>•Its buffer preallocation policy.</p><p>See the “Buffering preallocation policy” section below.</p> 
<p>•Its automatic memory reclaim policy.</p><p>See the “Memory reclaim” section below.</p> 
<p>•What to do when there’s no space left for a new event record because all sub-buffers are full.</p><p>See the “Event record loss mode” section below.</p> 
<p>•The size of each ring buffer and how many sub-buffers a ring buffer has.</p><p>See the “Sub-buffer size and count” section below.</p> 
<p>•The size of each trace file LTTng writes for this channel and the maximum count of trace files.</p><p>See the “Maximum trace file size and count” section below.</p> 
<p>•The periods of its read, switch, monitor, and watchdog timers.</p><p>See the “Timers” section below.</p> 
<p>•For a Linux kernel channel: its output type (<b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) or <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2)).</p><p>See the <b>--output</b> option of the <b><a href="/docs/linux/man/1-lttng-enable-channel/">lttng-enable-channel</a></b>(1) command.</p> 
<p>•For a user space channel: the value of its blocking timeout.</p><p>See the <b>--blocking-timeout</b> option of the <b><a href="/docs/linux/man/1-lttng-enable-channel/">lttng-enable-channel</a></b>(1) command.</p> <p>Note that the <b><a href="/docs/linux/man/1-lttng-enable-event/">lttng-enable-event</a></b>(1) command can automatically create a default channel with sane defaults when no channel exists for the provided tracing domain.</p>
<p>A channel is always associated to a tracing domain (see the “TRACING DOMAIN” section below). The <b>java.util.logging</b> (JUL), Apache log4j 1.x, Apache Log4j 2, and Python tracing domains each have a default channel which you can’t configure.</p>
<p>A channel owns recording event rules.</p>
<p>List the channels of a given recording session with the <b><a href="/docs/linux/man/1-lttng-list/">lttng-list</a></b>(1) and <b><a href="/docs/linux/man/1-lttng-status/">lttng-status</a></b>(1) commands.</p>
<p>Disable an enabled channel with the <b><a href="/docs/linux/man/1-lttng-disable-channel/">lttng-disable-channel</a></b>(1) command.</p> <h3>Buffering scheme</h3>
<p>The buffering scheme of a channel is:</p>

<p>•The <b>buffer ownership model</b>: specifies whether the system, each Unix user, or each process owns its own ring buffers.</p>

<p>•The <b>buffer allocation policy</b>: specifies whether LTTng tracers allocate ring buffers per channel or per CPU.</p>
<p>The following list shows how LTTng allocates ring buffers based on the values of the <b>--buffer-ownership</b> and <b>--buffer-allocation</b> options of the <b><a href="/docs/linux/man/1-lttng-enable-channel/">lttng-enable-channel</a></b>(1) command. For all examples, assume that Unix user <b>alice</b> created the channel <b>alice-chan</b> and Unix user <b>bob</b> created the channel <b>bob-chan</b>:</p>
<p><b>--buffer-ownership</b>=<b>user</b> and <b>--buffer-allocation</b>=<b>per-cpu</b></p>  <pre>Channel <i>alice-channel</i>
  For the data produced by any process of user <i>alice</i>
    Ring buffer for CPU 0
    Ring buffer for CPU 1
    Ring buffer for CPU 2
    Ring buffer for CPU 3
Channel <i>bob-channel</i>
  For the data produced by any process of user <i>bob</i>
    Ring buffer for CPU 0
    Ring buffer for CPU 1
    Ring buffer for CPU 2
    Ring buffer for CPU 3</pre> <p><b>--buffer-ownership</b>=<b>process</b> and <b>--buffer-allocation</b>=<b>per-cpu</b></p>  <pre>Channel <b>alice-channel</b>
  For the data produced by process <i>my-db</i> of user <i>alice</i>
    Ring buffer for CPU 0
    Ring buffer for CPU 1
    Ring buffer for CPU 2
    Ring buffer for CPU 3
  For the data produced by process <i>my-app</i> of user <i>alice</i>
    Ring buffer for CPU 0
    Ring buffer for CPU 1
    Ring buffer for CPU 2
    Ring buffer for CPU 3
Channel <i>bob-channel</i>
  For the data produced by process <i>my-server</i> of user <i>bob</i>
    Ring buffer for CPU 0
    Ring buffer for CPU 1
    Ring buffer for CPU 2
    Ring buffer for CPU 3</pre> <p><b>--buffer-ownership</b>=<b>system</b> and <b>--buffer-allocation</b>=<b>per-cpu</b></p>  <pre>Channel <i>alice-channel</i>
  For the data of the Linux kernel
    Ring buffer for CPU 0
    Ring buffer for CPU 1
    Ring buffer for CPU 2
    Ring buffer for CPU 3
Channel <i>bob-channel</i>
  For the data of the Linux kernel
    Ring buffer for CPU 0
    Ring buffer for CPU 1
    Ring buffer for CPU 2
    Ring buffer for CPU 3</pre> <p><b>--buffer-ownership</b>=<b>user</b> and <b>--buffer-allocation</b>=<b>per-channel</b></p>  <pre>Channel <i>alice-channel</i>
  For the data produced by any process of user <i>alice</i>
    Single ring buffer for all CPUs
Channel <i>bob-channel</i>
  For the data produced by any process of user <i>bob</i>
    Single ring buffer for all CPUs</pre> <p><b>--buffer-ownership</b>=<b>user</b> and <b>--buffer-allocation</b>=<b>per-channel</b></p>  <pre>Channel <i>alice-channel</i>
  For the data produced by process <i>my-db</i> of user <i>alice</i>
    Single ring buffer for all CPUs
  For the data produced by process <i>my-app</i> of user <i>alice</i>
    Single ring buffer for all CPUs
Channel <i>bob-channel</i>
  For the data produced by process <i>my-server</i> of user <i>bob</i>
    Single ring buffer for all CPUs</pre> <p>The per-process buffer ownership model tends to consume more memory than the per-user option because systems generally have more instrumented processes than Unix users running instrumented processes. However, the per-process model ensures that one process having a high event throughput won’t fill all the shared sub-buffers of the same Unix user, only its own. It also provides complete isolation between processes: one process cannot read or corrupt the trace data of another.</p> <h3>Buffer preallocation policy</h3>
<p>The buffer preallocation policy of a user space channel specifies <i>when</i> LTTng allocates the backing memory for the ring buffers of the channel.</p>
<p>The available buffer preallocation policies are:</p>
<p>Preallocate</p>
<p>LTTng allocates the full backing memory for all ring buffers when you create the channel.</p><p>This policy provides consistent performance but uses more memory upfront. Use this policy to optimize instrumented application startup time.</p> <p>On demand</p>
<p>LTTng allocates backing memory for ring buffers incrementally, as needed during tracing.</p><p>This policy uses less initial memory but may introduce slight performance overhead when allocating new memory during tracing.</p> <p>As of LTTng 2.15.1, the implicit buffer preallocation policy of a Linux kernel channel is always to preallocate backing memory.</p>
<p>Set the buffer preallocation policy of a user space channel with the <b>--buffer-preallocation</b> option of the <b><a href="/docs/linux/man/1-lttng-enable-channel/">lttng-enable-channel</a></b>(1) command.</p> <h3>Memory reclaim</h3>
<p>A channel memory reclaim operation makes it possible to free memory which the eligible sub-buffers of a user space channel use.</p>
<p>The channel memory reclaim operation behaviour depends on the configured event record loss mode (see the “Event record loss mode” section below) of the channel:</p>
<p>Discard mode</p>
<p>Only reclaim sub-buffers that have been both delivered (completed and ready to be consumed) <i>and</i> consumed, since unconsumed data would be lost forever.</p>
<p>Overwrite mode</p>
<p>Reclaim any delivered sub-buffer, since old data will be overwritten anyway: no need to wait for consumption.</p>
<p>There are two ways to reclaim channel memory:</p>
<p>Immediate reclaim</p>
<p>Use the <b><a href="/docs/linux/man/1-lttng-reclaim-memory/">lttng-reclaim-memory</a></b>(1) command.</p>
<p>Automatic reclaim</p>
<p>LTTng may automatically reclaim the memory of a user space channel.</p><p>This is more or less equivalent to automatically running the <b><a href="/docs/linux/man/1-lttng-reclaim-memory/">lttng-reclaim-memory</a></b>(1) command. LTTng automatically evaluates the eligibility of sub-buffers for a memory reclaim operation at regular intervals (every half the configured maximal age, but also at least a period defined at build time) and reclaims sub-buffers of which the age of the <i>closing time</i> have exceeded the age threshold.</p>
<p>Use the <b>--auto-reclaim-memory-older-than</b> option of the <b><a href="/docs/linux/man/1-lttng-enable-channel/">lttng-enable-channel</a></b>(1) command.</p> <p>In both cases, you may specify a sub-buffer <i>age threshold</i>: only sub-buffers of which the age of the <i>closing time</i> is older than the threshold are eligible for a memory reclaim. Moreover, with some age threshold <i>T</i>:</p>
<p>If <i>T</i> &gt; last stream activity age</p>
<p>The sub-buffers of which the age, at the moment of closing them, is greater than <i>T</i> are eligible for a memory reclaim.</p>
<p>If <i>T</i> &lt; last stream activity age</p>
<p>All the sub-buffers are eligible.</p><p>The LTTng tracers flush for the targeted channel so that any open sub-buffer gets closed to become eligible.</p> <h3>Event record loss mode</h3>
<p>When LTTng emits an event, LTTng can record it to a specific, available sub-buffer within the ring buffers of specific channels. When there’s no space left in a sub-buffer, the tracer marks it as consumable and another, available sub-buffer starts receiving the following event records. An LTTng consumer daemon eventually consumes the marked sub-buffer, which returns to the available state.</p>
<p>In an ideal world, sub-buffers are consumed faster than they are filled. In the real world, however, all sub-buffers can be full at some point, leaving no space to record the following events.</p>
<p>By default, LTTng-modules and LTTng-UST are <i>non-blocking</i> tracers: when there’s no available sub-buffer to record an event, it’s acceptable to lose event records when the alternative would be to cause substantial delays in the execution of the instrumented application. LTTng privileges performance over integrity; it aims at perturbing the instrumented application as little as possible in order to make the detection of subtle race conditions and rare interrupt cascades possible.</p>
<p>Since LTTng 2.10, the LTTng user space tracer, LTTng-UST, supports a <i>blocking mode</i>. See the <b>--blocking-timeout</b> of the <b><a href="/docs/linux/man/1-lttng-enable-channel/">lttng-enable-channel</a></b>(1) command to learn how to use the blocking mode.</p>
<p>When it comes to losing event records because there’s no available sub-buffer, or because the blocking timeout of the channel is reached, the <i>event record loss mode</i> of the channel determines what to do. The available event record loss modes are:</p>
<p>Discard mode</p>
<p>Drop the newest event records until a sub-buffer becomes available.</p><p>This is the only available mode when you specify a blocking timeout.</p>
<p>With this mode, LTTng increments a count of lost event records when an event record is lost and saves this count to the trace. A trace reader can use the saved discarded event record count of the trace to decide whether or not to perform some analysis even if trace data is known to be missing.</p> <p>Overwrite mode</p>
<p>Clear the sub-buffer containing the oldest event records and start writing the newest event records there.</p><p>This mode is sometimes called <i>flight recorder mode</i> because it’s similar to a flight recorder &lt;https://en.wikipedia.org/wiki/Flight_recorder&gt;: always keep a fixed amount of the latest data. It’s also similar to the roll mode of an oscilloscope.</p>
<p>Since LTTng 2.8, with this mode, LTTng writes to a given sub-buffer its sequence number within its data stream. With a local, network streaming, or live recording session (see the “Recording session modes” section above), a trace reader can use such sequence numbers to report lost packets. A trace reader can use the saved discarded sub-buffer (packet) count of the trace to decide whether or not to perform some analysis even if trace data is known to be missing.</p>
<p>With this mode, LTTng doesn’t write to the trace the exact number of lost event records in the lost sub-buffers.</p> <p>Which mechanism you should choose depends on your context: prioritize the newest or the oldest event records in the ring buffer?</p>
<p>Beware that, in overwrite mode, the tracer abandons a <i>whole sub-buffer</i> as soon as a there’s no space left for a new event record, whereas in discard mode, the tracer only discards the event record that doesn’t fit.</p>
<p>Set the event record loss mode of a channel with the <b>--discard</b> and <b>--overwrite</b> options of the <b><a href="/docs/linux/man/1-lttng-enable-channel/">lttng-enable-channel</a></b>(1) command.</p>
<p>There are a few ways to decrease your probability of losing event records. The “Sub-buffer size and count” section below shows how to fine-tune the sub-buffer size and count of a channel to virtually stop losing event records, though at the cost of greater memory usage.</p> <h3>Sub-buffer size and count</h3>
<p>A channel has one or more ring buffer for each CPU of the target system.</p>
<p>See the “Buffering scheme” section above to learn how many ring buffers of a given channel are dedicated to each CPU or to the whole channel depending on its buffering scheme.</p>
<p>Set the size of each sub-buffer the ring buffers of a channel contain with the <b>--subbuf-size</b> option of the <b><a href="/docs/linux/man/1-lttng-enable-channel/">lttng-enable-channel</a></b>(1) command.</p>
<p>Set the number of sub-buffers each ring buffer of a channel contains with the <b>--num-subbuf</b> option of the <b><a href="/docs/linux/man/1-lttng-enable-channel/">lttng-enable-channel</a></b>(1) command.</p>
<p>Note that LTTng switching the current sub-buffer of a ring buffer (marking a full one as consumable and switching to an available one for LTTng to record the next events) introduces noticeable CPU overhead. Knowing this, the following list presents a few practical situations along with how to configure the sub-buffer size and count for them:</p>
<p>High event throughput</p>
<p>In general, prefer large sub-buffers to lower the risk of losing event records.</p><p>Having larger sub-buffers also ensures a lower sub-buffer switching frequency (see the “Timers” section below).</p>
<p>The sub-buffer count is only meaningful if you create the channel in overwrite mode (see the “Event record loss mode” section above): in this case, if LTTng overwrites a sub-buffer, then the other sub-buffers are left unaltered.</p> <p>Low event throughput</p>
<p>In general, prefer smaller sub-buffers since the risk of losing event records is low.</p><p>Because LTTng emits events less frequently, the sub-buffer switching frequency should remain low and therefore the overhead of the tracer shouldn’t be a problem.</p> <p>Low memory system</p>
<p>If your target system has a low memory limit, prefer fewer first, then smaller sub-buffers.</p><p>Even if the system is limited in memory, you want to keep the sub-buffers as large as possible to avoid a high sub-buffer switching frequency.</p> <p>Note that LTTng uses CTF &lt;https://diamon.org/ctf/&gt; as its trace format (see the <b>--trace-format</b> option of the <b><a href="/docs/linux/man/1-lttng-create/">lttng-create</a></b>(1) command), which means event record data is very compact. For example, the average LTTng kernel event record weights about 32 bytes. Therefore, a sub-buffer size of 1 MiB is considered large.</p>
<p>The previous scenarios highlight the major trade-off between a few large sub-buffers and more, smaller sub-buffers: sub-buffer switching frequency vs. how many event records are lost in overwrite mode. Assuming a constant event throughput and using the overwrite mode, the two following configurations have the same ring buffer total size:</p>
<p>Two sub-buffers of 4 MiB each</p>
<p>Expect a very low sub-buffer switching frequency, but if LTTng ever needs to overwrite a sub-buffer, half of the event records so far (4 MiB) are definitely lost.</p>
<p>Eight sub-buffers of 1 MiB each</p>
<p>Expect four times the tracer overhead of the configuration above, but if LTTng needs to overwrite a sub-buffer, only the eighth of event records so far (1 MiB) are definitely lost.</p>
<p>In discard mode, the sub-buffer count parameter is pointless: use two sub-buffers and set their size according to your requirements.</p> <h3>Maximum trace file size and count</h3>
<p>By default, trace files can grow as large as needed.</p>
<p>Set the maximum size of each trace file that LTTng writes of a given channel with the <b>--tracefile-size</b> option of the <b><a href="/docs/linux/man/1-lttng-enable-channel/">lttng-enable-channel</a></b>(1) command.</p>
<p>When the size of a trace file reaches the fixed maximum size of the channel, LTTng creates another file to contain the next event records. LTTng appends a file count to each trace file name in this case.</p>
<p>If you set the trace file size attribute when you create a channel, the maximum number of trace files that LTTng creates is <i>unlimited</i> by default. To limit them, use the <b>--tracefile-count</b> option of <b><a href="/docs/linux/man/1-lttng-enable-channel/">lttng-enable-channel</a></b>(1). When the number of trace files reaches the fixed maximum count of the channel, LTTng overwrites the oldest trace file. This mechanism is called <i>trace file rotation</i>.</p>
<p><b>Important</b> <br/>
</p> <p>Even if you don’t limit the trace file count, always assume that LTTng manages all the trace files of the recording session.</p>
<p>In other words, there’s no safe way to know if LTTng still holds a given trace file open with the trace file rotation feature.</p>
<p>The only way to obtain an unmanaged, self-contained LTTng trace before you destroy the recording session is with the recording session rotation feature (see the “Recording session rotation” section above), which is available since LTTng 2.11.</p>
 <h3>Timers</h3>
<p>Each channel can have up to three optional timers:</p>
<p>Switch timer</p>
<p>When this timer expires, a sub-buffer switch happens: for each ring buffer of the channel, LTTng marks the current sub-buffer as consumable and switches to an available one to record the next events.</p><p>A switch timer is useful to ensure that LTTng consumes and commits trace data to trace files or to a distant relay daemon (<b><a href="/docs/linux/man/8-lttng-relayd/">lttng-relayd</a></b>(8)) periodically in case of a low event throughput.</p>
<p>Such a timer is also convenient when you use large sub-buffers (see the “Sub-buffer size and count” section above) to cope with a sporadic high event throughput, even if the throughput is otherwise low.</p>
<p>Set the period of the switch timer of a channel, or disable the timer altogether, with the <b>--switch-timer</b> option of the <b><a href="/docs/linux/man/1-lttng-enable-channel/">lttng-enable-channel</a></b>(1) command.</p> <p>Read timer</p>
<p>When this timer expires, LTTng checks for full, consumable sub-buffers.</p><p>By default, the LTTng tracers use an asynchronous message mechanism to signal a full sub-buffer so that a consumer daemon can consume it.</p>
<p>When such messages must be avoided, for example in real-time applications, use this timer instead.</p>
<p>Set the period of the read timer of a channel, or disable the timer altogether, with the <b>--read-timer</b> option of the <b><a href="/docs/linux/man/1-lttng-enable-channel/">lttng-enable-channel</a></b>(1) command.</p> <p>Monitor timer</p>
<p>When this timer expires, the consumer daemon samples some channel statistics to evaluate the following trigger conditions:</p>
<p>1.The consumed buffer size of a given recording session becomes greater than some value.</p>

<p>2.The buffer usage of a given channel becomes greater than some value.</p>

<p>3.The buffer usage of a given channel becomes less than some value.</p>
<p>If you disable the monitor timer of a channel <i>C</i>:</p>

<p>•The consumed buffer size value of the recording session of <i>C</i> could be wrong for trigger condition type 1: the consumed buffer size of <i>C</i> won’t be part of the grand total.</p>

<p>•The buffer usage trigger conditions (types 2 and 3) for <i>C</i> will never be satisfied.</p>
<p>See the “TRIGGER” section above to learn more about triggers.</p>
<p>Set the period of the monitor timer of a channel, or disable the timer altogether, with the <b>--monitor-timer</b> option of the <b><a href="/docs/linux/man/1-lttng-enable-channel/">lttng-enable-channel</a></b>(1) command.</p> <p>Watchdog timer</p>
<p>When this timer expires, LTTng performs health checks that detect recoverable issues and trigger corrective actions to keep trace recording running smoothly for the channel.</p><p>As of LTTng 2.15.1, the only health check is a sub-buffer stall detection: with a user space channel having a per-user ownership model (see the Buffering scheme section above), an instrumented application writing to a sub-buffer may crash and make said sub-buffer “stalled”, that is, never released and unusable. This can reduce the effective capacity of the channel or even halt the consumption altogether. When the watchdog timer of a channel expires and LTTng detects this condition, it marks the stalled sub-buffer consumable/readable again.</p>
<p>Set the period of the watchdog timer of a channel, or disable the timer altogether, with the <b>--watchdog-timer</b> option of the <b><a href="/docs/linux/man/1-lttng-enable-channel/">lttng-enable-channel</a></b>(1) command.</p> <h2>RECORDING EVENT RULE AND EVENT RECORD</h2>
<p>A <i>recording event rule</i> is a specific type of event rule (see the “INSTRUMENTATION POINT, EVENT RULE, AND EVENT” section above) of which the action is to serialize and record the matched event as an <i>event record</i>.</p>
<p>Set the explicit conditions of a recording event rule when you create it with the <b><a href="/docs/linux/man/1-lttng-enable-event/">lttng-enable-event</a></b>(1) command. A recording event rule also has the following implicit conditions:</p>

<p>•The recording event rule itself is enabled.</p><p>A recording event rule is enabled on creation.</p> 
<p>•The channel to which the recording event rule is attached is enabled.</p><p>A channel is enabled on creation.</p>
<p>See the “CHANNEL AND RING BUFFER” section above.</p> 
<p>•The recording session of the recording event rule is active (started).</p><p>A recording session is inactive (stopped) on creation.</p>
<p>See the “RECORDING SESSION” section above.</p> 
<p>•The process for which LTTng creates an event to match is allowed to record events.</p><p>All processes are allowed to record events on recording session creation.</p>
<p>Use the <b><a href="/docs/linux/man/1-lttng-track/">lttng-track</a></b>(1) and <b><a href="/docs/linux/man/1-lttng-untrack/">lttng-untrack</a></b>(1) commands to select which processes are allowed to record events based on specific process attributes.</p> <p>You always attach a recording event rule to a channel, which belongs to a recording session, when you create it.</p>
<p>When a recording event rule <i>ER</i> matches an event <i>E</i>, LTTng attempts to serialize and record <i>E</i> to one of the available sub-buffers of the channel to which <i>E</i> is attached.</p>
<p>When multiple matching recording event rules are attached to the same channel, LTTng attempts to serialize and record the matched event <i>once</i>. In the following example, the second recording event rule is redundant when both are enabled:</p>
 <pre>$ lttng enable-event --userspace hello:world
$ lttng enable-event --userspace hello:world --loglevel=INFO</pre> <p>List the recording event rules of a specific recording session and/or channel with the <b><a href="/docs/linux/man/1-lttng-list/">lttng-list</a></b>(1) and <b><a href="/docs/linux/man/1-lttng-status/">lttng-status</a></b>(1) commands.</p>
<p>Disable a recording event rule with the <b><a href="/docs/linux/man/1-lttng-disable-event/">lttng-disable-event</a></b>(1) command.</p>
<p>As of LTTng 2.15.1, you cannot remove a recording event rule: it exists as long as its recording session exists.</p> <h2>RESOURCES</h2>
<p>•LTTng project website &lt;https://lttng.org&gt;</p>

<p>•LTTng documentation &lt;https://lttng.org/docs&gt;</p>

<p>•LTTng bug tracker &lt;https://bugs.lttng.org&gt;</p>

<p>•Git repositories &lt;https://git.lttng.org&gt;</p>

<p>•GitHub organization &lt;https://github.com/lttng&gt;</p>

<p>•Continuous integration &lt;https://ci.lttng.org/&gt;</p>

<p>•Mailing list &lt;https://lists.lttng.org/&gt; for support and development: <b>lttng-dev@lists.lttng.org</b></p>

<p>•IRC channel &lt;irc://irc.oftc.net/lttng&gt;: <b>#lttng</b> on <b>irc.oftc.net</b></p>

<p>•Mastodon &lt;https://mastodon.social/@lttng&gt;</p> <h2>COPYRIGHT</h2>
<p>This program is part of the LTTng-tools project.</p>
<p>LTTng-tools is distributed under the GNU General Public License version 2 &lt;http://www.gnu.org/licenses/old-licenses/gpl-2.0.en.html&gt;. See the <b>LICENSE</b> &lt;https://github.com/lttng/lttng-tools/blob/master/LICENSE&gt; file for details.</p> <h2>THANKS</h2>
<p>Special thanks to Michel Dagenais and the DORSAL laboratory &lt;http://www.dorsal.polymtl.ca/&gt; at École Polytechnique de Montréal for the LTTng journey.</p>
<p>Also thanks to the Ericsson teams working on tracing which helped us greatly with detailed bug reports and unusual test cases.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1), <b><a href="/docs/linux/man/8-lttng-relayd/">lttng-relayd</a></b>(8), <b><a href="/docs/linux/man/8-lttng-sessiond/">lttng-sessiond</a></b>(8)</p>
