---
title: "tep_get_common_field_val(3)"
name: "tep_get_common_field_val"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_get_common_field_val/"
description: "tep_get_any_field_val, tep_get_common_field_val, tep_get_field_val, tep_get_field_raw – Get value of a field."
---

<p>tep_get_any_field_val, tep_get_common_field_val, tep_get_field_val, tep_get_field_raw – Get value of a field.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
#include &lt;trace-seq.h&gt;
int tep_get_any_field_val(struct trace_seq *s, struct tep_event *event, const char *name, struct tep_record *record, unsigned long long *val, int err);
int tep_get_common_field_val(struct trace_seq *s, struct tep_event *event, const char *name, struct tep_record *record, unsigned long long *val, int err);
int tep_get_field_val(struct trace_seq *s, struct tep_event *event, const char *name, struct tep_record *record, unsigned long long *val, int err);
void *tep_get_field_raw(struct trace_seq *s, struct tep_event *event, const char *name, struct tep_record *record, int *len, int err);</code></pre><h2>DESCRIPTION</h2>
<p>These functions can be used to find a field and retrieve its value.</p>
<p>The <b>tep_get_any_field_val()</b> function searches in the <i>record</i> for a field with <i>name</i>, part of the <i>event</i>. If the field is found, its value is stored in <i>val</i>. If there is an error and <i>err</i> is not zero, then an error string is written into <i>s</i>.</p>
<p>The <b>tep_get_common_field_val()</b> function does the same as <b>tep_get_any_field_val()</b>, but searches only in the common fields. This works for any event as all events include the common fields.</p>
<p>The <b>tep_get_field_val()</b> function does the same as <b>tep_get_any_field_val()</b>, but searches only in the event specific fields.</p>
<p>The <b>tep_get_field_raw()</b> function searches in the <i>record</i> for a field with <i>name</i>, part of the <i>event</i>. If the field is found, a pointer to where the field exists in the record’s raw data is returned. The size of the data is stored in <i>len</i>. If there is an error and <i>err</i> is not zero, then an error string is written into <i>s</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>tep_get_any_field_val()</b>, <b>tep_get_common_field_val()</b> and <b>tep_get_field_val()</b> functions return 0 on success, or -1 in case of an error.</p>
<p>The <b>tep_get_field_raw()</b> function returns a pointer to field’s raw data, and places the length of this data in <i>len</i>. In case of an error NULL is returned.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
#include &lt;trace-seq.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
struct tep_event *event = tep_find_event_by_name(tep, &quot;kvm&quot;, &quot;kvm_exit&quot;);
...
void process_record(struct tep_record *record)
{
        int len;
        char *comm;
        struct tep_event *event;
        unsigned long long val;
        event = tep_find_event_by_record(tep, record);
        if (event != NULL) {
                if (tep_get_common_field_val(NULL, event, &quot;common_type&quot;,
                                             record, &amp;val, 0) == 0) {
                        /* Got the value of common type field */
                }
                if (tep_get_field_val(NULL, event, &quot;pid&quot;, record, &amp;val, 0) == 0) {
                        /* Got the value of pid specific field */
                }
                comm = tep_get_field_raw(NULL, event, &quot;comm&quot;, record, &amp;len, 0);
                if (comm != NULL) {
                        /* Got a pointer to the comm event specific field */
                }
        }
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
