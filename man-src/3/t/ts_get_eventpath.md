---
title: "ts_get_eventpath(3)"
name: "ts_get_eventpath"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ts_get_eventpath/"
description: "ts_get_eventpath – get the path to the currently opened touchscreen device file"
---

<p>ts_get_eventpath – get the path to the currently opened touchscreen device file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tslib.h&gt;
char *ts_get_eventpath(struct tsdev *tsdev);</code></pre><h2>DESCRIPTION</h2>
<p><b>ts_get_eventpath</b>() This function returns the path to the touchscreen device file that was opened with ts_open(). In case ts_setup() is used instead of ts_open() directly, it is often not known to the application in advance.</p>
 <h2>RETURN VALUE</h2>
<p>This function returns the path to the touchscreen device file that was opened with ts_open(). It returns NULL in case of failure.</p>
 <h2>SEE ALSO</h2>
<p><b>ts_setup</b>(3), <b>ts_read</b>(3), <b>ts.conf</b>(5)</p>
