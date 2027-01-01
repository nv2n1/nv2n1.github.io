---
title: "trace-cmd.dat.v6(5)"
name: "trace-cmd-dat-v6"
section: "5"
letter: "t"
url: "/docs/linux/man/5-trace-cmd-dat-v6/"
description: "trace-cmd.dat.v6 – trace-cmd version 6 file format"
---

<p>trace-cmd.dat.v6 – trace-cmd version 6 file format</p> <h2>SYNOPSIS</h2>
<pre><code>trace-cmd.dat ignore</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1) utility produces a &quot;trace.dat&quot; file. The file may also be named anything depending if the user specifies a different output name, but it must have a certain binary format. The file is used by trace-cmd to save kernel traces into it and be able to extract the trace from it at a later point (see <b><a href="/docs/linux/man/1-trace-cmd-report/">trace-cmd-report</a>(1)</b>).</p> <h2>INITIAL FORMAT</h2> <pre>The first three bytes contain the magic value:</pre>  <pre>0x17 0x08  0x44</pre>  <pre>The next 7 bytes contain the characters:</pre>  <pre>&quot;tracing&quot;</pre>  <pre>The next set of characters contain a null '\0' terminated string
that contains the version of the file:</pre>  <pre>&quot;6\0&quot;</pre>  <pre>The next 1 byte contains the flags for the file endianess:</pre>  <pre>0 = little endian
1 = big endian</pre>  <pre>The next byte contains the number of bytes per &quot;long&quot; value:</pre>  <pre>4 - 32-bit long values
8 - 64-bit long values</pre>  <pre>Note: This is the long size of the target's userspace. Not the
kernel space size.</pre>  <pre>[ Now all numbers are written in file defined endianess. ]</pre>  <pre>The next 4 bytes are a 32-bit word that defines what the traced
host machine page size was.</pre> <h2>HEADER INFO FORMAT</h2> <pre>Directly after the initial format comes information about the
trace headers recorded from the target box.</pre>  <pre>The next 12 bytes contain the string:</pre>  <pre>&quot;header_page\0&quot;</pre>  <pre>The next 8 bytes are a 64-bit word containing the size of the
page header information stored next.</pre>  <pre>The next set of data is of the size read from the previous 8 bytes,
and contains the data retrieved from debugfs/tracing/events/header_page.</pre>  <pre>Note: The size of the second field \fBcommit\fR contains the target
kernel long size. For example:</pre>  <pre>field: local_t commit;        offset:8;       \fBsize:8;\fR   signed:1;</pre>  <pre>shows the kernel has a 64-bit long.</pre>  <pre>The next 13 bytes contain the string:</pre>  <pre>&quot;header_event\0&quot;</pre>  <pre>The next 8 bytes are a 64-bit word containing the size of the
event header information stored next.</pre>  <pre>The next set of data is of the size read from the previous 8 bytes
and contains the data retrieved from debugfs/tracing/events/header_event.</pre>  <pre>This data allows the trace-cmd tool to know if the ring buffer format
of the kernel made any changes.</pre> <h2>FTRACE EVENT FORMATS</h2> <pre>Directly after the header information comes the information about
the Ftrace specific events. These are the events used by the Ftrace plugins
and are not enabled by the event tracing.</pre>  <pre>The next 4 bytes contain a 32-bit word of the number of Ftrace event
format files that are stored in the file.</pre>  <pre>For the number of times defined by the previous 4 bytes is the
following:</pre>  <pre>8 bytes for the size of the Ftrace event format file.</pre>  <pre>The Ftrace event format file copied from the target machine:
debugfs/tracing/events/ftrace/&lt;event&gt;/format</pre> <h2>EVENT FORMATS</h2> <pre>Directly after the Ftrace formats comes the information about
the event layout.</pre>  <pre>The next 4 bytes are a 32-bit word containing the number of
event systems that are stored in the file. These are the
directories in debugfs/tracing/events excluding the \fBftrace\fR
directory.</pre>  <pre>For the number of times defined by the previous 4 bytes is the
following:</pre>  <pre>A null-terminated string containing the system name.</pre>  <pre>4 bytes containing a 32-bit word containing the number
of events within the system.</pre>  <pre>For the number of times defined in the previous 4 bytes is the
following:</pre>  <pre>8 bytes for the size of the event format file.</pre>  <pre>The event format file copied from the target machine:
debugfs/tracing/events/&lt;system&gt;/&lt;event&gt;/format</pre> <h2>KALLSYMS INFORMATION</h2> <pre>Directly after the event formats comes the information of the mapping
of function addresses to the function names.</pre>  <pre>The next 4 bytes are a 32-bit word containing the size of the
data holding the function mappings.</pre>  <pre>The next set of data is of the size defined by the previous 4 bytes
and contains the information from the target machine's file:
/proc/kallsyms</pre> <h2>TRACE_PRINTK INFORMATION</h2> <pre>If a developer used trace_printk() within the kernel, it may
store the format string outside the ring buffer.
This information can be found in:
debugfs/tracing/printk_formats</pre>  <pre>The next 4 bytes are a 32-bit word containing the size of the
data holding the printk formats.</pre>  <pre>The next set of data is of the size defined by the previous 4 bytes
and contains the information from debugfs/tracing/printk_formats.</pre> <h2>PROCESS INFORMATION</h2> <pre>Directly after the trace_printk formats comes the information mapping
a PID to a process name.</pre>  <pre>The next 8 bytes contain a 64-bit word that holds the size of the
data mapping the PID to a process name.</pre>  <pre>The next set of data is of the size defined by the previous 8 bytes
and contains the information from debugfs/tracing/saved_cmdlines.</pre> <h2>REST OF TRACE-CMD HEADER</h2> <pre>Directly after the process information comes the last bit of the
trace.dat file header.</pre>  <pre>The next 4 bytes are a 32-bit word defining the number of CPUs that
were discovered on the target machine (and has matching trace data
for it).</pre>  <pre>The next 10 bytes are one of the following:</pre>  <pre>&quot;options  \0&quot;</pre>  <pre>&quot;latency  \0&quot;</pre>  <pre>&quot;flyrecord\0&quot;</pre>  <pre>If it is &quot;options  \0&quot; then:</pre>  <pre>The next 2 bytes are a 16-bit word defining the current option.
If the the value is zero then there are no more options.</pre>  <pre>Otherwise, the next 4 bytes contain a 32-bit word containing the
option size. If the reader does not know how to handle the option
it can simply skip it. Currently there are no options defined,
but this is here to extend the data.</pre>  <pre>The next option will be directly after the previous option, and
the options ends with a zero in the option type field.</pre>  <pre>The next 10 bytes after the options are one of the following:</pre>  <pre>&quot;latency  \0&quot;</pre>  <pre>&quot;flyrecord\0&quot;</pre>  <pre>which would follow the same as if options were not present.</pre>  <pre>If the value is &quot;latency  \0&quot;, then the rest of the file is
simply ASCII text that was taken from the target's:
debugfs/tracing/trace</pre>  <pre>If the value is &quot;flyrecord\0&quot;, the following is present:</pre>  <pre>For the number of CPUs that were read earlier, the
following is present:</pre>  <pre>8 bytes that are a 64-bit word containing the offset into the file
that holds the data for the CPU.</pre>  <pre>8 bytes that are a 64-bit word containing the size of the CPU
data at that offset.</pre> <h2>CPU DATA</h2> <pre>The CPU data is located in the part of the file that is specified
in the end of the header. Padding is placed between the header and
the CPU data, placing the CPU data at a page aligned (target page) position
in the file.</pre>  <pre>This data is copied directly from the Ftrace ring buffer and is of the
same format as the ring buffer specified by the event header files
loaded in the header format file.</pre>  <pre>The trace-cmd tool will try to \fBmmap(2)\fR the data page by page with the
target's page size if possible. If it fails to mmap, it will just read the
data instead.</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1), <a href="/docs/linux/man/1-trace-cmd-record/">trace-cmd-record</a>(1), <a href="/docs/linux/man/1-trace-cmd-report/">trace-cmd-report</a>(1), <a href="/docs/linux/man/1-trace-cmd-start/">trace-cmd-start</a>(1), <a href="/docs/linux/man/1-trace-cmd-stop/">trace-cmd-stop</a>(1), <a href="/docs/linux/man/1-trace-cmd-extract/">trace-cmd-extract</a>(1), <a href="/docs/linux/man/1-trace-cmd-reset/">trace-cmd-reset</a>(1), <a href="/docs/linux/man/1-trace-cmd-split/">trace-cmd-split</a>(1), <a href="/docs/linux/man/1-trace-cmd-list/">trace-cmd-list</a>(1), <a href="/docs/linux/man/1-trace-cmd-listen/">trace-cmd-listen</a>(1), <a href="/docs/linux/man/5-trace-cmd-dat/">trace-cmd.dat</a>(5)</p> <h2>AUTHOR</h2>
<p>Written by Steven Rostedt, &lt;<b>rostedt@goodmis.org</b>[1]&gt;</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/utils/trace-cmd/trace-cmd.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2010 Red Hat, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
