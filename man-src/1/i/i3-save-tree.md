---
title: "i3-save-tree(1)"
name: "i3-save-tree"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i3-save-tree/"
description: "i3-save-tree – Dumps a workspace (or an entire output) to stdout."
---

<pre>    i3-save-tree - save (parts of) the layout tree for restoring
</pre> <h2>SYNOPSIS</h2>
<pre><code>    i3-save-tree [--workspace=name|number] [--output=name]</code></pre><h2>DESCRIPTION</h2>
<p>Dumps a workspace (or an entire output) to stdout. The data is supposed to be edited a bit by a human, then later fed to i3 via the append_layout command.</p>
<p>The append_layout command will create placeholder windows, arranged in the layout the input file specifies. Each container should have a swallows specification. When a window is mapped (made visible on the screen) that matches the specification, i3 will put it into that place and kill the placeholder.</p>
<p>If neither argument is specified, the currently focused workspace will be used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--workspace=name|number</b></dt> 
<dd>Specifies the workspace that should be dumped, e.g. 1. This can either be a name or the number of a workspace.</dd> 
<dt><b>--output=name</b></dt> 
<dd>Specifies the output that should be dumped, e.g. LVDS-1.</dd>
</dl> <h2>VERSION</h2>
<p>Version 0.1</p> <h2>AUTHOR</h2>
<p>Michael Stapelberg, &quot;&lt;michael at i3wm.org&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2013 Michael Stapelberg.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the BSD license.</p>
