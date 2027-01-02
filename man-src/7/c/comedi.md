---
title: "comedi(7)"
name: "comedi"
section: "7"
letter: "c"
url: "/docs/linux/man/7-comedi/"
description: "comedi – the Linux Control and Measurement Device Interface"
---

<p>comedi – the Linux Control and Measurement Device Interface</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;comedi.h&gt;
#include &lt;comedilib.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>comedi</b> package is a collection of hardware drivers, and the <b>comedilib</b> package is a collection of library routines that can be used to communicate with a variety of data acquisition boards, including A/D converters, D/A converters, digital I/O and timers.</p>
 <h2>OTHER DOCUMENTATION</h2>
<p>Hardware and driver configuration, and device-specific information, can be found in the <b>comedi</b> source, in the file <b>Documentation/comedi/drivers.txt</b>, or in the <b>comedilib</b> source, in the file <b>doc/drivers.txt</b>.</p>
<p>Programming documentation for <b>comedilib</b> can be found in the <a href="http://www.comedi.org/doc/index.html"><b>Comedilib</b> manual</a>.</p>
 <h2>SEE ALSO</h2>
<p><b>comedi_config</b>(8), <b>comedi_calibrate</b>(8)</p>
 <h2>VERSION</h2>
<p>0.7.x</p>
 <h2>AUTHOR</h2>
<p><a href="mailto:ds@schleef.org">David Schleef</a></p>
