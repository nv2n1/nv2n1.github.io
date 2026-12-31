---

title: "auparse_get_serial(3)"
name: "auparse_get_serial"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auparse_get_serial/"
description: "auparse_get_serial – get the event's serial number"
---

<p>auparse_get_serial – get the event's serial number</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;auparse.h&gt;</code></pre><p>unsigned long auparse_get_serial(const auparse_state_t *au);"</p><h2>DESCRIPTION</h2>
<p>auparse_get_serial gets the serial number value from the current event's timestamp data structure.</p>
 <h2>RETURN VALUE</h2>
<p>Returns 0 if an error occurs; otherwise, the serial number for the event.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-auparse_get_timestamp/">auparse_get_timestamp</a></b>(3), <b><a href="/docs/linux/man/3-auparse_get_time/">auparse_get_time</a></b>(3), <b><a href="/docs/linux/man/3-auparse_get_milli/">auparse_get_milli</a></b>(3). <b><a href="/docs/linux/man/3-auparse_get_node/">auparse_get_node</a></b>(3).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
