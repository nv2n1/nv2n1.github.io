---
title: "cdist-type__cdistmarker(7)"
name: "cdist-type__cdistmarker"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__cdistmarker/"
description: "cdist-type__cdistmarker – Add a timestamped cdist marker."
---

<p>cdist-type__cdistmarker – Add a timestamped cdist marker.</p> <h2>DESCRIPTION</h2>
<p>This type is used to add a common marker file which indicates that a given machine is being managed by cdist. The contents of this file consist of a timestamp, which can be used to determine the most recent time at which cdist was run against the machine in question.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>destination</b></dt> 
<dd>The path and filename of the marker. Default: /etc/cdist-configured</dd> 
<dt><b>format</b></dt> 
<dd>The format of the timestamp. This is passed directly to system 'date'. Default: -u</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Creates the marker as normal.
__cdistmarker
# Creates the marker differently.
__cdistmarker --destination /tmp/cdist_marker --format '+%s'
</pre>
<h2>AUTHORS</h2>
<p>Daniel Maher &lt;&lt;phrawzty+cdist--@--gmail.com&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011 Daniel Maher. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
