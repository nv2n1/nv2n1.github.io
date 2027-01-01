---
title: "ts_test(1)"
name: "ts_test"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ts_test/"
description: "ts_test – A basic test routine for tslib."
---

<p>ts_test – A basic test routine for tslib.</p> <h2>SYNOPSIS</h2>
<pre><code>ts_test</code></pre><h2>DESCRIPTION</h2>
<p>ts_test is used to manually test <b>tslib</b> using ts_read(). It draws a crosshair and mode buttons to the framebuffer and lets you test the behaviour of input samples with your configured filters applied, see ts.conf (5). Since it uses ts_read(), it supports single touch only.</p>

<p><b>-r, --rotate [value]</b></p>

<p>Rotate the screen. value is 0 for 0 degree, 1 for 90 degrees (CW), 2 for 180 degrees (upside down) and 3 for 270 degrees (CCW).</p> <h2>SEE ALSO</h2>
<p>ts.conf (5), ts_test_mt (1), ts_calibrate (1)</p>
