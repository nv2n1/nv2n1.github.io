---
title: "cdist-type__sed(7)"
name: "cdist-type__sed"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__sed/"
description: "cdist-type__sed – Transform text files with sed"
---

<p>cdist-type__sed – Transform text files with <b>sed</b></p> <h2>DESCRIPTION</h2>
<p>Transform text files with <b>sed</b>.</p> <h2>REQUIRED MULTIPLE PARAMETERS</h2> <dl> 
<dt><b>script</b></dt> 
<dd><b>sed</b> script. If <b>-</b> then the script is read from <b>stdin</b>.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>file</b></dt> 
<dd>Path to the file. Defaults to <b>$__object_id</b>.</dd> 
<dt><b>onchange</b></dt> 
<dd>Execute this command if <b>sed</b> changes file.</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>regexp-extended</b></dt> 
<dd>Use extended regular expressions in the script. Might not be supported with every <b>sed</b> version.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__sed /tmp/foobar --script 's/foo/bar/'
echo 's/foo/bar/' | __sed foobar --file /tmp/foobar --script -
</pre>
<h2>AUTHORS</h2>
<p>Ander Punnar &lt;ander-at-kvlt-dot-ee&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2021 Ander Punnar. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
