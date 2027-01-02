---
title: "cdist-type__ccollect_source(7)"
name: "cdist-type__ccollect_source"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__ccollect_source/"
description: "cdist-type__ccollect_source – Manage ccollect sources"
---

<p>cdist-type__ccollect_source – Manage ccollect sources</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to create or delete ccollect sources.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>source</b></dt> 
<dd>The source from which to backup</dd> 
<dt><b>destination</b></dt> 
<dd>The destination directory</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>'present' or 'absent', defaults to 'present'</dd> 
<dt><b>ccollectconf</b></dt> 
<dd>The CCOLLECT_CONF directory. Defaults to /etc/ccollect.</dd>
</dl><h2>OPTIONAL MULTIPLE PARAMETERS</h2> <dl> 
<dt><b>exclude</b></dt> 
<dd>Paths to exclude of backup</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>verbose</b></dt> 
<dd>Whether to report backup verbosely</dd> 
<dt><b>create-destination</b></dt> 
<dd>Create the directory specified in the destination parameter on the remote host</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__ccollect_source doc.ungleich.ch \
    --source doc.ungleich.ch:/ \
    --destination /backup/doc.ungleich.ch \
    --exclude '/proc/*' --exclude '/sys/*' \
    --verbose
__ccollect_source doc.ungleich.ch \
    --source doc.ungleich.ch:/ \
    --destination /backup/doc.ungleich.ch \
    --exclude '/proc/*' --exclude '/sys/*' \
    --verbose \
    --create-destination
</pre>
<h2>SEE ALSO</h2>
<p><b>ccollect</b>(1)</p> <h2>AUTHORS</h2>
<p>Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2014 Nico Schottelius. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
