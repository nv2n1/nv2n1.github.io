---
title: "ts_close_restricted(3)"
name: "ts_close_restricted"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ts_close_restricted/"
description: "ts_close_restricted – use a custom function for closing the touchscreen's input device file"
---

<p>ts_close_restricted – use a custom function for closing the touchscreen's input device file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tslib.h&gt;
void (*ts_close_restricted)(int fd, void *user_data);</code></pre><h2>DESCRIPTION</h2>
<p><b>ts_close_restricted</b>() is useful if libts should not be run as root. If such a function is implemented by the user and assigned to the ts_close_restricted pointer, it will be called by ts_close() instead of the close() system call directly.</p>
<p>It should obviously close the device with file descriptor <b>fd</b> while <b>user_data</b> is currently unused.</p>
 <h2>SEE ALSO</h2>
<p><b>ts_open_restricted</b>(3), <b>ts_open</b>(3), <b>ts_setup</b>(3), <b>ts_close</b>(3), <b>ts.conf</b>(5)</p>
