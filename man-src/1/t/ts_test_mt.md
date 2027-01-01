---
title: "ts_test_mt(1)"
name: "ts_test_mt"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ts_test_mt/"
description: "ts_test_mt – A basic multitouch test program for tslib."
---

<p>ts_test_mt – A basic multitouch test program for tslib.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ts_test_mt [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>ts_test_mt</b> is used to test <b>tslib</b> using <b>ts_read_mt()</b> , see ts_read_mt (3). It can be used for single and multi touch devices and lets you test the input behaviour with tslib's filters applied. Two modes are offered by buttons on the display:</p>
<p>In <b>Drag</b> mode, one crosshair for each concurrently made touch contact is drawn to the framebuffer display.</p>
<p>In <b>Draw</b> mode, lines are drawed for each touch contact.</p>

<p><b>-r, --rotate [value]</b></p>

<p>Rotate the screen. value is 0 for 0 degree, 1 for 90 degrees (CW), 2 for 180 degrees (upside down) and 3 for 270 degrees (CCW).</p>

<p><b>-v, --verbose</b></p>

<p>Print the input samples' values to the console.</p>

<p><b>-j, --slots</b></p>

<p>Override the number of concurrent touch contacts to allocate.</p>

<p><b>-i, --idev</b></p>

<p>Explicitly choose the original input event device for tslib to use. Default: the environment variable <b>TSLIB_TSDEVICE</b>'s value.</p>

<p><b>-n, --samples</b></p>

<p>Automatically exit after having read n samples.</p>

<p><b>-a, --altcross</b></p>

<p>Show an alternative crosshair symbol at the touch points.</p>

 <h2>SEE ALSO</h2>
<p>ts.conf (5), ts_calibrate (1), ts_uinput (1), ts_test (1)</p>
