---
title: "tep_record_print_selected_fields(3)"
name: "tep_record_print_selected_fields"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_record_print_selected_fields/"
description: "tep_print_field_content, tep_print_fields, tep_print_num_field, tep_print_func_field, tep_record_print_fields, tep_record_print_selected_fields – Print the field content."
---

<p>tep_print_field_content, tep_print_fields, tep_print_num_field, tep_print_func_field, tep_record_print_fields, tep_record_print_selected_fields – Print the field content.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
#include &lt;trace-seq.h&gt;
void tep_print_field_content(struct trace_seq *s, void *data, int size, struct tep_format_field *field);
void tep_print_fields(struct trace_seq *s, void *data, int size, struct tep_event *event);
int tep_print_num_field(struct trace_seq *s, const char *fmt, struct tep_event *event, const char *name, struct tep_record *record, int err);
int tep_print_func_field(struct trace_seq *s, const char *fmt, struct tep_event *event, const char *name, struct tep_record *record, int err);
void tep_record_print_fields(struct trace_seq *s, struct tep_record *record, struct tep_event *event);
void tep_record_print_selected_fields(struct trace_seq *s, struct tep_record *record, struct tep_event *event, int select_mask);</code></pre><h2>DESCRIPTION</h2>
<p>These functions print recorded field’s data, according to the field’s type.</p>
<p>The <b>tep_print_field_content()</b> function extracts from the recorded raw <i>data</i> value of the <i>field</i> and prints it into <i>s</i>, according to the field type.</p>
<p>The <b>tep_print_fields()</b> prints each field name followed by the record’s field value according to the field’s type:</p>
 <pre>&quot;field1_name=field1_value field2_name=field2_value ...&quot;</pre> <p>It iterates all fields of the <i>event</i>, and calls <b>tep_print_field_content()</b> for each of them.</p>
<p>The <b>tep_print_num_field()</b> function prints a numeric field with given format string. A search is performed in the <i>event</i> for a field with <i>name</i>. If such field is found, its value is extracted from the <i>record</i> and is printed in the <i>s</i>, according to the given format string <i>fmt</i>. If the argument <i>err</i> is non-zero, and an error occures - it is printed in the <i>s</i>.</p>
<p>The <b>tep_print_func_field()</b> function prints a function field with given format string. A search is performed in the <i>event</i> for a field with <i>name</i>. If such field is found, its value is extracted from the <i>record</i>. The value is assumed to be a function address, and a search is perform to find the name of this function. The function name (if found) and its address are printed in the <i>s</i>, according to the given format string <i>fmt</i>. If the argument <i>err</i> is non-zero, and an error occures - it is printed in <i>s</i>.</p>
<p>The <b>tep_record_print_fields()</b> prints the field’s name followed by its value for all record’s field.</p>
<p>The <b>tep_record_print_selected_fields()</b> prints the field’s name followed by its value for selected subset of record field. The fields to be printed are defined by the <i>select_mask</i> bit mask.</p> <h2>RETURN VALUE</h2>
<p>The <b>tep_print_num_field()</b> and <b>tep_print_func_field()</b> functions return 1 on success, -1 in case of an error or 0 if the print buffer <i>s</i> is full.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
#include &lt;trace-seq.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
struct trace_seq seq;
trace_seq_init(&amp;seq);
struct tep_event *event = tep_find_event_by_name(tep, &quot;timer&quot;, &quot;hrtimer_start&quot;);
...
void process_record(struct tep_record *record)
{
        struct tep_format_field *field_pid = tep_find_common_field(event, &quot;common_pid&quot;);
        trace_seq_reset(&amp;seq);
        /* Print the value of &quot;common_pid&quot; */
        tep_print_field_content(&amp;seq, record-&gt;data, record-&gt;size, field_pid);
        /* Print all fields of the &quot;hrtimer_start&quot; event */
        tep_print_fields(&amp;seq, record-&gt;data, record-&gt;size, event);
        /* Print the value of &quot;expires&quot; field with custom format string */
        tep_print_num_field(&amp;seq, &quot; timer expires in %llu &quot;, event, &quot;expires&quot;, record, 0);
        /* Print the address and the name of &quot;function&quot; field with custom format string */
        tep_print_func_field(&amp;seq, &quot; timer function is %s &quot;, event, &quot;function&quot;, record, 0);
 }
 ...</pre> <h2>FILES</h2> <pre><b>event-parse.h</b>
        Header file to include in order to have access to the library APIs.
<b>trace-seq.h</b>
        Header file to include in order to have access to trace sequences related APIs.
        Trace sequences are used to allow a function to call several other functions
        to create a string of data to use.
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
