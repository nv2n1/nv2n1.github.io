---

title: "auparse_get_time(3)"
name: "auparse_get_time"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auparse_get_time/"
description: "auparse_get_time – get event's time"
---

<p>auparse_get_time – get event's time</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;auparse.h&gt;</code></pre><p>time_t auparse_get_time(const auparse_state_t *au);"</p><h2>DESCRIPTION</h2>
<p>auparse_get_time will access just the time portion of the timestamp data structure for the current event.</p>
 <h2>RETURN VALUE</h2>
<p>Returns 0 if an error occurs; otherwise, the valid time value in time_t format.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-time/">time</a></b>(3), <b><a href="/docs/linux/man/3-auparse_get_timestamp/">auparse_get_timestamp</a></b>(3), <b><a href="/docs/linux/man/3-auparse_get_milli/">auparse_get_milli</a></b>(3). <b><a href="/docs/linux/man/3-auparse_get_serial/">auparse_get_serial</a></b>(3). <b><a href="/docs/linux/man/3-auparse_get_node/">auparse_get_node</a></b>(3).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
