---
title: "libinput-analyze-recording(1)"
name: "libinput-analyze-recording"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libinput-analyze-recording/"
description: "libinput-analyze-recording – analyze a device recording"
---

<p>libinput-analyze-recording – analyze a device recording</p> <h2>SYNOPSIS</h2>
<pre><code>libinput analyze recording [--help] [options] recording.yml</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libinput analyze recording</b> tool analyzes a recording made with <b>libinput record</b> and prints a tabular summary of the events in that recording.</p>
<p>This is a debugging tool only, its output may change at any time. Do not rely on the output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print help</dd>
</dl> <h2>OUTPUT</h2>
<p>An example output for a tablet sequence is below.</p>

<pre>Time    |      X |      Y | PRESSURE | DISTANCE |   MISC | SERIAL
-----------------------------------------------------------------
  0.000 |   9717 |   6266 |          |       63 |  0x862 | 0x9a805597 | BTN_TOOL_PEN
  0.005 |   9709 |        |          |          |        | 0x9a805597 | BTN_TOOL_PEN
  0.012 |   9701 |        |          |          |        | 0x9a805597 | BTN_TOOL_PEN
  0.020 |   9692 |   6269 |          |          |        | 0x9a805597 | BTN_TOOL_PEN
  0.028 |   9680 |   6277 |          |          |        | 0x9a805597 | BTN_TOOL_PEN
  0.034 |   9668 |   6279 |          |          |        | 0x9a805597 | BTN_TOOL_PEN
  0.042 |   9654 |   6282 |          |          |        | 0x9a805597 | BTN_TOOL_PEN</pre><h2>LIBINPUT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-libinput/">libinput</a>(1)</b> suite</p>
