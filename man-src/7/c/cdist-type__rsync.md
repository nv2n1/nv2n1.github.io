---
title: "cdist-type__rsync(7)"
name: "cdist-type__rsync"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__rsync/"
description: "cdist-type__rsync – Mirror directories using rsync"
---

<p>cdist-type__rsync – Mirror directories using <b>rsync</b></p> <h2>DESCRIPTION</h2>
<p>The purpose of this type is to bring power of <b>rsync</b> into <b>cdist</b>.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>source</b></dt> 
<dd>Source directory in local machine. If source is directory, slash (<b>/</b>) will be added to source and destination paths.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>destination</b></dt> 
<dd>Destination directory. Defaults to <b>$__object_id</b>.</dd> 
<dt><b>owner</b></dt> 
<dd>Will be passed to <b>rsync</b> as <b>--chown=OWNER</b>. Read <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> for more details.</dd> 
<dt><b>group</b></dt> 
<dd>Will be passed to <b>rsync</b> as <b>--chown=:GROUP</b>. Read <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> for more details.</dd> 
<dt><b>mode</b></dt> 
<dd>Will be passed to <b>rsync</b> as <b>--chmod=MODE</b>. Read <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> for more details.</dd> 
<dt><b>options</b></dt> 
<dd>Defaults to <b>--recursive --links --perms --times</b>. Due to <pre>`bug in Python's argparse&lt;https://bugs.python.org/issue9334&gt;`_</pre> , value must be prefixed with <b>\</b>.</dd> 
<dt><b>remote-user</b></dt> 
<dd>Defaults to <b>root</b>.</dd>
</dl><h2>OPTIONAL MULTIPLE PARAMETERS</h2> <dl> 
<dt><b>option</b></dt> 
<dd>Pass additional options to <b>rsync</b>. See <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> for all possible options. Due to <pre>`bug in Python's argparse&lt;https://bugs.python.org/issue9334&gt;`_</pre> , value must be prefixed with <b>\</b>.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__rsync /var/www/example.com \
    --owner root \
    --group www-data \
    --mode 'D750,F640' \
    --source &quot;$__files/example.com/www&quot;
</pre>
<h2>AUTHORS</h2>
<p>Ander Punnar &lt;ander-at-kvlt-dot-ee&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2021 Ander Punnar. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
