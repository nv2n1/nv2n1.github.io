---
title: "tep_unregister_event_handler(3)"
name: "tep_unregister_event_handler"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_unregister_event_handler/"
description: "tep_register_event_handler, tep_unregister_event_handler – Register / unregisters a callback function to parse an event information."
---

<p>tep_register_event_handler, tep_unregister_event_handler – Register / unregisters a callback function to parse an event information.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
enum tep_reg_handler {
        TEP_REGISTER_SUCCESS,
        TEP_REGISTER_SUCCESS_OVERWRITE,
};
int tep_register_event_handler(struct tep_handle *tep, int id, const char *sys_name, const char *event_name, tep_event_handler_func func, void *context);
int tep_unregister_event_handler(struct tep_handle *tep, int id, const char *sys_name, const char *event_name, tep_event_handler_func func, void *context);
typedef int (*tep_event_handler_func)(struct trace_seq *s, struct tep_record *record, struct tep_event *event, void *context);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tep_register_event_handler()</b> function registers a handler function, which is going to be called to parse the information for a given event. The <i>tep</i> argument is the trace event parser context. The <i>id</i> argument is the id of the event. The <i>sys_name</i> argument is the name of the system, the event belongs to. The <i>event_name</i> argument is the name of the event. If <i>id</i> is &gt;= 0, it is used to find the event, otherwise <i>sys_name</i> and <i>event_name</i> are used. The <i>func</i> is a pointer to the function, which is going to be called to parse the event information. The <i>context</i> argument is a pointer to the context data, which will be passed to the <i>func</i>. If a handler function for the same event is already registered, it will be overridden with the new one. This mechanism allows a developer to override the parsing of a given event. If for some reason the default print format is not sufficient, the developer can register a function for an event to be used to parse the data instead.</p>
<p>The <b>tep_unregister_event_handler()</b> function unregisters the handler function, previously registered with <b>tep_register_event_handler()</b>. The <i>tep</i> argument is the trace event parser context. The <i>id</i>, <i>sys_name</i>, <i>event_name</i>, <i>func</i>, and <i>context</i> are the same arguments, as when the callback function <i>func</i> was registered.</p>
<p>The <i>tep_event_handler_func</i> is the type of the custom event handler function. The <i>s</i> argument is the trace sequence, it can be used to create a custom string, describing the event. A <i>record</i> to get the event from is passed as input parameter and also the <i>event</i> - the handle to the record’s event. The <i>context</i> is custom context, set when the custom event handler is registered.</p> <h2>RETURN VALUE</h2>
<p>The <b>tep_register_event_handler()</b> function returns <i>TEP_REGISTER_SUCCESS</i> if the new handler is registered successfully or <i>TEP_REGISTER_SUCCESS_OVERWRITE</i> if an existing handler is overwritten. If there is not enough memory to complete the registration, TEP_ERRNO__MEM_ALLOC_FAILED is returned.</p>
<p>The <b>tep_unregister_event_handler()</b> function returns 0 if <i>func</i> was removed successful or, -1 if the event was not found.</p>
<p>The <i>tep_event_handler_func</i> should return -1 in case of an error, or 0 otherwise.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
#include &lt;trace-seq.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
int timer_expire_handler(struct trace_seq *s, struct tep_record *record,
                         struct tep_event *event, void *context)
{
        trace_seq_printf(s, &quot;hrtimer=&quot;);
        if (tep_print_num_field(s, &quot;0x%llx&quot;, event, &quot;timer&quot;, record, 0) == -1)
                tep_print_num_field(s, &quot;0x%llx&quot;, event, &quot;hrtimer&quot;, record, 1);
        trace_seq_printf(s, &quot; now=&quot;);
        tep_print_num_field(s, &quot;%llu&quot;, event, &quot;now&quot;, record, 1);
        tep_print_func_field(s, &quot; function=%s&quot;, event, &quot;function&quot;, record, 0);
        return 0;
}
...
        int ret;
        ret = tep_register_event_handler(tep, -1, &quot;timer&quot;, &quot;hrtimer_expire_entry&quot;,
                                         timer_expire_handler, NULL);
        if (ret &lt; 0) {
                char buf[32];
                tep_strerror(tep, ret, buf, 32)
                printf(&quot;Failed to register handler for hrtimer_expire_entry: %s\n&quot;, buf);
        } else {
                switch (ret) {
                case TEP_REGISTER_SUCCESS:
                        printf (&quot;Registered handler for hrtimer_expire_entry\n&quot;);
                        break;
                case TEP_REGISTER_SUCCESS_OVERWRITE:
                        printf (&quot;Overwrote handler for hrtimer_expire_entry\n&quot;);
                        break;
                }
        }
...
        ret = tep_unregister_event_handler(tep, -1, &quot;timer&quot;, &quot;hrtimer_expire_entry&quot;,
                                           timer_expire_handler, NULL);
        if ( ret )
                printf (&quot;Failed to unregister handler for hrtimer_expire_entry\n&quot;);</pre> <h2>FILES</h2> <pre><b>event-parse.h</b>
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
