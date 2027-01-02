---
title: "tracefs_mapped_is_supported(3)"
name: "tracefs_mapped_is_supported"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_mapped_is_supported/"
description: "tracefs_cpu_open_mapped, tracefs_cpu_is_mapped, tracefs_mapped_is_supported, tracefs_cpu_map, tracefs_cpu_unmap – Memory mapping of the ring buffer"
---

<p>tracefs_cpu_open_mapped, tracefs_cpu_is_mapped, tracefs_mapped_is_supported, tracefs_cpu_map, tracefs_cpu_unmap – Memory mapping of the ring buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
bool tracefs_cpu_is_mapped(struct tracefs_cpu *tcpu);
bool tracefs_mapped_is_supported(void);
int tracefs_cpu_map(struct tracefs_cpu *tcpu);
void tracefs_cpu_unmap(struct tracefs_cpu *tcpu);
struct tracefs_cpu *tracefs_cpu_open_mapped(struct tracefs_instance *instance,
                                            int cpu, bool nonblock);</code></pre><h2>DESCRIPTION</h2>
<p>If the trace_pipe_raw supports memory mapping, this is usually a more efficient method to stream data from the kernel ring buffer than by reading it, as it does not require copying the memory that is being read.</p>
<p>If memory mapping is supported by the kernel and the application asks to use the memory mapping via either <b>tracefs_cpu_map()</b> or by <b>tracefs_cpu_open_mapped()</b> then the functions <b>tracefs_cpu_read</b>(3) and <b>tracefs_cpu_read_buf</b>(3) will use the mapping directly instead of calling the read system call.</p>
<p>Note, mapping will cause <b>tracefs_cpu_buffered_read</b>(3) and <b>tracefs_cpu_buffered_read_buf</b>(3) to act just like <b>tracefs_cpu_read</b>(3) and <b>tracefs_cpu_read_buf</b>(3) respectively as it doesn’t make sense to use a splice pipe when mapped. The kernel will do a copy for splice reads on mapping, and then another copy in the function when it can avoid the copying if the ring buffer is memory mapped.</p>
<p>If the <i>tcpu</i> is memory mapped it will also force <b>tracefs_cpu_write</b>(3) and <b>tracefs_cpu_pipe</b>(3) to copy from the mapping instead of using splice. Thus care must be used when determining to map the ring buffer or not, and why it does not get mapped by default.</p>
<p>The <b>tracefs_cpu_is_mapped()</b> function will return true if <i>tcpu</i> currently has its ring buffer memory mapped and false otherwise. This does not return whether or not that the kernel supports memory mapping, but that can usually be determined by calling <b>tracefs_cpu_map()</b>.</p>
<p>The <b>tracefs_mapped_is_supported()</b> returns true if the ring buffer can be memory mapped.</p>
<p>The <b>tracefs_cpu_map()</b> function will attempt to map the ring buffer associated to <i>tcpu</i> if it is not already mapped.</p>
<p>The <b>tracefs_cpu_unmap()</b> function will unmap the ring buffer associated to <i>tcpu</i> if it is mapped.</p>
<p>The <b>tracefs_cpu_open_mapped()</b> is equivalent to calling <b>tracefs_cpu_open</b>(3) followed by <b>tracefs_cpu_map()</b> on the returned <i>tcpu</i> of <b>tracefs_cpu_open</b>(3). Note, this will still succeed if the mapping fails, in which case it acts the same as <b>tracefs_cpu_open</b>(3). If knowing if the mapping succeed or not, <b>tracefs_cpu_is_mapped()</b> should be called on the return <i>tcpu</i>.</p> <h2>RETURN VALUE</h2>
<p><b>tracefs_cpu_is_mapped()</b> returns true if the given <i>tcpu</i> has its ring buffer memory mapped or false otherwise.</p>
<p><b>tracefs_mapped_is_supported()</b> returns true if the tracing ring buffer can be memory mapped or false if it cannot be or an error occurred.</p>
<p><b>tracefs_cpu_map()</b> returns 0 on success and -1 on error in mapping. If 0 is returned then <b>tracefs_cpu_is_mapped()</b> will return true afterward, or false if the mapping failed.</p>
<p><b>tracefs_cpu_open_mapped()</b> returns an allocated tracefs_cpu on success of creation regardless if it succeed in mapping the ring buffer or not. It returns NULL for the same reasons <b>tracefs_cpu_open</b>(3) returns NULL. If success of mapping is to be known, then calling <b>tracefs_cpu_is_mapped()</b> afterward is required.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdlib.h&gt;
#include &lt;ctype.h&gt;
#include &lt;tracefs.h&gt;
static void read_subbuf(struct tep_handle *tep, struct kbuffer *kbuf)
{
        static struct trace_seq seq;
        struct tep_record record;
        int missed_events;
        if (seq.buffer)
                trace_seq_reset(&amp;seq);
        else
                trace_seq_init(&amp;seq);
        while ((record.data = kbuffer_read_event(kbuf, &amp;record.ts))) {
                record.size = kbuffer_event_size(kbuf);
                missed_events = kbuffer_missed_events(kbuf);
                if (missed_events) {
                        printf(&quot;[MISSED EVENTS&quot;);
                        if (missed_events &gt; 0)
                                printf(&quot;: %d]\n&quot;, missed_events);
                        else
                                printf(&quot;]\n&quot;);
                }
                kbuffer_next_event(kbuf, NULL);
                tep_print_event(tep, &amp;seq, &amp;record,
                                &quot;%s-%d %6.1000d\t%s: %s\n&quot;,
                                TEP_PRINT_COMM,
                                TEP_PRINT_PID,
                                TEP_PRINT_TIME,
                                TEP_PRINT_NAME,
                                TEP_PRINT_INFO);
                trace_seq_do_printf(&amp;seq);
                trace_seq_reset(&amp;seq);
        }
}
int main (int argc, char **argv)
{
        struct tracefs_cpu *tcpu;
        struct tep_handle *tep;
        struct kbuffer *kbuf;
        bool mapped;
        int cpu;
        if (argc &lt; 2 || !isdigit(argv[1][0])) {
                printf(&quot;usage: %s cpu\n\n&quot;, argv[0]);
                exit(-1);
        }
        cpu = atoi(argv[1]);
        tep = tracefs_local_events(NULL);
        if (!tep) {
                perror(&quot;Reading trace event formats&quot;);
                exit(-1);
        }
        tcpu = tracefs_cpu_open_mapped(NULL, cpu, 0);
        if (!tcpu) {
                perror(&quot;Open CPU 0 file&quot;);
                exit(-1);
        }
        /*
         * If this kernel supports mapping, use normal read,
         * otherwise use the piped buffer read, although if
         * the mapping succeeded, tracefs_cpu_buffered_read_buf()
         * acts the same as tracefs_cpu_read_buf(). But this is just
         * an example on how to use tracefs_cpu_is_mapped().
         */
        mapped = tracefs_cpu_is_mapped(tcpu);
        if (!mapped)
                printf(&quot;Was not able to map, falling back to buffered read\n&quot;);
        while ((kbuf = mapped ? tracefs_cpu_read_buf(tcpu, true) :
                        tracefs_cpu_buffered_read_buf(tcpu, true))) {
                read_subbuf(tep, kbuf);
        }
        kbuf = tracefs_cpu_flush_buf(tcpu);
        if (kbuf)
                read_subbuf(tep, kbuf);
        tracefs_cpu_close(tcpu);
        tep_free(tep);
        return 0;
}</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracefs</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b>tracefs_cpu_open</b>(3), <b>tracefs_cpu_read</b>(3), <b>tracefs_cpu_read_buf</b>(3), <b>tracefs_cpu_buffered_read</b>(3), <b>tracefs_cpu_buffered_read_buf</b>(3), <b><a href="/docs/linux/man/3-libtracefs/">libtracefs</a></b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[2]&gt;</p> <h2>LICENSE</h2>
<p>libtracefs is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/libs/libtrace/libtracefs.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2022 Google, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
<dl> 
<dt> 2.</dt> 
<dd>linux-trace-devel@vger.kernel.org</dd>
</dl>
<p>mailto:linux-trace-devel@vger.kernel.org</p>
