---
title: "tracefs_snapshot_clear(3)"
name: "tracefs_snapshot_clear"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_snapshot_clear/"
description: "tracefs_snapshot_snap, tracefs_snapshot_clear, tracefs_snapshot_free – API to create, clear and read snapshots"
---

<p>tracefs_snapshot_snap, tracefs_snapshot_clear, tracefs_snapshot_free – API to create, clear and read snapshots</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
int tracefs_snapshot_snap(struct tracefs_instance *instance);
int tracefs_snapshot_clear(struct tracefs_instance *instance);
int tracefs_snapshot_free(struct tracefs_instance *instance);</code></pre><h2>DESCRIPTION</h2>
<p>The Linux kernel tracing provides a &quot;snapshot&quot; feature. The kernel has two ring buffers. One that is written to by the tracing system and another one that is the &quot;snapshot&quot; buffer. When a snapshot happens, the two buffers are swapped, and the current snapshot buffer becomes the one being written to, and the buffer that was being written to becomes the saved snapshot.</p>
<p>Note, the snapshot buffer is allocated the first time it is taken, so it is best to take a snapshot at the start before one is needed so that it is allocated and a snapshot is ready, then the snapshot will happen immediately.</p>
<p>The <b>tracefs_snapshot_snap()</b> will allocate (if not already allocated) the snapshot buffer and then take a &quot;snapshot&quot; (swap the main buffer that’s being written to with the allocated snapshot buffer). It will do this to the given <i>instance</i> buffer or the top instance if <i>instance</i> is NULL.</p>
<p>The <b>tracefs_snapshot_clear()</b> will erase the content of the snapshot buffer for the given <i>instance</i> or the top level instance if <i>instance</i> is NULL.</p>
<p>The <b>tracefs_snapshot_free()</b> will free the allocated snapshot for the given <i>instance</i> or the top level instance if <i>instance</i> is NULL. That is, if another call to <b>tracefs_snapshot_snap()</b> is done after this, then it will need to allocate the snapshot buffer again before it can take a snapshot. This function should be used to free up the kernel memory used by hte snapshot buffer when no longer in use.</p> <h2>RETURN VALUE</h2>
<p>The <b>tracefs_snapshot_snap()</b>, <b>tracefs_snapshot_clear()</b> and the <b>tracefs_snapshot_free()</b> all return 0 on success and -1 on failure.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdlib.h&gt;
#include &lt;stdio.h&gt;
#include &lt;tracefs.h&gt;
static int callback(struct tep_event *event, struct tep_record *record, int cpu, void *data)
{
        static struct trace_seq seq;
        struct tep_handle *tep = event-&gt;tep;
        if (!seq.buffer)
                trace_seq_init(&amp;seq);
        trace_seq_reset(&amp;seq);
        tep_print_event(tep, &amp;seq, record, &quot;[%03d] %s-%d %6.1000d\t%s: %s\n&quot;,
                                TEP_PRINT_CPU,
                                TEP_PRINT_COMM,
                                TEP_PRINT_PID,
                                TEP_PRINT_TIME,
                                TEP_PRINT_NAME,
                                TEP_PRINT_INFO);
        trace_seq_do_printf(&amp;seq);
        return 0;
}
int main (int argc, char **argv)
{
        struct tracefs_instance *instance;
        struct tep_handle *tep;
        char *line = NULL;
        size_t len = 0;
        int ret;
        instance = tracefs_instance_create(&quot;my_snapshots&quot;);
        if (!instance) {
                perror(&quot;creating instance&quot;);
                exit(-1);
        }
        tep = tracefs_local_events(NULL);
        if (!tep) {
                perror(&quot;reading event formats&quot;);
                goto out;
        }
        /* Make sure the snapshot buffer is allocated */
        ret = tracefs_snapshot_snap(instance);
        if (ret &lt; 0)
                goto out;
        ret = tracefs_event_enable(instance, &quot;sched&quot;, NULL);
        if (ret &lt; 0) {
                perror(&quot;enabling event&quot;);
                goto out;
        }
        for (;;) {
                printf(&quot;Hit enter without text to take snapshot!\n&quot;);
                printf(&quot;Enter any text to display the snapshot\n&quot;);
                printf(&quot;Enter 'quit' to exit\n&quot;);
                getline(&amp;line, &amp;len, stdin);
                ret = tracefs_snapshot_snap(instance);
                if (ret &lt; 0) {
                        perror(&quot;taking snapshot&quot;);
                        goto out;
                }
                if (!line)
                        break;
                if (strlen(line) &lt; 2)
                        continue;
                if (strncmp(line, &quot;quit&quot;, 4) == 0)
                        break;
                tracefs_iterate_snapshot_events(tep, instance, NULL, 0, callback, NULL);
        }
        free(line);
        tracefs_instance_clear(instance);
 out:
        tracefs_snapshot_free(instance);
        tracefs_event_disable(instance, &quot;sched&quot;, NULL);
        tracefs_instance_destroy(instance);
        tracefs_instance_free(instance);
        exit(0);
}</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracefs</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b>tracefs_iterate_snapshot_events</b>(3) <b><a href="/docs/linux/man/3-libtracefs/">libtracefs</a></b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[2]&gt;</p> <h2>LICENSE</h2>
<p>libtracefs is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/libs/libtrace/libtracefs.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2023 Google, LLC. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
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
