---

title: "lv2ls(1)"
name: "lv2ls"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lv2ls/"
description: "lv2ls – list installed LV2 plugins"
---

<p><code>lv2ls</code> – list installed LV2 plugins</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lv2ls</code></td> <td>[<code>-Vhn</code>] [<code>--help</code>] [<code>--names</code>] [<code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>lv2ls</code> prints the URI of every installed LV2 plugin to stdout.</p>
<p>Plugins are discovered with the same mechanism used by most hosts.</p>
<p>The options are as follows:</p>

<dl> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Print version information and exit.  </dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Print usage information and exit.  </dd> 
<dt><code>-n</code>, <code>--names</code></dt> 
<dd>Show names instead of URIs.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>LV2_PATH</code></dt> 
<dd>List of directories to search for LV2 plugin bundles, in the style of <code>PATH</code>.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><code>lv2ls</code> exits with a status of 0, or non-zero if an error occurred.</p> <h2>SEE ALSO</h2>
<ul> <li>lv2apply(1)</li> <li>lv2bench(1)</li> <li><a href="/docs/linux/man/1-lv2info/">lv2info</a>(1)</li>
</ul> <h2>AUTHORS</h2>
<p><code>lv2ls</code> is a part of lilv, by David Robillard &lt;<a href="mailto:d@drobilla.net">d@drobilla.net</a>&gt;.</p>
