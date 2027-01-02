---
title: "xymond_sample(8)"
name: "xymond_sample"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xymond_sample/"
description: "xymond_sample – example of a xymond worker module"
---

<p>xymond_sample – example of a xymond worker module</p> <h2>SYNOPSIS</h2>
<pre><code>xymond_channel --channel=status xymond_sample [options]</code></pre><h2>DESCRIPTION</h2>
<p>xymond_sample is a worker module for xymond, and as such it is normally run via the <i>xymond_channel(8)</i> program. It receives messages from xymond via stdin, and simply displays these on stdout. It can be used with all types of xymond channels.</p>
<p>xymond_sample is not designed to actually run, except as a demonstration. The purpose of this tool is to show how xymond worker modules can be implemented to handle different tasks that need to hook into the xymond processing.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--timeout=N</dt> 
<dd>Read messages with a timeout of N seconds.  </dd> 
<dt>--debug</dt> 
<dd>Enable debugging output.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>xymond_channel(8), xymond(8), xymon(7)</p>
