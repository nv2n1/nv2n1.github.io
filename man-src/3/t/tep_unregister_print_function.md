---
title: "tep_unregister_print_function(3)"
name: "tep_unregister_print_function"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_unregister_print_function/"
description: "tep_register_print_function, tep_unregister_print_function – Registers / Unregisters a helper function."
---

<p>tep_register_print_function, tep_unregister_print_function – Registers / Unregisters a helper function.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
enum tep_func_arg_type {
        TEP_FUNC_ARG_VOID,
        TEP_FUNC_ARG_INT,
        TEP_FUNC_ARG_LONG,
        TEP_FUNC_ARG_STRING,
        TEP_FUNC_ARG_PTR,
        TEP_FUNC_ARG_MAX_TYPES
};
typedef unsigned long long (*tep_func_handler)(struct trace_seq *s, unsigned long long *args);
int tep_register_print_function(struct tep_handle *tep, tep_func_handler func, enum tep_func_arg_type ret_type, char *name, ...);
int tep_unregister_print_function(struct tep_handle *tep, tep_func_handler func, char *name);</code></pre><h2>DESCRIPTION</h2>
<p>Some events may have helper functions in the print format arguments. This allows a plugin to dynamically create a way to process one of these functions.</p>
<p>The <b>tep_register_print_function()</b> registers such helper function. The <i>tep</i> argument is the trace event parser context. The <i>func</i> argument is a pointer to the helper function. The <i>ret_type</i> argument is the return type of the helper function, value from the <i>tep_func_arg_type</i> enum. The <i>name</i> is the name of the helper function, as seen in the print format arguments. The <i>...</i> is a variable list of <i>tep_func_arg_type</i> enums, the <i>func</i> function arguments. This list must end with <i>TEP_FUNC_ARG_VOID</i>. See <i>EXAMPLE</i> section.</p>
<p>The <b>tep_unregister_print_function()</b> unregisters a helper function, previously registered with <b>tep_register_print_function()</b>. The <i>tep</i> argument is the trace event parser context. The <i>func</i> and <i>name</i> arguments are the same, used when the helper function was registered.</p>
<p>The <i>tep_func_handler</i> is the type of the helper function. The <i>s</i> argument is the trace sequence, it can be used to create a custom string. The <i>args</i> is a list of arguments, defined when the helper function was registered.</p> <h2>RETURN VALUE</h2>
<p>The <b>tep_register_print_function()</b> function returns 0 in case of success. In case of an error, TEP_ERRNO_... code is returned.</p>
<p>The <b>tep_unregister_print_function()</b> returns 0 in case of success, or -1 in case of an error.</p> <h2>EXAMPLE</h2>
<p>Some events have internal functions calls, that appear in the print format output. For example &quot;tracefs/events/i915/g4x_wm/format&quot; has:</p>
 <pre>print fmt: &quot;pipe %c, frame=%u, scanline=%u, wm %d/%d/%d, sr %s/%d/%d/%d, hpll %s/%d/%d/%d, fbc %s&quot;,
            ((REC-&gt;pipe) + 'A'), REC-&gt;frame, REC-&gt;scanline, REC-&gt;primary,
            REC-&gt;sprite, REC-&gt;cursor, yesno(REC-&gt;cxsr), REC-&gt;sr_plane,
            REC-&gt;sr_cursor, REC-&gt;sr_fbc, yesno(REC-&gt;hpll), REC-&gt;hpll_plane,
            REC-&gt;hpll_cursor, REC-&gt;hpll_fbc, yesno(REC-&gt;fbc)</pre> <p>Notice the call to function <b>yesno()</b> in the print arguments. In the kernel context, this function has the following implementation:</p>
 <pre>static const char *yesno(int x)
{
        static const char *yes = &quot;yes&quot;;
        static const char *no = &quot;no&quot;;
        return x ? yes : no;
}</pre> <p>The user space event parser has no idea how to handle this <b>yesno()</b> function. The <b>tep_register_print_function()</b> API can be used to register a user space helper function, mapped to the kernel’s <b>yesno()</b>:</p>
 <pre>#include &lt;event-parse.h&gt;
#include &lt;trace-seq.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
static const char *yes_no_helper(int x)
{
        return x ? &quot;yes&quot; : &quot;no&quot;;
}
...
        if ( tep_register_print_function(tep,
                                    yes_no_helper,
                                    TEP_FUNC_ARG_STRING,
                                    &quot;yesno&quot;,
                                    TEP_FUNC_ARG_INT,
                                    TEP_FUNC_ARG_VOID) != 0) {
                /* Failed to register yes_no_helper function */
        }
/*
   Now, when the event parser encounters this yesno() function, it will know
   how to handle it.
*/
...
        if (tep_unregister_print_function(tep, yes_no_helper, &quot;yesno&quot;) != 0) {
                /* Failed to unregister yes_no_helper function */
        }</pre> <h2>FILES</h2> <pre><b>event-parse.h</b>
        Header file to include in order to have access to the library APIs.
<b>trace-seq.h</b>
        Header file to include in order to have access to trace sequences
        related APIs. Trace sequences are used to allow a function to call
        several other functions to create a string of data to use.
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
