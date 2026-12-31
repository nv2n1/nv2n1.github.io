---

title: "auparse_get_timestamp(3)"
name: "auparse_get_timestamp"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auparse_get_timestamp/"
description: "auparse_get_timestamp – access timestamp of the event"
---

<p>auparse_get_timestamp – access timestamp of the event</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;auparse.h&gt;</code></pre><p>const au_event_t * auparse_get_timestamp(const auparse_state_t *au);"</p><h2>DESCRIPTION</h2>
<p>auparse_get_timestamp provides an accessor function for the event's timestamp data structure. The data structure is as follows:</p>

<pre>typedef struct
{
        time_t sec;             // Event seconds
        unsigned int milli;     // millisecond of the timestamp
        unsigned long serial;   // Serial number of the event
        const char *host;       // Machine's node name
} au_event_t;</pre>
 <h2>RETURN VALUE</h2>
<p>Returns NULL if an error occurs; otherwise, a valid pointer to the data.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-auparse_get_time/">auparse_get_time</a></b>(3), <b><a href="/docs/linux/man/3-auparse_get_milli/">auparse_get_milli</a></b>(3), <b><a href="/docs/linux/man/3-auparse_get_serial/">auparse_get_serial</a></b>(3), <b><a href="/docs/linux/man/3-auparse_get_node/">auparse_get_node</a></b>(3), <b><a href="/docs/linux/man/3-auparse_timestamp_compare/">auparse_timestamp_compare</a></b>(3).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
