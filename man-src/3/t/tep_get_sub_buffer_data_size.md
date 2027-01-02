---
title: "tep_get_sub_buffer_data_size(3)"
name: "tep_get_sub_buffer_data_size"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_get_sub_buffer_data_size/"
description: "tep_get_page_size, tep_set_page_size, tep_get_sub_buffer_data_size, tep_get_sub_buffer_size – Get / set the size of a memory page on the machine, where the trace is generated"
---

<p>tep_get_page_size, tep_set_page_size, tep_get_sub_buffer_data_size, tep_get_sub_buffer_size – Get / set the size of a memory page on the machine, where the trace is generated</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
int tep_get_page_size(struct tep_handle *tep);
void tep_set_page_size(struct tep_handle *tep, int page_size);
int tep_get_sub_buffer_size(struct tep_handle *tep);
int tep_get_sub_buffer_data_size(struct tep_handle *tep);
int tep_get_sub_buffer_commit_offset(struct tep_handle *tep);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tep_get_page_size()</b> function returns the size of a memory page on the machine, where the trace is generated. The <i>tep</i> argument is trace event parser context.</p>
<p>The <b>tep_set_page_size()</b> function stores in the <i>tep</i> context the size of a memory page on the machine, where the trace is generated. The <i>tep</i> argument is trace event parser context. The <i>page_size</i> argument is the size of a memory page, in bytes.</p>
<p>The <b>tep_get_sub_buffer_size()</b> returns the size of each &quot;sub buffer&quot; of the ring buffer. The Linux kernel ring buffer is broken up into sections called sub buffers. This returns the size of those buffers.</p>
<p>The <b>tep_get_sub_buffer_data_size()</b> returns the size of just the data portion of the sub buffers.</p>
<p>The <b>tep_get_sub_buffer_commit_offset()</b> returns the offset on the sub buffer that holds the committed portion of data. This number contains the index from the data portion of the sub buffer that is the end of the last element on the sub buffer.</p> <h2>RETURN VALUE</h2>
<p>The <b>tep_get_page_size()</b> function returns size of the memory page, in bytes.</p>
<p>The <b>tep_get_sub_buffer_size()</b> function returns the number of bytes each sub buffer is made up of.</p>
<p>The <b>tep_get_sub_buffer_commit_offset()</b> function returns the location on the sub buffer that contains the index of the last element.</p> <h2>EXAMPLE</h2> <pre>#include &lt;unistd.h&gt;
#include &lt;event-parse.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
        int page_size = getpagesize();
        tep_set_page_size(tep, page_size);
        printf(&quot;The page size for this machine is %d\n&quot;, tep_get_page_size(tep));</pre> <h2>FILES</h2> <pre><b>event-parse.h</b>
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
