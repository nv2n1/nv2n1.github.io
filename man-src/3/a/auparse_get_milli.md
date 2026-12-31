---

title: "auparse_get_milli(3)"
name: "auparse_get_milli"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auparse_get_milli/"
description: "auparse_get_milli – get the millisecond value of the event"
---

<p>auparse_get_milli – get the millisecond value of the event</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;auparse.h&gt;</code></pre><p>unsigned int auparse_get_milli(const auparse_state_t *au);"</p><h2>DESCRIPTION</h2>
<p>auparse_get_milli gets the millisecond value of the current event.</p>
 <h2>RETURN VALUE</h2>
<p>Returns 0 if an error occurs; otherwise, the value of the millisecond portion of the timestamp.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-auparse_get_timestamp/">auparse_get_timestamp</a></b>(3), <b><a href="/docs/linux/man/3-auparse_get_time/">auparse_get_time</a></b>(3). <b><a href="/docs/linux/man/3-auparse_get_node/">auparse_get_node</a></b>(3).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
