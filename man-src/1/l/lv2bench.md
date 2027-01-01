---
title: "lv2bench(1)"
name: "lv2bench"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lv2bench/"
description: "lv2bench – benchmark installed and supported LV2 plugins"
---

<p><code>lv2bench</code> – benchmark installed and supported LV2 plugins</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lv2bench</code></td> <td>[<code>-hV</code>] [<code>-b</code> <var>block_size</var>] [<code>-n</code> <var>frames</var>] [<code>-s</code> <var>buffers</var>] [<code>--help</code>] [<code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>lv2bench</code> runs a simple benchmark of installed LV2 plugins. The results are written to stdout as a simple tab-delimited table.</p>
<p>The options are as follows:</p>

<dl> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Print version information and exit.  </dd> 
<dt><code>-b</code>, <code>--block</code> <var>frames</var></dt> 
<dd>Block length to run, in audio frames.  </dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Print usage information and exit.  </dd> 
<dt><code>-n</code>, <code>--length</code> <var>frames</var></dt> 
<dd>Total number of frames to process, excluding any pre-roll buffers given by <code>-s</code>.  </dd> 
<dt><code>-s</code>, <code>--skip</code> <var>buffers</var></dt> 
<dd>Skip a number of buffers before recording timings.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><code>lv2bench</code> exits with a status of 0, or non-zero if an error occurred.</p> <h2>SEE ALSO</h2>
<ul> <li>lv2apply(1)</li> <li><a href="/docs/linux/man/1-lv2info/">lv2info</a>(1)</li> <li><a href="/docs/linux/man/1-lv2ls/">lv2ls</a>(1)</li>
</ul> <h2>AUTHORS</h2>
<p><code>lv2bench</code> is a part of lilv, by David Robillard &lt;<a href="mailto:d@drobilla.net">d@drobilla.net</a>&gt;.</p>
