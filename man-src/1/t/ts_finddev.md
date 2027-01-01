---
title: "ts_finddev(1)"
name: "ts_finddev"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ts_finddev/"
description: "ts_finddev – Discover touch screen devices."
---

<p>ts_finddev – Discover touch screen devices.</p> <h2>SYNOPSIS</h2>
<pre><code>ts_finddev device wait_seconds</code></pre><h2>DESCRIPTION</h2>
<p>ts_finddev tests whether the device given as parameter is a touch screen device. Touch the screen after invoking ts_finddev.</p>
<p><b>Return value</b> is 0 if the given timeout <i>wait_seconds</i> expired without an input event, -1 if <i>device</i> is no touch screen device and 1 if it is.</p> <h2>SEE ALSO</h2>
<p>ts.conf (5), ts_test (1), ts_test_mt (1), ts_calibrate (1)</p>
