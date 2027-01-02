---
title: "kbuffer_subbuf_timestamp(3)"
name: "kbuffer_subbuf_timestamp"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kbuffer_subbuf_timestamp/"
description: "kbuffer_timestamp, kbuffer_subbuf_timestamp – Functions that read various data of a kbuffer descriptor"
---

<p>kbuffer_timestamp, kbuffer_subbuf_timestamp – Functions that read various data of a kbuffer descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kbuffer.h&gt;
unsigned long long kbuffer_timestamp(struct kbuffer *kbuf);
unsigned long long kbuffer_subbuf_timestamp(struct kbuffer *kbuf, void *subbuf);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>kbuffer_timestamp()</b> returns the timestamp of the current event of <i>kbuf</i>.</p>
<p>The function <b>kbuffer_subbuf_timestamp()</b> returns the timestamp for the sub-buffer that was loaded in <i>kbuf</i>. This usually is (but not guaranteed to be) the timestamp of the first event on the sub-buffer.</p>
<p>The function <b>kbuffer_start_of_data()</b> returns the offset of where the delta</p> <h2>RETURN VALUE</h2>
<p><b>kbuffer_read_event()</b> returns the event that the <i>kbuf</i> descriptor is currently at, or NULL if the last event was passed (by <b>kbuffer_next_event()</b>).</p>
<p><b>kbuffer_next_event()</b> returns the next event after the current event or NULL if there are no more events.</p>
<p><b>kbuffer_read_at_offset()</b> returns the event at a given <i>offset</i> from the start of the sub-buffer stored in <i>kbuf</i>, or NULL if there exists no event. Note, <i>offset</i> only needs to be an offset that lands on the record, or is at the start of it. It does not need to be exactly at the beginning of the record.</p>
<p><b>kbuffer_missed_events()</b> returns 0 if there were no missed events before loaded sub-buffer. Returns -1 if there were an unknown number of missed events, or if the number of missed events is known, that number will be returned.</p>
<p><b>kbuffer_event_size()</b> returns the size of the data payload of the current event of <i>kbuf</i>.</p>
<p><b>kbuffer_curr_size()</b> returns the size of the entire record of the current event of <i>kbuf</i>. This includes the size of the meta data for that record.</p>
<p><b>kbuf_curr_offset()</b> returns the offset of the current record from the beginning of the <i>kbuf</i> sub-buffer.</p>
<p><b>kbuf_curr_index()</b> returns the index of the current record from the beginning of the <i>kbuf</i> data section.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;unistd.h&gt;
#include &lt;sys/stat.h&gt;
#include &lt;kbuffer.h&gt;
int main (int argc, char **argv)
{
        unsigned long long ts;
        struct kbuffer *kbuf;
        struct stat st;
        char *buf;
        void *event;
        int save_offset = -1;
        int record_size;
        int offset;
        int index;
        int size;
        int ret;
        int fd;
        int i = 0;
        if (argc &lt; 2) {
                printf(&quot;usage: %s raw-subbuffer-page\n&quot;, argv[0]);
                printf(&quot; Try: dd count=1 bs=4096 if=/sys/kernel/tracing/per_cpu/cpu0/trace_pipe_raw of=/tmp/file\n&quot;);
                exit(0);
        }
        if (stat(argv[1], &amp;st) &lt; 0) {
                perror(&quot;stat&quot;);
                exit(-1);
        }
        buf = malloc(st.st_size);
        if (!buf) {
                perror(&quot;Allocating buffer&quot;);
                exit(-1);
        }
        fd = open(argv[1], O_RDONLY);
        if (fd &lt; 0) {
                perror(argv[1]);
                exit(-1);
        }
        ret = read(fd, buf, st.st_size);
        if (ret &lt; 0) {
                perror(&quot;Reading buffer&quot;);
                exit(-1);
        }
        close(fd);
        kbuf = kbuffer_alloc(KBUFFER_ENDIAN_SAME_AS_HOST,
                             KBUFFER_LSIZE_SAME_AS_HOST);
        if (!kbuf) {
                perror(&quot;Creating kbuffer&quot;);
                exit(-1);
        }
        ret = kbuffer_load_subbuffer(kbuf, buf);
        if (ret &lt; 0) {
                perror(&quot;Loading sub bufer&quot;);
                exit(-1);
        }
        if (kbuffer_subbuffer_size(kbuf) &gt; st.st_size) {
                fprintf(stderr, &quot;kbuffer is bigger than raw size %d &gt; %ld\n&quot;,
                        kbuffer_subbuffer_size(kbuf), st.st_size);
                exit(-1);
        }
        ret = kbuffer_missed_events(kbuf);
        if (ret) {
                if (ret &gt; 0)
                        printf(&quot;Missed %d events before this buffer\n&quot;, ret);
                else
                        printf(&quot;Missed unknown number of events before this buffer\n&quot;);
        }
        do {
                event = kbuffer_read_event(kbuf, &amp;ts);
                if (event) {
                        record_size = kbuffer_curr_size(kbuf);
                        offset = kbuffer_curr_offset(kbuf);
                        index = kbuffer_curr_index(kbuf);
                        size = kbuffer_event_size(kbuf);
                        if (i == 20)
                                save_offset = offset;
                        printf(&quot; event %3d ts:%lld\trecord_size:%d size:%d\tindex:%d offset:%d\n&quot;,
                               i++, ts, record_size, size, index, offset);
                        event = kbuffer_next_event(kbuf, NULL);
                }
        } while (event);
        if (!event)
                printf(&quot;Finished sub buffer\n&quot;);
        if (save_offset &gt; 0) {
                event = kbuffer_read_at_offset(kbuf, save_offset, &amp;ts);
                if (!event) {
                        fprintf(stderr, &quot;Funny, can't find event 20 at offset %d\n&quot;, save_offset);
                        exit(-1);
                }
                record_size = kbuffer_curr_size(kbuf);
                offset = kbuffer_curr_offset(kbuf);
                index = kbuffer_curr_index(kbuf);
                size = kbuffer_event_size(kbuf);
                printf(&quot;\n saved event 20 ts:%lld\trecord_size:%d size:%d\tindex:%d offset:%d\n\n&quot;,
                       ts, record_size, size, index, offset);
        }
        kbuffer_free(kbuf);
        return 0;
}</pre> <h2>FILES</h2> <pre><b>event-parse.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltraceevent</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;, author of <b>libtraceevent</b>.</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[2]&gt;</p> <h2>LICENSE</h2>
<p>libtraceevent is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/libs/libtrace/libtraceevent.git/</b></p> <h2>NOTES</h2>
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
