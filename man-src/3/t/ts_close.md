---
title: "ts_close(3)"
name: "ts_close"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ts_close/"
description: "ts_close – close a touch screen input device"
---

<p>ts_close – close a touch screen input device</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tslib.h&gt;
int ts_close(struct tsdev *dev);</code></pre><h2>DESCRIPTION</h2>
<p><b>ts_close</b>() closes a touch screen input device opened by <b>ts_open</b>() , see ts_open (3)</p>
 <h2>RETURN VALUE</h2>
<p>Zero is returned on success. A negative value is returned in case of an error.</p>
 <h2>SEE ALSO</h2>
<p><b>ts_open</b>(3), <b>ts_read</b>(3), <b>ts_config</b>(3), <b>ts.conf</b>(5)</p>
