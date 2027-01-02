---
title: "ubertooth-dump(1)"
name: "ubertooth-dump"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ubertooth-dump/"
description: "ubertooth-dump – output a continuous stream of received bits"
---

<p>ubertooth-dump – output a continuous stream of received bits</p> <h2>SYNOPSIS</h2>
<pre><code>ubertooth-dump [-b] [-c | -l] [-d &lt;filename.bin&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This tool dumps the raw bitstream received from the CC2400 radio to STDOUT or a file (if specified with <b>-d</b>). It can configure the radio to demodulate Classic Bluetooth with <b>-c</b> (default), or Bluetooth Low Energy (BLE) with <b>-l</b>. Optionally it can decode the binary data and print ASCII 0 and 1 using <b>-b</b>.'</p> <h2>OPTIONS</h2> <ul> <li><b>-b</b> : Print ASCII 0 and 1 instead of raw data</li> <li><b>-c</b> : Classic Bluetooth modulation (default)</li> <li><b>-l</b> : Bluetooth Low Energy (BLE) modulation</li> <li><b>-d &lt;filename.bin&gt;</b> : Dump to file instead of stdout</li> <li><b>-U &lt;0-7&gt;</b> : which Ubertooth device to use</li>
</ul> <h2>SEE ALSO</h2>
<p><b>ubertooth</b>(7): overview of Project Ubertooth</p> <h2>AUTHOR</h2>
<p>This manual page was written by Mike Ryan.</p> <h2>COPYRIGHT</h2>
<p><b>ubertooth-dump</b>(1) is Copyright (c) 2010-2017. This tool is released under the GPLv2. Refer to <b>COPYING</b> for further details.</p>
