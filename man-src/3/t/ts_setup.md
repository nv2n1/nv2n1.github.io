---
title: "ts_setup(3)"
name: "ts_setup"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ts_setup/"
description: "ts_setup – find, open and configure a touch screen input device"
---

<p>ts_setup – find, open and configure a touch screen input device</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tslib.h&gt;
struct tsdev *ts_setup(const char *dev_name, int nonblock);</code></pre><h2>DESCRIPTION</h2>
<p><b>ts_setup</b>() will try to find, open and configure the touch screen device. On success it allocates memory for a new touch screen device, opens and links the input event device to it and loads and initialises all modules configured in the tslib configuration file <b>TSLIB_CONFFILE.</b></p>
<p>If <b>dev_name</b> is <b>NULL</b> <b>ts_setup</b>() will use the device defined by the <b>TSLIB_TSDEVICE</b> environment variable.</p>
<p>If <b>TSLIB_TSDEVICE</b> is not defined <b>ts_setup</b>() will try to use following devices:</p>
<p>/dev/input/ts,
<br/>
/dev/input/touchscreen,
<br/>
/dev/touchscreen/ucb1x00.</p><p>After that we ts_setup() scans /dev/input/event* for the first device with property INPUT_PROP_DIRECT.</p> <h2>RETURN VALUE</h2>
<p>A pointer to the opened <b>struct tsdev</b> is returned.</p>
 <h2>SEE ALSO</h2>
<p><b>ts_open</b>(3), <b>ts_close</b>(3), <b>ts_read</b>(3), <b>ts_config</b>(3), <b>ts.conf</b>(5)</p>
