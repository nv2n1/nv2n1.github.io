---
title: "tep_find_function_address(3)"
name: "tep_find_function_address"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_find_function_address/"
description: "tep_find_function, tep_find_function_address, tep_find_function_info – Find function name / start address."
---

<p>tep_find_function, tep_find_function_address, tep_find_function_info – Find function name / start address.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
const char *tep_find_function(struct tep_handle *tep, unsigned long long addr);
unsigned long long tep_find_function_address(struct tep_handle *tep, unsigned long long addr);
int tep_find_function_info(struct tep_handle *tep, unsigned long long addr, const char **name,
                           unsigned long long *start, unsigned long *size);</code></pre><h2>DESCRIPTION</h2>
<p>These functions can be used to find function name and start address, by given address. The given address does not have to be exact, it will select the function that would contain it.</p>
<p>The <b>tep_find_function()</b> function returns the function name, which contains the given address <i>addr</i>. The <i>tep</i> argument is the trace event parser context.</p>
<p>The <b>tep_find_function_address()</b> function returns the function start address, by given address <i>addr</i>. The <i>addr</i> does not have to be exact, it will select the function that would contain it. The <i>tep</i> argument is the trace event parser context.</p>
<p>The <b>tep_find_function_info()</b> function retrieves the <i>name</i>, starting address (<i>start</i>), and the function text <i>size</i> of the function at <i>address</i>, if it is found. Note, if the <i>tep</i> handle has a function resolver (used by perf), then <i>size</i> is set to zero.</p> <h2>RETURN VALUE</h2>
<p>The <b>tep_find_function()</b> function returns the function name, or NULL in case it cannot be found.</p>
<p>The <b>tep_find_function_address()</b> function returns the function start address, or 0 in case it cannot be found.</p>
<p>The <b>tep_find_function_info()</b> function returns 1 if a function is found for the given address, or 0 if it is not.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
void show_function_name(unsigned long long addr)
{
        const char *fname = tep_find_function(tep, addr);
        if (fname)
                printf(&quot;Found function %s at 0x%0llx\n&quot;, fname, addr);
        else
                printf(&quot;No function found at 0x%0llx\n&quot;, addr);
}
void show_function_start_addr(unsigned long long addr)
{
        const char *fname = tep_find_function(tep, addr);
        unsigned long long fstart;
        if (!fname) {
                printf(&quot;No function found at 0x%0llx\n&quot;, addr);
                return;
        }
        fstart = tep_find_function_address(tep, addr);
        printf(&quot;Function %s at 0x%llx starts at 0x%0llx\n&quot;,
               fname, addr, fstart);
}
void show_function_info(unsigned long long addr)
{
        const char *fname;
        unsigned long long fstart;
        unsigned long size;
        ret = tep_find_function_info(tep, addr, &amp;fname, &amp;fstart, &amp;size);
        if (!ret) {
                printf(&quot;No function found at 0x%0lx\n&quot;, addr);
                return;
        }
        printf(&quot;Function %s at 0x%lx starts at 0x%0lx and is %ld in size\n&quot;,
               fname, addr, fstart, size);
}
...</pre> <h2>FILES</h2> <pre><b>event-parse.h</b>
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
