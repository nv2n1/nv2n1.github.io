---
title: "tep_filter_add_filter_str(3)"
name: "tep_filter_add_filter_str"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_filter_add_filter_str/"
description: "tep_filter_add_filter_str – Event filter related APIs."
---

<p>tep_filter_alloc, tep_filter_free, tep_filter_reset, tep_filter_make_string, tep_filter_copy, tep_filter_compare, tep_filter_match, tep_event_filtered, tep_filter_remove_event, tep_filter_strerror, tep_filter_add_filter_str - Event filter related APIs.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
struct tep_event_filter *tep_filter_alloc(struct tep_handle *tep);
void tep_filter_free(struct tep_event_filter *filter);
void tep_filter_reset(struct tep_event_filter *filter);
enum tep_errno tep_filter_add_filter_str(struct tep_event_filter *filter, const char *filter_str);
int tep_event_filtered(struct tep_event_filter *filter, int event_id);
int tep_filter_remove_event(struct tep_event_filter *filter, int event_id);
enum tep_errno tep_filter_match(struct tep_event_filter *filter, struct tep_record *record);
int tep_filter_copy(struct tep_event_filter *dest, struct tep_event_filter *source);
int tep_filter_compare(struct tep_event_filter *filter1, struct tep_event_filter *filter2);
char *tep_filter_make_string(struct tep_event_filter *filter, int event_id);
int tep_filter_strerror(struct tep_event_filter *filter, enum tep_errno err, char *buf, size_t buflen);</code></pre><h2>DESCRIPTION</h2>
<p>Filters can be attached to traced events. They can be used to filter out various events when outputting them. Each event can be filtered based on its parameters, described in the event’s format file. This set of functions can be used to create, delete, modify and attach event filters.</p>
<p>The <b>tep_filter_alloc()</b> function creates a new event filter. The <i>tep</i> argument is the trace event parser context.</p>
<p>The <b>tep_filter_free()</b> function frees an event filter and all resources that it had used.</p>
<p>The <b>tep_filter_reset()</b> function removes all rules from an event filter and resets it.</p>
<p>The <b>tep_filter_add_filter_str()</b> function adds a new rule to the <i>filter</i>. The <i>filter_str</i> argument is the filter string, that contains the rule.</p>
<p>The <b>tep_event_filtered()</b> function checks if the event with <i>event_id</i> has <i>filter</i>.</p>
<p>The <b>tep_filter_remove_event()</b> function removes a <i>filter</i> for an event with <i>event_id</i>.</p>
<p>The <b>tep_filter_match()</b> function tests if a <i>record</i> matches given <i>filter</i>.</p>
<p>The <b>tep_filter_copy()</b> function copies a <i>source</i> filter into a <i>dest</i> filter.</p>
<p>The <b>tep_filter_compare()</b> function compares two filers - <i>filter1</i> and <i>filter2</i>.</p>
<p>The <b>tep_filter_make_string()</b> function constructs a string, displaying the <i>filter</i> contents for given <i>event_id</i>.</p>
<p>The <b>tep_filter_strerror()</b> function copies the <i>filter</i> error buffer into the given <i>buf</i> with the size <i>buflen</i>. If the error buffer is empty, in the <i>buf</i> is copied a string, describing the error <i>err</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>tep_filter_alloc()</b> function returns a pointer to the newly created event filter, or NULL in case of an error.</p>
<p>The <b>tep_filter_add_filter_str()</b> function returns 0 if the rule was successfully added or a negative error code. Use <b>tep_filter_strerror()</b> to see actual error message in case of an error.</p>
<p>The <b>tep_event_filtered()</b> function returns 1 if the filter is found for given event, or 0 otherwise.</p>
<p>The <b>tep_filter_remove_event()</b> function returns 1 if the vent was removed, or 0 if the event was not found.</p>
<p>The <b>tep_filter_match()</b> function returns <i>tep_errno</i>, according to the result:</p>
 <pre><i>TEP_ERRNO__FILTER_MATCH</i>        - filter found for event, the record matches.
<i>TEP_ERRNO__FILTER_MISS</i>         - filter found for event, the record does not match.
<i>TEP_ERRNO__FILTER_NOT_FOUND</i>    - no filter found for record’s event.
<i>TEP_ERRNO__NO_FILTER</i>           - no rules in the filter.</pre> <p>or any other <i>tep_errno</i>, if an error occurred during the test.</p>
<p>The <b>tep_filter_copy()</b> function returns 0 on success or -1 if not all rules were copied.</p>
<p>The <b>tep_filter_compare()</b> function returns 1 if the two filters hold the same content, or 0 if they do not.</p>
<p>The <b>tep_filter_make_string()</b> function returns a string, which must be freed with free(), or NULL in case of an error.</p>
<p>The <b>tep_filter_strerror()</b> function returns 0 if message was filled successfully, or -1 in case of an error.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
char errstr[200];
int ret;
struct tep_event_filter *filter = tep_filter_alloc(tep);
struct tep_event_filter *filter1 = tep_filter_alloc(tep);
ret = tep_filter_add_filter_str(filter, &quot;sched/sched_wakeup:target_cpu==1&quot;);
if(ret &lt; 0) {
        tep_filter_strerror(filter, ret, errstr, sizeof(errstr));
        /* Failed to add a new rule to the filter, the error string is in errstr */
}
if (tep_filter_copy(filter1, filter) != 0) {
        /* Failed to copy filter in filter1 */
}
...
if (tep_filter_compare(filter, filter1) != 1) {
        /* Both filters are different */
}
...
void process_record(struct tep_handle *tep, struct tep_record *record)
{
        struct tep_event *event;
        char *fstring;
        event = tep_find_event_by_record(tep, record);
        if (tep_event_filtered(filter, event-&gt;id) == 1) {
                /* The event has filter */
                fstring = tep_filter_make_string(filter, event-&gt;id);
                if (fstring != NULL) {
                        /* The filter for the event is in fstring */
                        free(fstring);
                }
        }
        switch (tep_filter_match(filter, record)) {
        case TEP_ERRNO__FILTER_MATCH:
                /* The filter matches the record */
                break;
        case TEP_ERRNO__FILTER_MISS:
                /* The filter does not match the record */
                break;
        case TEP_ERRNO__FILTER_NOT_FOUND:
                /* No filter found for record's event */
                break;
        case TEP_ERRNO__NO_FILTER:
                /* There are no rules in the filter */
                break
        default:
                /* An error occurred during the test */
                break;
        }
        if (tep_filter_remove_event(filter, event-&gt;id) == 1) {
                /* The event was removed from the filter */
        }
}
...
tep_filter_reset(filter);
...
tep_filter_free(filter);
tep_filter_free(filter1);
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
