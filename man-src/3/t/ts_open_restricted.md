---
title: "ts_open_restricted(3)"
name: "ts_open_restricted"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ts_open_restricted/"
description: "ts_open_restricted – use a custom function for opening the touchscreen's input device file"
---

<p>ts_open_restricted – use a custom function for opening the touchscreen's input device file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tslib.h&gt;
int (*ts_open_restricted)(const char *path, int flags, void *user_data);</code></pre><h2>DESCRIPTION</h2>
<p><b>ts_open_restricted</b>() is useful if libts should not be run as root. If such a function is implemented by the user and assigned to the ts_open_restricted pointer, it will be called by ts_open() instead of the open() system call directly.</p>
<p>It should open the input device at <b>path</b> with <b>flags</b> while <b>user_data</b> is currently unused.</p>
 <h2>RETURN VALUE</h2>
<p>the touchscreen input device' file descriptor</p>
 <h2>SEE ALSO</h2>
<p><b>ts_close_restricted</b>(3), <b>ts_open</b>(3), <b>ts_setup</b>(3), <b>ts_close</b>(3), <b>ts.conf</b>(5)</p>
