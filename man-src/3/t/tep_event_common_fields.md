---
title: "tep_event_common_fields(3)"
name: "tep_event_common_fields"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_event_common_fields/"
description: "tep_event_common_fields, tep_event_fields – Get a list of fields for an event."
---

<p>tep_event_common_fields, tep_event_fields – Get a list of fields for an event.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
struct tep_format_field **tep_event_common_fields(struct tep_event *event);
struct tep_format_field **tep_event_fields(struct tep_event *event);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tep_event_common_fields()</b> function returns an array of pointers to common fields for the <i>event</i>. The array is allocated in the function and must be freed by free(). The last element of the array is NULL.</p>
<p>The <b>tep_event_fields()</b> function returns an array of pointers to event specific fields for the <i>event</i>. The array is allocated in the function and must be freed by free(). The last element of the array is NULL.</p> <h2>RETURN VALUE</h2>
<p>Both <b>tep_event_common_fields()</b> and <b>tep_event_fields()</b> functions return an array of pointers to tep_format_field structures in case of success, or NULL in case of an error.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
int i;
struct tep_format_field **fields;
struct tep_event *event = tep_find_event_by_name(tep, &quot;kvm&quot;, &quot;kvm_exit&quot;);
if (event != NULL) {
        fields = tep_event_common_fields(event);
        if (fields != NULL) {
                i = 0;
                while (fields[i]) {
                        /*
                          walk through the list of the common fields
                          of the kvm_exit event
                        */
                        i++;
                }
                free(fields);
        }
        fields = tep_event_fields(event);
        if (fields != NULL) {
                i = 0;
                while (fields[i]) {
                        /*
                          walk through the list of the event specific
                          fields of the kvm_exit event
                        */
                        i++;
                }
                free(fields);
        }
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
