---
title: "cdist-type__clean_path(7)"
name: "cdist-type__clean_path"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__clean_path/"
description: "cdist-type__clean_path – Remove files and directories which match the pattern."
---

<p>cdist-type__clean_path – Remove files and directories which match the pattern.</p> <h2>DESCRIPTION</h2>
<p>Remove files and directories which match the pattern.</p>
<p>Provided path must be a directory.</p>
<p>Patterns are passed to <b>find</b>'s <b>-regex</b> - see <b><a href="/docs/linux/man/1-find/">find</a>(1)</b> for more details.</p>
<p>Look up of files and directories is non-recursive (<b>-maxdepth 1</b>).</p>
<p>Parent directory is excluded (<b>-mindepth 1</b>).</p>
<p>This type is not POSIX compatible (sorry, Solaris users).</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>pattern</b></dt> 
<dd>Pattern of files which are removed from path.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>path</b></dt> 
<dd>Path which will be cleaned. Defaults to <b>$__object_id</b>.</dd> 
<dt><b>exclude</b></dt> 
<dd>Pattern of files which are excluded from removal.</dd> 
<dt><b>onchange</b></dt> 
<dd>The code to run if files or directories were removed.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__clean_path /etc/apache2/conf-enabled \
    --pattern '.+' \
    --exclude '.+\(charset\.conf\|security\.conf\)' \
    --onchange 'service apache2 restart'
__clean_path apache2-conf-enabled \
    --path /etc/apache2/conf-enabled \
    --pattern '.+' \
    --exclude '.+\(charset\.conf\|security\.conf\)' \
    --onchange 'service apache2 restart'
</pre>
<h2>AUTHORS</h2>
<p>Ander Punnar &lt;ander-at-kvlt-dot-ee&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2019 Ander Punnar. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
