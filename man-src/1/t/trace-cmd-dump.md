---
title: "trace-cmd-dump(1)"
name: "trace-cmd-dump"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trace-cmd-dump/"
description: "trace-cmd-dump – show a meta data from a trace file, created by trace-cmd record"
---

<p>trace-cmd-dump – show a meta data from a trace file, created by trace-cmd record</p> <h2>SYNOPSIS</h2>
<pre><code>trace-cmd dump [OPTIONS] [input-file]</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1) dump command will display the meta data from a trace file created by trace-cmd record.</p> <h2>OPTIONS</h2>
<p><b>-i</b> <i>input-file</i></p>
<p>By default, trace-cmd dump will read the file <i>trace.dat</i>. But the <b>-i</b> option open up the given <i>input-file</i> instead. Note, the input file may also be specified as the last item on the command line.</p>
<p><b>-v</b>, <b>--validate</b></p>
<p>Check if the input file is a valid trace file, created by trace-cmd.</p>
<p><b>--summary</b></p>
<p>Print a meta data summary - initial format and a short description of each file section. This is the default action, if no arguments are specified.</p>
<p><b>--head-page</b></p>
<p>Print the header page information, stored in the file.</p>
<p><b>--head-event</b></p>
<p>Print the event header information, stored in the file.</p>
<p><b>--ftrace-events</b></p>
<p>Print formats of ftrace specific events.</p>
<p><b>--systems</b></p>
<p>Print information of event systems, stored in the file - name and number of events for each system.</p>
<p><b>--events</b></p>
<p>Print formats of all events, stored in the file.</p>
<p><b>--kallsyms</b></p>
<p>Print information of the mapping of function addresses to the function names.</p>
<p><b>--printk</b></p>
<p>Print trace_printk() format strings, stored in the file.</p>
<p><b>--cmd-lines</b></p>
<p>Print mapping a PID to a process name.</p>
<p><b>--options</b></p>
<p>Print all options, stored in the file.</p>
<p><b>--flyrecord</b></p>
<p>Print the offset and the size of tracing data per each CPU.</p>
<p><b>--clock</b></p>
<p>Print the trace clock, used for timestamp of the tracing events, stored in the file.</p>
<p><b>--all</b></p>
<p>Print all meta data from the file.</p>
<p><b>--help</b></p>
<p>Print usage information.</p>
<p><b>--verbose</b>[=<i>level</i>]</p>
<p>Set the log level. Supported log levels are &quot;none&quot;, &quot;critical&quot;, &quot;error&quot;, &quot;warning&quot;, &quot;info&quot;, &quot;debug&quot;, &quot;all&quot; or their identifiers &quot;0&quot;, &quot;1&quot;, &quot;2&quot;, &quot;3&quot;, &quot;4&quot;, &quot;5&quot;, &quot;6&quot;. Setting the log level to specific value enables all logs from that and all previous levels. The level will default to &quot;info&quot; if one is not specified.</p> <pre>Example: enable all critical, error and warning logs</pre>  <pre>trace-cmd report --verbose=warning</pre> <h2>EXAMPLES</h2> <pre># trace-cmd dump --summary -i trace.dat
 Tracing meta data in file trace.dat:
        [Initial format]
                6       [Version]
                0       [Little endian]
                8       [Bytes in a long]
                4096    [Page size, bytes]
        [Header info, 205 bytes]
        [Header event, 205 bytes]
        [Ftrace format, 15 events]
        [Events format, 2 systems]
        [Kallsyms, 7144493 bytes]
        [Trace printk, 2131 bytes]
        [Saved command lines, 117 bytes]
        8 [CPUs with tracing data]
        [12 options]
        [Flyrecord tracing data]</pre>  <pre># trace-cmd dump --flyrecord -i trace.dat
        [Flyrecord tracing data]
                 7176192 0      [offset, size of cpu 0]
                 7176192 0      [offset, size of cpu 1]
                 7176192 0      [offset, size of cpu 2]
                 7176192 4096   [offset, size of cpu 3]
                 7180288 4096   [offset, size of cpu 4]
                 7184384 0      [offset, size of cpu 5]
                 7184384 0      [offset, size of cpu 6]
                 7184384 0      [offset, size of cpu 7]</pre>  <pre># trace-cmd dump --summary --systems -i trace.dat
 Tracing meta data in file trace.dat:
        [Initial format]
                6       [Version]
                0       [Little endian]
                8       [Bytes in a long]
                4096    [Page size, bytes]
        [Header info, 205 bytes]
        [Header event, 205 bytes]
        [Ftrace format, 15 events]
        [Events format, 3 systems]
                sched 23 [system, events]
                irq 5 [system, events]
                kvm 70 [system, events]
        [Kallsyms, 7144493 bytes]
        [Trace printk, 2131 bytes]
        [Saved command lines, 157 bytes]
        8 [CPUs with tracing data]
        [11 options]
        [Flyrecord tracing data]</pre>  <pre># trace-cmd dump --summary --systems -i trace.dat
File trace.dat is a valid trace-cmd file</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1), trace-cmd.dat(1)</p> <h2>AUTHOR</h2>
<p><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;, author of <b>trace-cmd</b>. <b>Tzvetomir Stoyanov</b> &lt;<b>tz.stoyanov@gmail.com</b>[2]&gt;, author of this man page.</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/utils/trace-cmd/trace-cmd.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2010 Red Hat, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
<dl> 
<dt> 2.</dt> 
<dd>tz.stoyanov@gmail.com</dd>
</dl>
<p>mailto:tz.stoyanov@gmail.com</p>
