---
title: "hare-deps(1)"
name: "hare-deps"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hare-deps/"
description: "hare-deps – display the dependency tree of a Hare program or module"
---

<p>hare-deps – display the dependency tree of a Hare program or module</p> <h2>SYNOPSIS</h2>
<pre><code>hare deps [-hd] [-T tagset] [path|module]</code></pre><h2>DESCRIPTION</h2>
<p><b>hare deps</b> displays the dependency tree of a Hare program or module, as per the algorithm described in <b>DEPENDENCY RESOLUTION</b> in <b>hare-module</b>(5). The <i>path</i> argument is a path to a Hare source file or a directory which contains a Hare module (see <b>hare-module</b>(5)). If no path is given, the Hare module contained in the current working directly is used.</p>
<p>By default, the dependency tree is pretty-printed using Unicode box-drawing characters.</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Print the help text.</p>
<p><b>-D</b></p>
<p>Print only the direct dependencies of the module, and its submodules with the <b>-s</b> option.</p>
<p><b>-d</b></p>
<p>Print the dependency tree as a dot file for use with <b>graphviz</b>(1).</p>
<p><b>-s</b></p>
<p>Recursively collect submodules below the specified path or module's directory. A path should be a source directory to reliably collect dependencies.</p>
<p><b>-t</b></p>
<p>Print the dependency tree as a field-based plain text output. Each line has two fields, a module and one of its dependencies. If the module (or one of its submodules with the <b>-s</b> option) does not have dependencies, the second field contains just a dash. The text output is a suitable input for <b><a href="/docs/linux/man/1-tsort/">tsort</a></b>(1).</p>
<p><b>-T</b> <i>tagset</i></p>
<p>Set or unset build tags. See <b>BUILD TAGS</b> in <b>hare-module</b>(5).</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect <b>hare deps</b>' execution:</p>

<table> <tr> <td><b>HAREPATH</b></td> <td>The list of directories to search for dependencies in.</td> </tr> <tr> <td><b>NO_COLOR</b></td> <td>Disables all color output when set to a non-empty string.</td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><b>hare-module</b>(5)</p>
