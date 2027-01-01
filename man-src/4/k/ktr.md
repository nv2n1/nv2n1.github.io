---
title: "ktr(4)"
name: "ktr"
section: "4"
letter: "k"
url: "/docs/linux/man/4-ktr/"
description: "ktr – kernel tracing facility"
---

<p><code>ktr</code> – kernel tracing facility</p> <h2>SYNOPSIS</h2>
<pre><code>options KTR
options ALQ
options KTR_ALQ
options KTR_COMPILE=(KTR_LOCK|KTR_INTR|KTR_PROC)
options KTR_CPUMASK=0x3
options KTR_ENTRIES=8192
options KTR_MASK=(KTR_INTR|KTR_PROC)
options KTR_VERBOSE</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ktr</code> facility allows kernel events to be logged while the kernel executes so that they can be examined later when debugging. The only mandatory option to enable <code>ktr</code> is “<code>options KTR</code>”.</p>
<p>The <code>KTR_ENTRIES</code> option sets the size of the buffer of events. The size of the buffer in the currently running kernel can be found via the sysctl <var>debug.ktr.entries</var>. By default the buffer contains 1024 entries.</p> <h3>Event Masking</h3>
<p>Event levels can be enabled or disabled to trim excessive and overly verbose logging. First, a mask of events is specified at compile time via the <code>KTR_COMPILE</code> option to limit which events are actually compiled into the kernel. The default value for this option is for all events to be enabled.</p>
<p>Secondly, the actual events logged while the kernel runs can be further masked via the run time event mask. The <code>KTR_MASK</code> option sets the default value of the run time event mask. The runtime event mask can also be set by the loader(8) via the <var>debug.ktr.mask</var> environment variable. It can also be examined and set after booting via the <var>debug.ktr.mask</var> sysctl. By default the run time mask is set to block any tracing. The definitions of the event mask bits can be found in <code>&lt;sys/ktr.h&gt;</code>.</p>
<p>Furthermore, there is a CPU event mask whose default value can be changed via the <code>KTR_CPUMASK</code> option. When two or more parameters to <code>KTR_CPUMASK</code>, are used, it is important they are not separated by whitespace. A CPU must have the bit corresponding to its logical id set in this bitmask for events that occur on it to be logged. This mask can be set by the loader(8) via the <var>debug.ktr.cpumask</var> environment variable. It can also be examined and set after booting via the <var>debug.ktr.cpumask</var> sysctl. By default, only CPUs specified in <code>KTR_CPUMASK</code> will log events. See sys/conf/NOTES for more information.</p> <h3>Verbose Mode</h3>
<p>By default, events are only logged to the internal buffer for examination later, but if the verbose flag is set then they are dumped to the kernel console as well. This flag can also be set from the loader via the <var>debug.ktr.verbose</var> environment variable, or it can be examined and set after booting via the <var>debug.ktr.verbose</var> sysctl. If the flag is set to zero, which is the default, then verbose output is disabled. If the flag is set to one, then the contents of the log message and the CPU number are printed to the kernel console. If the flag is greater than one, then the filename and line number of the event are output to the console in addition to the log message and the CPU number. The <code>KTR_VERBOSE</code> option sets the flag to one.</p> <h3>Examining the Events</h3>
<p>The KTR buffer can be examined from within ddb(4) via the <code>show ktr</code> [<code>/vV</code>] command. This command displays the contents of the trace buffer one page at a time. At the “<code>--more--</code>” prompt, the Enter key displays one more entry and prompts again. The spacebar displays another page of entries. Any other key quits. By default the timestamp, filename, and line number are not displayed with each log entry. If the <code>/v</code> modifier is specified, then they are displayed in addition to the normal output. If the <code>/V</code> modifier is specified, then just the timestamp is displayed in addition to the normal output. Note that the events are displayed in reverse chronological order. That is, the most recent events are displayed first.</p> <h3>Logging ktr to Disk</h3>
<p>The <code>KTR_ALQ</code> option can be used to log <code>ktr</code> entries to disk for post analysis using the ktrdump(8) utility. This option depends on the <code>ALQ</code> option. Due to the potentially high volume of trace messages the trace mask should be selected carefully. This feature is configured through a group of sysctls.</p>
<dl> 
<dt><var>debug.ktr.alq_file</var></dt> 
<dd>displays or sets the file that <code>ktr</code> will log to. By default its value is /tmp/ktr.out. If the file name is changed while <code>ktr</code> is enabled it will not take effect until the next invocation.</dd> 
<dt><var>debug.ktr.alq_enable</var></dt> 
<dd>enables logging of <code>ktr</code> entries to disk if it is set to one. Setting this to 0 will terminate logging to disk and revert to logging to the normal ktr ring buffer. Data is not sent to the ring buffer while logging to disk.</dd> 
<dt><var>debug.ktr.alq_max</var></dt> 
<dd>is the maximum number of entries that will be recorded to disk, or 0 for infinite. This is helpful for limiting the number of particularly high frequency entries that are recorded.</dd> 
<dt><var>debug.ktr.alq_depth</var></dt> 
<dd>determines the number of entries in the write buffer. This is the buffer that holds entries before they are written to disk and defaults to the value of the <code>KTR_ENTRIES</code> option.</dd> 
<dt><var>debug.ktr.alq_failed</var></dt> 
<dd>records the number of times we failed to write an entry due to overflowing the write buffer. This may happen if the frequency of the logged <code>ktr</code> messages outpaces the depth of the queue.</dd> 
<dt><var>debug.ktr.alq_cnt</var></dt> 
<dd>records the number of entries that have currently been written to disk.</dd>
</dl> <h2>SEE ALSO</h2>
<p>ktrdump(8), alq(9), ktr(9)</p> <h2>HISTORY</h2>
<p>The KTR kernel tracing facility first appeared in BSD/OS 3.0 and was imported into FreeBSD 5.0.</p>
