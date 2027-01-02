---
title: "kbuffer_subbuffer_size(3)"
name: "kbuffer_subbuffer_size"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kbuffer_subbuffer_size/"
description: "kbuffer_subbuffer_size – Creating of kbuffer element to parse the Linux kernel tracing ring buffer"
---

<p>kbuffer_alloc, kbuffer_dup, kbuffer_free, kbuffer_load_subbuffer, kbuffer_subbuffer, kbuffer_refresh, kbuffer_subbuffer_size, kbuffer_start_of_data – Creating of kbuffer element to parse the Linux kernel tracing ring buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kbuffer.h&gt;
enum kbuffer_endian {
        KBUFFER_ENDIAN_BIG,
        KBUFFER_ENDIAN_LITTLE,
        KBUFFER_ENDIAN_SAME_AS_HOST,
};
enum kbuffer_long_size {
        KBUFFER_LSIZE_4,
        KBUFFER_LSIZE_8,
        KBUFFER_LSIZE_SAME_AS_HOST,
};
struct kbuffer;
struct tep_handle;
struct kbuffer *kbuffer_alloc(enum kbuffer_long_size size, enum kbuffer_endian endian);
struct kbuffer *kbuffer_dup(struct kbuffer *kbuf);
void kbuffer_free(struct kbuffer *kbuf);
int kbuffer_load_subbuffer(struct kbuffer *kbuf, void *subbuffer);
int kbuffer_subbuffer_size(struct kbuffer *kbuf);
int kbuffer_refresh(struct kbuffer *kbuf);
int kbuffer_start_of_data(struct kbuffer *kbuf);
void *kbuffer_subbuffer(struct kbuffer *_kbuf);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create a <i>kbuffer</i> handle that can be used to parse the raw sub buffers of the Linux kernel tracing ring buffer. The ring buffer is found in the tracefs directory, and can be retrieved by <b>tracefs_instance_get_file(3)</b> at <b>per_cpu/cpuX/trace_pipe_raw</b> where <b>X</b> is replaced by the per CPU number of the specified ring buffer. The ring buffer inside the kernel is split up per CPU, such that the raw ring buffer must be retrieved per CPU as well.</p>
<p>The <b>kbuffer_alloc()</b> will create a descriptor that can be used to manage a sub buffer read by the ring buffer. The <i>size</i> parameter denotes what the word size is for the given buffer (note, this works from reading raw data from machines other than the machine that is calling this function). The <i>endian</i> denotes the endian for the machine.</p>
<p>If <i>endian</i> is set to <i>KBUFFER_ENDIAN_SAME_AS_HOST</i> the endian will be set to the same as the host endianess, which is useful when the application is reading the ring buffer data directly from the same machine it is running on.</p>
<p>If <i>size</i> is set to <i>KBUFFER_LSIZE_SAME_AS_HOST</i>, if the word size is 8, it will set the kbuffer descriptor to long size of 8. But if the size is 4, then it will then perform a <b><a href="/docs/linux/man/2-uname/">uname</a>(2)</b> call, and if the <i>machine</i> field has the string &quot;64&quot; in it, it will be set to 8 byte long size and not 4 byte. This is because the ring buffer long size is dependent on the kernel and not user space.</p>
<p>The <b>kbuffer_dup()</b> function will duplicate an existing kbuffer structure with an allocated new one. It will have all the properties of the passed in <i>kbuf</i>, including pointing to the same subbuffer that was loaded in the <i>kbuf</i>. It must be freed with <b>kbuffer_free()</b>.</p>
<p>The <b>kbuffer_free()</b> function will free the resources created by <b>kbuffer_alloc()</b>.</p>
<p>The <b>kbuffer_load_subbuffer()</b> will take a <i>subbuffer</i> which is a raw data blob from the tracefs <b>trace_pipe_raw</b> file. The Linux tracing ring buffer is broken up into sub buffers. Each sub buffer is as stand alone data segment that has all the information to split out the individual events and time stamps. This sub buffer is what kbuffer uses to walk the events.</p>
<p>The <b>kbuffer_subbuffer_size()</b> returns the location of the end of the last event on the sub-buffer. It does not return the size of the sub-buffer itself.</p>
<p>The <b>kbuffer_refresh()</b> is to be used if more writes were done on the loaded kbuffer where the size of the kbuffer needs to be refreshed to be able to read the new events that were written since the last <b>kbuffer_load_subbuffer()</b> was called on it.</p>
<p>Note, no memory barriers are implemented with this function and any synchronization with the writer is the responsibility of the application.</p>
<p>The <b>kbuffer_start_of_data()</b> function returns the offset of where the actual data load of the sub-buffer begins.</p>
<p>The <b>kbuffer_subbuffer()</b> function returns the pointer to the currently loaded subbuffer. That is, the last subbuffer that was loaded by <b>kbuffer_load_subbuffer()</b>. If no subbuffer was loaded NULL is returned.</p> <h2>RETURN VALUE</h2>
<p><b>kbuffer_alloc()</b> returns an allocated kbuffer descriptor or NULL on error. The returned descriptor must be freed with <b>kbuffer_free()</b></p>
<p><b>kbuffer_load_subbuffer()</b> returns 0 on success and -1 on error.</p>
<p><b>kbuffer_subbuffer_size()</b> returns the index on the subbuffer where the end of the last event is located.</p>
<p><b>kbuffer_start_of_data()</b> returns the offset of where the data begins on the sub-buffer loaded in <i>kbuf</i>.</p>
<p><b>kbuffer_subbuffer()</b> returns the last loaded subbuffer to <i>kbuf</i> that was loaded by <b>kbuffer_load_subbuffer()</b> or NULL if none was loaded.</p>
<p><b>kbuffer_refresh()</b> returns 0 on success and -1 if <i>kbuf</i> is NULL or it does not have a subbuffer loaded via <b>kbuffer_load_subbuffer()</b>.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdio.h&gt;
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
        printf(&quot;Kbuffer data starts at %d\n&quot;, kbuffer_start_of_data(kbuf));
        do {
                event = kbuffer_read_event(kbuf, &amp;ts);
                if (event) {
                        printf(&quot; event %3d ts:%lld\n&quot;, i++, ts);
                        event = kbuffer_next_event(kbuf, NULL);
                }
        } while (event);
        if (!event)
                printf(&quot;Finished sub buffer\n&quot;);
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
