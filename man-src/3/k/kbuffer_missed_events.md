---
title: "kbuffer_missed_events(3)"
name: "kbuffer_missed_events"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kbuffer_missed_events/"
description: "kbuffer_read_event, kbuffer_next_event, kbuffer_missed_events, kbuffer_event_size, kbuffer_curr_size, kbuffer_curr_offset, kbuffer_curr_index, kbuffer_read_buffer – Functions to read through the kbuffer sub buffer."
---

<p>kbuffer_read_event, kbuffer_next_event, kbuffer_missed_events, kbuffer_event_size, kbuffer_curr_size, kbuffer_curr_offset, kbuffer_curr_index, kbuffer_read_buffer – Functions to read through the kbuffer sub buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kbuffer.h&gt;
void *kbuffer_read_event(struct kbuffer *kbuf, unsigned long long *ts);
void *kbuffer_next_event(struct kbuffer *kbuf, unsigned long long *ts);
void *kbuffer_read_at_offset(struct kbuffer *kbuf, int offset, unsigned long long *ts);
int kbuffer_missed_events(struct kbuffer *kbuf);
int kbuffer_event_size(struct kbuffer *kbuf);
int kbuffer_curr_size(struct kbuffer *kbuf);
int kbuffer_curr_offset(struct kbuffer *kbuf);
int kbuffer_curr_index(struct kbuffer *kbuf);
int kbuffer_read_buffer(struct kbuffer *kbuf, void *buffer, int len);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>kbuffer_read_event()</b> reads the next event in the <i>kbuf</i> descriptor and if <i>ts</i> is non NULL, will place its timestamp into it. This does not modify the <i>kbuf</i> descriptor, and calling this function mulitple times will return the same result.</p>
<p>The function <b>kbuffer_next_event()</b> will return the next event in the <i>kbuf</i> descriptor. It will also set the <i>ts</i> to the timestamp of the returned event. NULL is returned if there are no more events and <i>ts</i> will be undefined. Note, if this is called directly after a <b>kbuffer_load_subbuffer()</b> then it will likely give an unexpected result, as it will return the second event and not the first event. Usually this function is only used to move to the next event and to know if there’s any more events to read, and <b>kbuffer_read_event()</b> is always called first.</p>
<p>The function <b>kbuffer_read_at_offset()</b> returns the event located at a given <i>offset</i> from the beginning of the sub-buffer. This offset can be retrieved by <b>kbuffer_curr_offset()</b>. If <i>ts</i> points to an unsigned long long, then it will be set to the event at the given offset’s timestamp.</p>
<p>If the sub-buffer had missed events before it, then <b>kbuffer_missed_events()</b> will return the non zero. If it returns -1, that means there were missed events, but the exact number of missed events is unknown. If it returns a positive number, then the number of missed events is the return value.</p>
<p>The <b>kbuffer_event_size()</b> function returns the size of the data portion of the current event (the one that would be returned by <b>kbuffer_read_event()</b>.</p>
<p>The <b>kbuffer_curr_size()</b> function returns the entire record size of the current event (the one that would be returned by <b>kbuffer_read_event()</b>. The difference here is that the return value includes the size of the event record meta data that is not part of what is returned by <b>kbuffer_read_event()</b>.</p>
<p>The <b>kbuffer_curr_offset()</b> function returns the offset from the beginning of the sub-buffer of where the current event’s meta data for the record begins. The first event will not be at offset zero. This offset can be used to retrieve the event with <b>kbuffer_read_at_offset()</b>.</p>
<p>The <b>kbuffer_curr_index()</b> function returns the index from the beginning of the data portion of the sub-buffer where the current evnet’s meta data is located. The first event will likely be zero, but may not be if there’s a timestamp attached to it.</p>
<p>The <b>kbuffer_read_buffer()</b> function will fill the given <i>buffer</i> from the <i>kbuf</i> the same way the kernel would do a read system call. That is, if the length <i>len</i> is less than the sub buffer size, or the kbuffer current index is non-zero, it will start copying from the <i>kbuf</i> current event and create <i>buffer</i> as a new sub buffer (with a timestamp and commit header) with that event that was found and including all events after that can fit within <i>len</i>. The <i>len</i> must include the size of the sub buffer header as well as the events to include. That is, <i>len</i> is the allocate size of <i>buffer</i> that can be filled. The return from this function is the index of the end of the last event that was added. If there are no more events then zero is returned, and if the buffer can not copy any events because <i>len</i> was too small, then -1 is returned.</p> <h2>RETURN VALUE</h2>
<p><b>kbuffer_read_event()</b> returns the event that the <i>kbuf</i> descriptor is currently at, or NULL if the last event was passed (by <b>kbuffer_next_event()</b>).</p>
<p><b>kbuffer_next_event()</b> returns the next event after the current event or NULL if there are no more events.</p>
<p><b>kbuffer_read_at_offset()</b> returns the event at a given <i>offset</i> from the start of the sub-buffer stored in <i>kbuf</i>, or NULL if there exists no event. Note, <i>offset</i> only needs to be an offset that lands on the record, or is at the start of it. It does not need to be exactly at the beginning of the record.</p>
<p><b>kbuffer_missed_events()</b> returns 0 if there were no missed events before loaded sub-buffer. Returns -1 if there were an unknown number of missed events, or if the number of missed events is known, that number will be returned.</p>
<p><b>kbuffer_event_size()</b> returns the size of the data payload of the current event of <i>kbuf</i>.</p>
<p><b>kbuffer_curr_size()</b> returns the size of the entire record of the current event of <i>kbuf</i>. This includes the size of the meta data for that record.</p>
<p><b>kbuf_curr_offset()</b> returns the offset of the current record from the beginning of the <i>kbuf</i> sub-buffer.</p>
<p><b>kbuf_curr_index()</b> returns the index of the current record from the beginning of the <i>kbuf</i> data section.</p>
<p><b>kbuf_read_buffer()</b> returns the index of the end of the last event that was filled in <i>buffer</i>. If there are no more events to copy from <i>start</i> then 0 is returned. If <i>len</i> is not big enough to hold any events, then -1 is returned.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdio.h&gt;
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
