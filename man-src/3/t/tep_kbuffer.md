---
title: "tep_kbuffer(3)"
name: "tep_kbuffer"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_kbuffer/"
description: "tep_alloc, tep_free, tep_ref, tep_unref, tep_get_ref, tep_kbuffer – Create, destroy, manage references of trace event parser context."
---

<p>tep_alloc, tep_free, tep_ref, tep_unref, tep_get_ref, tep_kbuffer – Create, destroy, manage references of trace event parser context.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
struct tep_handle *tep_alloc(void);
void tep_free(struct tep_handle *tep);
void tep_ref(struct tep_handle *tep);
void tep_unref(struct tep_handle *tep);
int tep_get_ref(struct tep_handle *tep);
struct kbuffer *tep_kbuffer(struct tep_handle *tep);</code></pre><h2>DESCRIPTION</h2>
<p>These are the main functions to create and destroy tep_handle - the main structure, representing the trace event parser context. This context is used as the input parameter of most library APIs.</p>
<p>The <b>tep_alloc()</b> function allocates and initializes the tep context.</p>
<p>The <b>tep_free()</b> function will decrement the reference of the <i>tep</i> handler. When there is no more references, then it will free the handler, as well as clean up all its resources that it had used. The argument <i>tep</i> is the pointer to the trace event parser context.</p>
<p>The <b>tep_ref()</b> function adds a reference to the <i>tep</i> handler.</p>
<p>The <b>tep_unref()</b> function removes a reference from the <i>tep</i> handler. When the last reference is removed, the <i>tep</i> is destroyed, and all resources that it had used are cleaned up.</p>
<p>The <b>tep_ref_get()</b> functions gets the current references of the <i>tep</i> handler.</p>
<p>The <b>tep_kbuffer()</b> function allocates a kbuffer descriptor that can be used to parse raw data that is represented by the <i>tep</i> handle descriptor. It must be freed with <b>kbuf_free(3)</b>.</p> <h2>RETURN VALUE</h2>
<p><b>tep_alloc()</b> returns a pointer to a newly created tep_handle structure. NULL is returned in case there is not enough free memory to allocate it.</p>
<p><b>tep_ref_get()</b> returns the current references of <i>tep</i>. If <i>tep</i> is NULL, 0 is returned.</p>
<p><b>tep_kbuffer()</b> returns a kbuffer descriptor that can parse the raw data that represents the tep handle. Must be freed with <b>kbuf_free(3)</b>.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
int ref = tep_get_ref(tep);
tep_ref(tep);
if ( (ref+1) != tep_get_ref(tep)) {
        /* Something wrong happened, the counter is not incremented by 1 */
}
tep_unref(tep);
...
tep_free(tep);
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
