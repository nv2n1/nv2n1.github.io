---
title: "tracefs_instance_get_subbuf_size(3)"
name: "tracefs_instance_get_subbuf_size"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_instance_get_subbuf_size/"
description: "tracefs_instance_get_subbuf_size, tracefs_instance_set_subbuf_size – Helper functions for working with ring buffer sub buffers."
---

<p>tracefs_instance_get_subbuf_size, tracefs_instance_set_subbuf_size – Helper functions for working with ring buffer sub buffers.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
size_t tracefs_instance_get_subbuf_size(struct tracefs_instance *instance);
int tracefs_instance_set_subbuf_size(struct tracefs_instance *instance, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>Helper functions for working with the sub-buffers of the tracing ring buffer. The tracing ring buffer is broken up into <b>sub-buffers</b>. An event can not be bigger than the data section of the sub-buffer (see <b>tep_get_sub_buffer_data_size</b>(3)). By default, the ring buffer uses the architectures <b>page_size</b> as the default size of the sub-buffer, but this can be limiting if there is a need for large events, for example, the application wants to write large strings into the trace_marker file.</p>
<p>The <b>tracefs_instance_get_subbuf_size()</b> returns the current size in kilobytes fo the ring buffer sub-buffers.</p>
<p>The <b>tracefs_instance_set_subbuf_size()</b> will write the size in kilobytes of what the new sub-buffer size should be. Note, that this is only a hint to what the minimum sub-buffer size should be. It also does not take into account the meta-data that is used by the sub-buffer, so the size written should be no less than 16 bytes more than the maximum event size that will be used. The kernel will likely make the sub-buffer size larger than specified, as it may need to align the size for implementation purposes.</p> <h2>RETURN VALUE</h2>
<p>The <b>tracefs_instance_get_subbuf_size()</b> returns the size of the current sub-buffer for the given <i>instance</i> ring buffer or -1 on error.</p>
<p>The <b>tracefs_instance_set_subbuf_size()</b> will return 0 if it successfully set the <i>instance</i> ring buffer sub-buffer size in kilobytes, or -1 on error.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdlib.h&gt;
#include &lt;tracefs.h&gt;
#include &lt;errno.h&gt;
int main(int argc, char **argv)
{
        struct tep_handle *tep;
        ssize_t save_subsize;
        ssize_t subsize;
        char *trace;
        char buf[3000];
        int meta_size;
        int ret;
        int i;
        tep = tep_alloc();
        ret = tracefs_load_headers(NULL, tep);
        tep_free(tep);
        if (ret &lt; 0) {
                perror(&quot;reading headers&quot;);
                exit(-1);
        }
        meta_size = tep_get_sub_buffer_size(tep) - tep_get_sub_buffer_data_size(tep);
        save_subsize = tracefs_instance_get_subbuf_size(NULL);
        if (save_subsize &lt; 0) {
                printf(&quot;Changing sub-buffer size not available\n&quot;);
                exit(-1);
        }
        subsize = save_subsize * 1024;
        /* Have at least 4 writes fit on a sub-buffer */
        if (subsize - meta_size &lt; sizeof(buf) *4 ) {
                subsize = ((sizeof(buf) * 4 + meta_size) + 1023) / 1024;
                tracefs_instance_set_subbuf_size(NULL, subsize);
        }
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
        printf(&quot;Buffer size was: %zd * 1024\n&quot;,
               tracefs_instance_get_subbuf_size(NULL));
        tracefs_instance_set_subbuf_size(NULL, save_subsize);
}</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracefs</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libtracefs/">libtracefs</a></b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;
<b>Tzvetomir Stoyanov</b> &lt;<b>tz.stoyanov@gmail.com</b>[2]&gt;</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[3]&gt;</p> <h2>LICENSE</h2>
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
<dd>tz.stoyanov@gmail.com</dd>
</dl>
<p>mailto:tz.stoyanov@gmail.com</p>
<dl> 
<dt> 3.</dt> 
<dd>linux-trace-devel@vger.kernel.org</dd>
</dl>
<p>mailto:linux-trace-devel@vger.kernel.org</p>
