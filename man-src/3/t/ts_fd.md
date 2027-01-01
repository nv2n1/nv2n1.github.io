---
title: "ts_fd(3)"
name: "ts_fd"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ts_fd/"
description: "ts_fd – get the file descriptor to a touchscreen device"
---

<p>ts_fd – get the file descriptor to a touchscreen device</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tslib.h&gt;
int ts_fd(struct tsdev *);</code></pre><h2>DESCRIPTION</h2>
<p><b>ts_fd</b>() gets an open touchscreen device' file descriptor.</p>
 <h2>RETURN VALUE</h2>
<p>The file descriptor value is returned. <b>struct tsdev</b> is returned.</p>
 <h2>SEE ALSO</h2>
<p><b>ts_setup</b>(3), <b>ts_close</b>(3), <b>ts_read</b>(3), <b>ts.conf</b>(5)</p>
