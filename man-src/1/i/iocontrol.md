---
title: "iocontrol(1)"
name: "iocontrol"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iocontrol/"
description: "iocontrol – interacts with HAL or G-code in non-realtime"
---

<p>iocontrol – interacts with HAL or G-code in non-realtime</p>
 <h2>SYNOPSIS</h2>
<pre><code>[EMCIO]
EMCIO = io
or
EMCIO = iov2</code></pre><h2>DESCRIPTION</h2>
<p>I/O control handles I/O tasks like coolant, toolchange, E-stop and lube. The signals are turned on and off in non-realtime with G-code or in the case of E-stop in HAL. <br/> I/O Control V2 (iov2) adds more toolchager support for communication with the toolchanger.</p>
<p>Whether <b>io</b> or <b>iov2</b> is used can be chosen in the [EMCIO] section of the INI file.</p>
<p>See also <a href="http://linuxcnc.org/docs/html/config/iov2.html">http://linuxcnc.org/docs/html/config/iov2.html</a></p> <h2>SEE ALSO</h2>
<p><b>io</b>(1) <b>iov2</b>(1)</p>
