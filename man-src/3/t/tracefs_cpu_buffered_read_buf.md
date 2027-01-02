---
title: "tracefs_cpu_buffered_read_buf(3)"
name: "tracefs_cpu_buffered_read_buf"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_cpu_buffered_read_buf/"
description: "tracefs_cpu_read_buf, tracefs_cpu_buffered_read_buf, tracefs_cpu_flush_buf – Reading trace_pipe_raw data returning a kbuffer"
---

<p>tracefs_cpu_read_buf, tracefs_cpu_buffered_read_buf, tracefs_cpu_flush_buf – Reading trace_pipe_raw data returning a kbuffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
struct kbuffer *tracefs_cpu_read_buf(struct tracefs_cpu *tcpu, bool nonblock);
struct kbuffer *tracefs_cpu_buffered_read_buf(struct tracefs_cpu *tcpu, bool nonblock);
struct kbuffer *tracefs_cpu_flush_buf(struct tracefs_cpu *tcpu);</code></pre><h2>DESCRIPTION</h2>
<p>This set of APIs can be used to read the raw data from the trace_pipe_raw files in the tracefs file system and return a kbuffer structure to read it with.</p>
<p>The <b>tracefs_cpu_read_buf()</b> reads the trace_pipe_raw files associated to <i>tcpu</i> and returns a kbuffer structure that can be used to iterate the events. If <i>nonblock</i> is set, and there’s no data available, it will return immediately. Otherwise depending on how <i>tcpu</i> was opened, it will block. If <i>tcpu</i> was opened with nonblock set, then this <i>nonblock</i> will make no difference.</p>
<p>The <b>tracefs_cpu_buffered_read_buf()</b> is basically the same as <b>tracefs_cpu_read_buf()</b> except that it uses a pipe through splice to buffer reads. This will batch reads keeping the reading from the ring buffer less intrusive to the system, as just reading all the time can cause quite a disturbance. Note, one difference between this and <b>tracefs_cpu_read()</b> is that it will read only in sub buffer pages. If the ring buffer has not filled a page, then it will not return anything, even with <i>nonblock</i> set. Calls to <b>tracefs_cpu_flush_buf()</b> or <b>tracefs_cpu_flush()</b> should be done to read the rest of the file at the end of the trace.</p>
<p>The <b>tracefs_cpu_flush_buf()</b> reads the trace_pipe_raw file associated by the <i>tcpu</i> and puts it into <i>buffer</i>, which must be the size of the sub buffer which is retrieved. This should be called at the end of tracing to get the rest of the data. This call will convert the file descriptor of trace_pipe_raw into non-blocking mode.</p> <h2>RETURN VALUE</h2>
<p>The functions <b>tracefs_cpu_read_buf()</b>, tracefs_cpu_buffered_read_buf()* and <b>tracefs_cpu_flush()</b> returns a kbuffer descriptor that can be iterated over to find the events. Note, this descriptor is part of the tracefs_cpu structure and should not be freed. It will be freed. It returns NULL on error or if nonblock is set and there are no events available. In the case of no events, errno will be set with EAGAIN.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdlib.h&gt;
#include &lt;ctype.h&gt;
#include &lt;tracefs.h&gt;
static void read_page(struct tep_handle *tep, struct kbuffer *kbuf)
{
        static struct trace_seq seq;
        struct tep_record record;
        if (seq.buffer)
                trace_seq_reset(&amp;seq);
        else
                trace_seq_init(&amp;seq);
        while ((record.data = kbuffer_read_event(kbuf, &amp;record.ts))) {
                record.size = kbuffer_event_size(kbuf);
                kbuffer_next_event(kbuf, NULL);
                tep_print_event(tep, &amp;seq, &amp;record,
                                &quot;%s-%d %9d\t%s: %s\n&quot;,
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
        tcpu = tracefs_cpu_open(NULL, cpu, 0);
        if (!tcpu) {
                perror(&quot;Open CPU 0 file&quot;);
                exit(-1);
        }
        while ((kbuf = tracefs_cpu_buffered_read_buf(tcpu, true))) {
                read_page(tep, kbuf);
        }
        kbuf = tracefs_cpu_flush_buf(tcpu);
        if (kbuf)
                read_page(tep, kbuf);
        tracefs_cpu_close(tcpu);
        tep_free(tep);
        return 0;
}</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracefs</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b>tracefs_cpu_open</b>(3) <b>tracefs_cpu_close</b>(3) <b>tracefs_cpu_read</b>(3) <b>tracefs_cpu_buffered_read</b>(3) <b>tracefs_cpu_flush</b>(3) <b><a href="/docs/linux/man/3-libtracefs/">libtracefs</a></b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;</pre> <h2>REPORTING BUGS</h2>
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
