---
title: "tep_btf_list_args(3)"
name: "tep_btf_list_args"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_btf_list_args/"
description: "tep_btf_list_args – Show the arguments of a function from BTF"
---

<p>tep_btf_list_args – Show the arguments of a function from BTF</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
int tep_btf_list_args(struct tep_handle *tep, struct trace_seq *s, const char *func);</code></pre><h2>DESCRIPTION</h2>
<p>If the Linux kernel has BTF configured, then a binary file will exist in the path of <b>/sys/kernel/btf/vmlinux</b>. If this file is read into memory and passed to <b>tep_load_btf()</b> function, then it can be used to read the arguments of a given function, if that function data is found within the BTF file.</p>
<p>The <b>tep_btf_print_args()</b> takes a <i>tep</i> handle, a trace_seq <i>s</i> pointer (that was initialized by <b>trace_seq_init(3)</b>), and a <i>func</i> string that is the name of the function to find the BTF information to use to print the function’s prototype. If BTF is not loaded or the <i>func</i> name is not found it will return a negative.</p> <h2>RETURN VALUE</h2>
<p><b>tep_btf_list_args()</b> returns the number of arguments read on success and -1 on failure (for example, if the function is not found).</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdlib.h&gt;
#include &lt;stdio.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;event-parse.h&gt;
#include &lt;sys/stat.h&gt;
#include &lt;unistd.h&gt;
#define BTF_FILE &quot;/sys/kernel/btf/vmlinux&quot;
int main(int argc, char **argv)
{
        struct tep_handle *tep;
        struct trace_seq s;
        struct stat st;
        char *buf;
        int fd, r, z;
        if (argc &lt; 2)
                exit(-1);
        if (stat(BTF_FILE, &amp;st) &lt; 0) {
                perror(BTF_FILE);
                exit(-1);
        }
        buf = malloc(st.st_size);
        if (!buf)
                exit(-1);
        fd = open(BTF_FILE, O_RDONLY);
        if (fd &lt; 0) {
                perror(BTF_FILE);
                exit(-1);
        }
        for (z = 0; z &lt; st.st_size; ) {
                r = read(fd, buf + z, st.st_size - z);
                if (r &lt;= 0)
                        break;
                z += r;
        }
        close(fd);
        tep = tep_alloc();
        if (!tep)
                exit(-1);
        tep_load_btf(tep, buf, z);
        free(buf);
        trace_seq_init(&amp;s);
        tep_btf_list_args(tep, &amp;s, argv[1]);
        printf(&quot;%s(&quot;, argv[1]);
        trace_seq_do_printf(&amp;s);
        printf(&quot;)\n&quot;);
        exit(0);
}</pre> <h2>FILES</h2> <pre><b>event-parse.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltraceevent</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b>tep_btf_load</b>(3), <b>tep_btf_print_args</b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;, author of <b>libtraceevent</b>.</pre> <h2>REPORTING BUGS</h2>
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
