---
title: "tracefs_buffer_stat_event_timestamp(3)"
name: "tracefs_buffer_stat_event_timestamp"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_buffer_stat_event_timestamp/"
description: "tracefs_buffer_stat_event_timestamp – Handling tracing buffer stats"
---

<p>tracefs_instance_get_stat, tracefs_instance_put_stat, tracefs_buffer_stat_entries, tracefs_buffer_stat_overrun, tracefs_buffer_stat_commit_overrun, tracefs_buffer_stat_bytes, tracefs_buffer_stat_event_timestamp, tracefs_buffer_stat_timestamp, tracefs_buffer_stat_dropped_events, tracefs_buffer_stat_read_events - Handling tracing buffer stats</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
struct tracefs_buffer_stat *tracefs_instance_get_stat(struct tracefs_instance *instance, int cpu);
void tracefs_instance_put_stat(struct tracefs_buffer_stat *tstat);
ssize_t tracefs_buffer_stat_entries(struct tracefs_buffer_stat *tstat);
ssize_t tracefs_buffer_stat_overrun(struct tracefs_buffer_stat *tstat);
ssize_t tracefs_buffer_stat_commit_overrun(struct tracefs_buffer_stat *tstat);
ssize_t tracefs_buffer_stat_bytes(struct tracefs_buffer_stat *tstat);
long long tracefs_buffer_stat_event_timestamp(struct tracefs_buffer_stat *tstat);
long long tracefs_buffer_stat_timestamp(struct tracefs_buffer_stat *tstat);
ssize_t tracefs_buffer_stat_dropped_events(struct tracefs_buffer_stat *tstat);
ssize_t tracefs_buffer_stat_read_events(struct tracefs_buffer_stat *tstat);</code></pre><h2>DESCRIPTION</h2>
<p>This set of functions read and parse the tracefs/per_cpu/cpuX/stats file. These files hold the statistics of the per CPU ring buffer, such as how many events are in the ring buffer, how many have been read and so on.</p>
<p>The <b>tracefs_instance_get_stat()</b> function will read and parse a given statistics file for a given <i>instance</i> and <i>cpu</i>. As the ring buffer is split into per_cpu buffers, the information is only associated to the given <i>cpu</i>. The returned tracefs_buffer_stat pointer can be used with the other <b>tracefs_buffer_stat</b> functions and must be freed with <b>tracefs_instance_put_stat()</b>.</p>
<p>The <b>tracefs_instance_put_stat()</b> will free the resources allocated for the given <i>stat</i> that was created by <b>tracefs_instance_get_stat()</b>.</p>
<p>The <b>tracefs_buffer_stat_entries()</b> returns the number of events that are currently in the ring buffer associated with <i>tstat</i>.</p>
<p>The <b>tracefs_buffer_stat_overrun()</b> returns the number of events that were lost by the ring buffer writer overrunning the reader.</p>
<p>The <b>tracefs_buffer_stat_commit_overrun()</b> returns the number of events that were lost because the ring buffer was too small and an interrupt interrupted a lower context event being recorded and it added more events than the ring buffer could hold. Note this is not a common occurrence and when it happens it means that something was not set up properly.</p>
<p>The <b>tracefs_buffer_stat_bytes()</b> returns the number of bytes that the current events take up. Note, it includes the meta data for the events, but does not include the meta data for the sub-buffers.</p>
<p>The <b>tracefs_buffer_stat_event_timestamp()</b> returns the timestamp of the last event in the ring buffer.</p>
<p>The <b>tracefs_buffer_stat_timestamp()</b> returns the current timestamp of the ring buffer. Note, it is only read when <b>tracefs_instance_get_stat()</b> is called. It will have the timestamp of the ring buffer when that function was called.</p>
<p>The <b>tracefs_buffer_stat_dropped_events()</b> returns the number of events that were dropped if overwrite mode is disabled. It will show the events that were lost because the writer caught up to the reader and could not write any more events.</p>
<p>The <b>tracefs_buffer_stat_read_events()</b> returns the number of events that were consumed by a reader.</p> <h2>RETURN VALUE</h2>
<p>The <b>tracefs_instance_get_stat()</b> returns a tracefs_buffer_stat structure that can be used to retrieve the statistics via the other functions. It must be freed with <b>tracefs_instance_put_stat()</b>.</p>
<p>The other functions that return different values from the tracefs_buffer_stat structure all return the value, or -1 if the value was not found.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
#include &lt;tracefs.h&gt;
int main(int argc, char **argv)
{
        char *trace;
        char buf[1000];
        int ret;
        int i;
        for (i = 0; i &lt; sizeof(buf) - 1; i++) {
                buf[i] = '0' + i % 10;
        }
        buf[i] = '\0';
        tracefs_instance_clear(NULL);
        for (i = 0; i &lt; 4; i++) {
                ret = tracefs_printf(NULL, &quot;%s\n&quot;, buf);
                if (ret &lt; 0)
                        perror(&quot;write&quot;);
        }
        trace = tracefs_instance_file_read(NULL, &quot;trace&quot;, NULL);
        printf(&quot;%s\n&quot;, trace);
        free(trace);
        for (i = 0; i &lt; sysconf(_SC_NPROCESSORS_CONF); i++) {
                struct tracefs_buffer_stat *tstat;
                ssize_t entries, eread;
                tstat = tracefs_instance_get_stat(NULL, i);
                if (!tstat)
                        continue;
                entries = tracefs_buffer_stat_entries(tstat);
                eread = tracefs_buffer_stat_read_events(tstat);
                if (!entries &amp;&amp; !eread) {
                        tracefs_instance_put_stat(tstat);
                        continue;
                }
                printf(&quot;CPU: %d\n&quot;, i);;
                printf(&quot;\tentries: %zd\n&quot;, entries);
                printf(&quot;\toverrun: %zd\n&quot;, tracefs_buffer_stat_overrun(tstat));
                printf(&quot;\tcommit_overrun: %zd\n&quot;, tracefs_buffer_stat_commit_overrun(tstat));
                printf(&quot;\tbytes: %zd\n&quot;, tracefs_buffer_stat_bytes(tstat));
                printf(&quot;\tevent_timestamp: %lld\n&quot;, tracefs_buffer_stat_event_timestamp(tstat));
                printf(&quot;\ttimestamp: %lld\n&quot;, tracefs_buffer_stat_timestamp(tstat));
                printf(&quot;\tdropped_events: %zd\n&quot;, tracefs_buffer_stat_dropped_events(tstat));
                printf(&quot;\tread_events: %zd\n&quot;, eread);
                tracefs_instance_put_stat(tstat);
        }
}</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracefs</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libtracefs/">libtracefs</a></b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[2]&gt;</p> <h2>LICENSE</h2>
<p>libtracefs is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/libs/libtrace/libtracefs.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2020 VMware, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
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
