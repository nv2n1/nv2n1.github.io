---
title: "tep_data_preempt_count(3)"
name: "tep_data_preempt_count"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_data_preempt_count/"
description: "tep_data_type, tep_data_pid, tep_data_preempt_count, tep_data_flags – Extract common fields from a record."
---

<p>tep_data_type, tep_data_pid, tep_data_preempt_count, tep_data_flags – Extract common fields from a record.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
enum trace_flag_type {
        TRACE_FLAG_IRQS_OFF,
        TRACE_FLAG_IRQS_NOSUPPORT,
        TRACE_FLAG_NEED_RESCHED,
        TRACE_FLAG_HARDIRQ,
        TRACE_FLAG_SOFTIRQ,
};
int tep_data_type(struct tep_handle *tep, struct tep_record *rec);
int tep_data_pid(struct tep_handle *tep, struct tep_record *rec);
int tep_data_preempt_count(struct tep_handle *tep, struct tep_record *rec);
int tep_data_flags(struct tep_handle *tep, struct tep_record *rec);</code></pre><h2>DESCRIPTION</h2>
<p>This set of functions can be used to extract common fields from a record.</p>
<p>The <b>tep_data_type()</b> function gets the event id from the record <i>rec</i>. It reads the &quot;common_type&quot; field. The <i>tep</i> argument is the trace event parser context.</p>
<p>The <b>tep_data_pid()</b> function gets the process id from the record <i>rec</i>. It reads the &quot;common_pid&quot; field. The <i>tep</i> argument is the trace event parser context.</p>
<p>The <b>tep_data_preempt_count()</b> function gets the preemption count from the record <i>rec</i>. It reads the &quot;common_preempt_count&quot; field. The <i>tep</i> argument is the trace event parser context.</p>
<p>The <b>tep_data_flags()</b> function gets the latency flags from the record <i>rec</i>. It reads the &quot;common_flags&quot; field. The <i>tep</i> argument is the trace event parser context. Supported latency flags are:</p>
 <pre>        <i>TRACE_FLAG_IRQS_OFF</i>,          Interrupts are disabled.
        <i>TRACE_FLAG_IRQS_NOSUPPORT</i>,    Reading IRQ flag is not supported by the architecture.
        <i>TRACE_FLAG_NEED_RESCHED</i>,      Task needs rescheduling.
        <i>TRACE_FLAG_HARDIRQ</i>,           Hard IRQ is running.
        <i>TRACE_FLAG_SOFTIRQ</i>,           Soft IRQ is running.</pre> <h2>RETURN VALUE</h2>
<p>The <b>tep_data_type()</b> function returns an integer, representing the event id.</p>
<p>The <b>tep_data_pid()</b> function returns an integer, representing the process id</p>
<p>The <b>tep_data_preempt_count()</b> function returns an integer, representing the preemption count.</p>
<p>The <b>tep_data_flags()</b> function returns an integer, representing the latency flags. Look at the <i>trace_flag_type</i> enum for supported flags.</p>
<p>All these functions in case of an error return a negative integer.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
void process_record(struct tep_record *record)
{
        int data;
        data = tep_data_type(tep, record);
        if (data &gt;= 0) {
                /* Got the ID of the event */
        }
        data = tep_data_pid(tep, record);
        if (data &gt;= 0) {
                /* Got the process ID */
        }
        data = tep_data_preempt_count(tep, record);
        if (data &gt;= 0) {
                /* Got the preemption count */
        }
        data = tep_data_flags(tep, record);
        if (data &gt;= 0) {
                /* Got the latency flags */
        }
}
...</pre> <h2>FILES</h2> <pre><b>event-parse.h</b>
        Header file to include in order to have access to the library APIs.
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
