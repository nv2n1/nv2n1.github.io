---
title: "ts_open(3)"
name: "ts_open"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ts_open/"
description: "ts_open – open a touch screen input device"
---

<p>ts_open – open a touch screen input device</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tslib.h&gt;
struct tsdev *ts_open(const char *dev_name, int nonblock);</code></pre><h2>DESCRIPTION</h2>
<p><b>ts_open</b>() allocates memory for a new touch screen device, opens and links the given input event device to it.</p>
 <h2>RETURN VALUE</h2>
<p>A pointer to the opened <b>struct tsdev</b> is returned.</p>
 <h2>SEE ALSO</h2>
<p><b>ts_setup</b>(3), <b>ts_close</b>(3), <b>ts_read</b>(3), <b>ts_config</b>(3), <b>ts.conf</b>(5)</p>
