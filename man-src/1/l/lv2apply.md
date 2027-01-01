---
title: "lv2apply(1)"
name: "lv2apply"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lv2apply/"
description: "lv2apply – apply an LV2 plugin to an audio file"
---

<p><code>lv2apply</code> – apply an LV2 plugin to an audio file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lv2apply</code></td> <td>[<code>-Vh</code>] [<code>-c</code> <var>symbol value</var>] [<code>-i</code> <var>in_file</var>] [<code>-o</code> <var>out_file</var>] [<code>--control</code> <var>symbol value</var>] [<code>--help</code>] [<code>--version</code>] <var>plugin_uri</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>lv2apply</code> runs an LV2 plugin on an audio file and writes the processed output to another.</p>
<p>The options are as follows:</p>

<dl> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Print version information and exit.  </dd> 
<dt><code>-c</code>, <code>--control</code> <var>symbol value</var></dt> 
<dd>Set control port <var>symbol</var> to <var>value.</var>  </dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Print usage information and exit.  </dd> 
<dt><code>-i</code> <var>in_file</var></dt> 
<dd>Input file path.  </dd> 
<dt><code>-o</code> <var>out_file</var></dt> 
<dd>Output file path.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>LV2_PATH</code></dt> 
<dd>List of directories to search for LV2 plugin bundles, in the style of <code>PATH</code>.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><code>lv2apply</code> exits with a status of 0, or non-zero if an error occurred.</p> <h2>SEE ALSO</h2>
<ul> <li>lv2bench(1)</li> <li><a href="/docs/linux/man/1-lv2info/">lv2info</a>(1)</li> <li><a href="/docs/linux/man/1-lv2ls/">lv2ls</a>(1)</li>
</ul> <h2>AUTHORS</h2>
<p><code>lv2apply</code> is a part of lilv, by David Robillard &lt;<a href="mailto:d@drobilla.net">d@drobilla.net</a>&gt;.</p>
