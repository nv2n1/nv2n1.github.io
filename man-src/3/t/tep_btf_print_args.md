---
title: "tep_btf_print_args(3)"
name: "tep_btf_print_args"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_btf_print_args/"
description: "tep_load_btf, tep_btf_print_args – Load BTF file and use it to pretty print function arguments."
---

<p>tep_load_btf, tep_btf_print_args – Load BTF file and use it to pretty print function arguments.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
int tep_load_btf(struct tep_handle *tep, void *raw_data, size_t data_size);
int tep_btf_print_args(struct tep_handle *tep, struct trace_seq *s, void *args,
                       int nmem, int size, const char *func);</code></pre><h2>DESCRIPTION</h2>
<p>If the Linux kernel has BTF configured, then a binary file will exist in the path of <b>/sys/kernel/btf/vmlinux</b>. If this file is read into memory and passed to <b>tep_load_btf()</b> function, then it will be used to parse the arguments of a given function, if that function data is found within the BTF file.</p>
<p>The <b>tep_load_btf()</b> takes the <i>tep</i> handle and will load the <i>raw_data</i> into it. The <i>data_size</i> should be set to the size of the content in <i>raw_data</i>.</p>
<p>The <b>tep_btf_print_args()</b> takes a <i>tep</i> handle, a trace_seq <i>s</i> pointer (that was initialized by <b>trace_seq_init(3)</b>), an <i>args</i> array that holds either 4 byte or 8 byte values, the <i>nmem</i> that is the number of values in the <i>args</i> parameter, a <i>size</i> that is either 4 or 8 to denote the size of each value in <i>args</i>, and a <i>func</i> string that is the name of the function to find the BTF information to use for parsing. If BTF is not loaded or the <i>func</i> name is not found it will just print a hex value of all the <i>args</i> into the <i>s</i> descriptor.</p> <h2>RETURN VALUE</h2>
<p><b>tep_load_btf()</b> function returns 0 on success. It returns -1 on failure and the <i>raw_data</i> will need to be freed by the caller.</p>
<p><b>tep_btf_print_args()</b> returns 0 on success and -1 on failure, which happens if the <i>size</i> is not valid or the BTF file that was loaded is corrupted.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;sys/stat.h&gt;
#include &lt;sys/mman.h&gt;
#include &lt;event-parse.h&gt;
int print_args(const char *func, unsigned long *args, int nr)
{
        struct tep_handle *tep = tep_alloc();
        struct trace_seq s;
        struct stat st;
        void *buf;
        int fd;
        int ret;
        if (!tep)
                return -1;
        fd = open(&quot;/sys/kernel/btf/vmlinux&quot;, O_RDONLY);
        if (fd &lt; 0)
                return -1;
        if (fstat(fd, &amp;st) &lt; 0) {
                close(fd);
                return -1;
        }
        buf = mmap(NULL, st.st_size, PROT_READ, MAP_PRIVATE, fd, 0);
        if (buf == MAP_FAILED) {
                close(fd);
                return -1;
        }
        ret = tep_load_btf(tep, buf, st.st_size);
        munmap(buf, st.st_size);
        close(fd);
        if (ret &lt; 0)
                return -1;
        trace_seq_init(&amp;s);
        trace_seq_printf(&amp;s, &quot;%s(&quot;, func);
        tep_btf_print_args(tep, &amp;s, args, nr, sizeof(long), func);
        trace_seq_puts(&amp;s, &quot;)\n&quot;);
        trace_seq_do_printf(&amp;s);
        tep_free(tep);
        return 0;
}
int main(int argc, char **argv)
{
        unsigned long args[] = {0x7ffe7d33f3d0, 0, 0, 0, 0, 0};
        print_args(&quot;getname_flags&quot;, args, 6);
        return 0;
}
...
The above may output:
  getname_flags(filename=0x7ffe7d33f3d0, flags=0)
If BTF is loaded and the function was found, or it may show:
  getname_flags(7ffe7d33f3d0, 0, 0, 0, 0, 0)
If it was not.
...</pre> <h2>FILES</h2> <pre><b>event-parse.h</b>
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
