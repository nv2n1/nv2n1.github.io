---
title: "ts_print_mt(1)"
name: "ts_print_mt"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ts_print_mt/"
description: "ts_print_mt – A very basic multitouch test routine for tslib."
---

<p>ts_print_mt – A very basic multitouch test routine for tslib.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ts_print_mt [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>ts_print_mt simply reads tslib multitouch input samples and prints them to the console.</p>

<p><b>-i, --idev</b></p>

<p>Explicitly choose the original input event device for tslib to use. Default: the environment variable <b>TSLIB_TSDEVICE</b>'s value.</p>
<p><b>-r, --raw</b></p>

<p>Don't use the filters. This uses ts_read_raw_mt() instead of ts_read_mt(). This replaces the ts_print_raw_mt program.</p>
<p><b>-n, --non-blocking</b></p>

<p>Opens the input device in non-blocking mode and indefinitely prints the error codes while no samples are received.</p>
<p><b>-s, --samples</b></p>

<p>Number of samples tslib should read before returning.</p>
<p><b>-j, --slots</b></p>

<p>Override the number of concurrent touch contacts to allocate.</p>
<p><b>-h, --help</b></p>
<p>Print usage help and exit.</p>
 <h2>SEE ALSO</h2>
<p>ts.conf (5), ts_test (1), ts_test_mt (1), ts_calibrate (1)</p>
