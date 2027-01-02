---
title: "trace_seq_do_fprintf(3)"
name: "trace_seq_do_fprintf"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trace_seq_do_fprintf/"
description: "trace_seq_do_fprintf – Initialize / destroy a trace sequence."
---

<p>trace_seq_init, trace_seq_destroy, trace_seq_reset, trace_seq_terminate, trace_seq_putc, trace_seq_puts, trace_seq_printf, trace_seq_vprintf, trace_seq_do_fprintf, trace_seq_do_printf – Initialize / destroy a trace sequence.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
#include &lt;trace-seq.h&gt;
void trace_seq_init(struct trace_seq *s);
void trace_seq_destroy(struct trace_seq *s);
void trace_seq_reset(struct trace_seq *s);
void trace_seq_terminate(struct trace_seq *s);
int trace_seq_putc(struct trace_seq *s, unsigned char c);
int trace_seq_puts(struct trace_seq *s, const char *str);
int trace_seq_printf(struct trace_seq *s, const char *fmt, ...);
int trace_seq_vprintf(struct trace_seq *s, const char *fmt, va_list args);
int trace_seq_do_printf(struct trace_seq *s);
int trace_seq_do_fprintf(struct trace_seq *s, FILE *fp);</code></pre><h2>DESCRIPTION</h2>
<p>Trace sequences are used to allow a function to call several other functions to create a string of data to use.</p>
<p>The <b>trace_seq_init()</b> function initializes the trace sequence <i>s</i>.</p>
<p>The <b>trace_seq_destroy()</b> function destroys the trace sequence <i>s</i> and frees all its resources that it had used.</p>
<p>The <b>trace_seq_reset()</b> function re-initializes the trace sequence <i>s</i>. All characters already written in <i>s</i> will be deleted.</p>
<p>The <b>trace_seq_terminate()</b> function terminates the trace sequence <i>s</i>. It puts the null character '\0' at the end of the buffer.</p>
<p>The <b>trace_seq_putc()</b> function puts a single character <i>c</i> in the trace sequence <i>s</i>.</p>
<p>The <b>trace_seq_puts()</b> function puts a NULL terminated string <i>str</i> in the trace sequence <i>s</i>.</p>
<p>The <b>trace_seq_printf()</b> function puts a formated string <i>fmt _with variable arguments _...</i> in the trace sequence <i>s</i>.</p>
<p>The <b>trace_seq_vprintf()</b> function puts a formated string <i>fmt _with list of arguments _args</i> in the trace sequence <i>s</i>.</p>
<p>The <b>trace_seq_do_printf()</b> function prints the buffer of trace sequence <i>s</i> to the standard output stdout.</p>
<p>The <b>trace_seq_do_fprintf()</b> function prints the buffer of trace sequence <i>s</i> to the given file <i>fp</i>.</p> <h2>RETURN VALUE</h2>
<p>Both <b>trace_seq_putc()</b> and <b>trace_seq_puts()</b> functions return the number of characters put in the trace sequence, or 0 in case of an error</p>
<p>Both <b>trace_seq_printf()</b> and <b>trace_seq_vprintf()</b> functions return 0 if the trace oversizes the buffer’s free space, the number of characters printed, or a negative value in case of an error.</p>
<p>Both <b>trace_seq_do_printf()</b> and <b>trace_seq_do_fprintf()</b> functions return the number of printed characters, or -1 in case of an error.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
#include &lt;trace-seq.h&gt;
...
struct trace_seq seq;
trace_seq_init(&amp;seq);
...
void foo_seq_print(struct trace_seq *tseq, char *format, ...)
{
        va_list ap;
        va_start(ap, format);
        if (trace_seq_vprintf(tseq, format, ap) &lt;= 0) {
                /* Failed to print in the trace sequence */
        }
        va_end(ap);
}
trace_seq_reset(&amp;seq);
char *str = &quot; MAN page example&quot;;
if (trace_seq_puts(&amp;seq, str) != strlen(str)) {
        /* Failed to put str in the trace sequence */
}
if (trace_seq_putc(&amp;seq, ':') != 1) {
        /* Failed to put ':' in the trace sequence */
}
if (trace_seq_printf(&amp;seq, &quot; trace sequence: %d&quot;, 1) &lt;= 0) {
        /* Failed to print in the trace sequence */
}
foo_seq_print( &amp;seq, &quot;  %d\n&quot;, 2);
trace_seq_terminate(&amp;seq);
...
if (trace_seq_do_printf(&amp;seq) &lt; 0 ) {
        /* Failed to print the sequence buffer to the standard output */
}
FILE *fp = fopen(&quot;trace.txt&quot;, &quot;w&quot;);
if (trace_seq_do_fprintf(&amp;seq, fp) &lt; 0 ) [
        /* Failed to print the sequence buffer to the trace.txt file */
}
trace_seq_destroy(&amp;seq);
...</pre> <h2>FILES</h2> <pre><b>event-parse.h</b>
        Header file to include in order to have access to the library APIs.
<b>trace-seq.h</b>
        Header file to include in order to have access to trace sequences related APIs.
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
