---
title: "tep_print_event(3)"
name: "tep_print_event"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_print_event/"
description: "tep_print_event – Writes event information into a trace sequence."
---

<p>tep_print_event – Writes event information into a trace sequence.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
#include &lt;trace-seq.h&gt;
void tep_print_event(struct tep_handle *tep, struct trace_seq*s, struct tep_record *record, const char *fmt, ...)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tep_print_event()</b> function parses the event information of the given <i>record</i> and writes it into the trace sequence <i>s</i>, according to the format string <i>fmt</i>. The desired information is specified after the format string. The <i>fmt</i> is printf-like format string, following arguments are supported:</p>
 <pre>        TEP_PRINT_PID, &quot;%d&quot;  - PID of the event.
        TEP_PRINT_CPU, &quot;%d&quot;  - Event CPU.
        TEP_PRINT_COMM, &quot;%s&quot; - Event command string.
        TEP_PRINT_NAME, &quot;%s&quot; - Event name.
        TEP_PRINT_LATENCY, &quot;%s&quot; - Latency of the event. It prints 4 or more
                        fields - interrupt state, scheduling state,
                        current context, and preemption count.
                        Field 1 is the interrupt enabled state:
                                d : Interrupts are disabled
                                . : Interrupts are enabled
                                X : The architecture does not support this
                                    information
                        Field 2 is the &quot;need resched&quot; state.
                                N : The task is set to call the scheduler when
                                    possible, as another higher priority task
                                    may need to be scheduled in.
                                . : The task is not set to call the scheduler.
                        Field 3 is the context state.
                                . : Normal context
                                s : Soft interrupt context
                                h : Hard interrupt context
                                H : Hard interrupt context which triggered
                                    during soft interrupt context.
                                z : NMI context
                                Z : NMI context which triggered during hard
                                    interrupt context
                        Field 4 is the preemption count.
                                . : The preempt count is zero.
                        On preemptible kernels (where the task can be scheduled
                        out in arbitrary locations while in kernel context), the
                        preempt count, when non zero, will prevent the kernel
                        from scheduling out the current task. The preempt count
                        number is displayed when it is not zero.
                        Depending on the kernel, it may show other fields
                        (lock depth, or migration disabled, which are unique to
                        specialized kernels).
        TEP_PRINT_TIME, %d - event time stamp. A divisor and precision can be
                        specified as part of this format string:
                        &quot;%precision.divisord&quot;. Example:
                        &quot;%3.1000d&quot; - divide the time by 1000 and print the first
                        3 digits before the dot. Thus, the time stamp
                        &quot;123456000&quot; will be printed as &quot;123.456&quot;
        TEP_PRINT_INFO, &quot;%s&quot; - event information.
        TEP_PRINT_INFO_RAW, &quot;%s&quot; - event information, in raw format.</pre> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
#include &lt;trace-seq.h&gt;
...
struct trace_seq seq;
trace_seq_init(&amp;seq);
struct tep_handle *tep = tep_alloc();
...
void print_my_event(struct tep_record *record)
{
        trace_seq_reset(&amp;seq);
        tep_print_event(tep, s, record, &quot;%16s-%-5d [%03d] %s %6.1000d %s %s&quot;,
                        TEP_PRINT_COMM, TEP_PRINT_PID, TEP_PRINT_CPU,
                        TEP_PRINT_LATENCY, TEP_PRINT_TIME, TEP_PRINT_NAME,
                        TEP_PRINT_INFO);
}
...</pre> <h2>FILES</h2> <pre><b>event-parse.h</b>
        Header file to include in order to have access to the library APIs.
<b>trace-seq.h</b>
        Header file to include in order to have access to trace sequences related APIs.
        Trace sequences are used to allow a function to call several other functions
        to create a string of data to use.
<b>-ltraceevent</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;, author of <b>libtraceevent</b>.
<b>Tzvetomir Stoyanov</b> &lt;<b>tz.stoyanov@gmail.com</b>[2]&gt;, author of this man page.</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[3]&gt;</p> <h2>LICENSE</h2>
<p>libtraceevent is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/libs/libtrace/libtraceevent.git/</b></p> <h2>NOTES</h2>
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
<dl> 
<dt> 3.</dt> 
<dd>linux-trace-devel@vger.kernel.org</dd>
</dl>
<p>mailto:linux-trace-devel@vger.kernel.org</p>
