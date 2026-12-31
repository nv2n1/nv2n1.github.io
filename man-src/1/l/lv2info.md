---

title: "lv2info(1)"
name: "lv2info"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lv2info/"
description: "lv2info – print information about an installed LV2 plugin"
---

<p><code>lv2info</code> – print information about an installed LV2 plugin</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lv2info</code></td> <td>[<code>-hV</code>] [<code>-m</code> <var>file</var>] [<code>-p</code> <var>file</var>] <var>plugin_uri</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>lv2info</code> prints a human-readable summary of information about an installed LV2 plugin.</p>
<p>The options are as follows:</p>

<dl> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Print version information and exit.  </dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Print usage information and exit.  </dd> 
<dt><code>-m</code> <var>file</var></dt> 
<dd>Add record of plugin to Turtle manifest <var>file</var>.  </dd> 
<dt><code>-p</code> <var>file</var></dt> 
<dd>Write description of plugin to Turtle <var>file</var>.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>LV2_PATH</code></dt> 
<dd>List of directories to search for LV2 plugin bundles, in the style of <code>PATH</code>.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><code>lv2info</code> exits with a status of 0, or non-zero if an error occurred.</p> <h2>SEE ALSO</h2>
<ul> <li>lv2apply(1)</li> <li>lv2bench(1)</li> <li><a href="/docs/linux/man/1-lv2ls/">lv2ls</a>(1)</li>
</ul> <h2>AUTHORS</h2>
<p><code>lv2info</code> is a part of lilv, by David Robillard &lt;<a href="mailto:d@drobilla.net">d@drobilla.net</a>&gt;.</p>
