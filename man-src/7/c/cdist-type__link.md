---
title: "cdist-type__link(7)"
name: "cdist-type__link"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__link/"
description: "cdist-type__link – Manage links (hard and symbolic)"
---

<p>cdist-type__link – Manage links (hard and symbolic)</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to manage hard and symbolic links. The given object id is the destination for the link.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>source</b></dt> 
<dd>Specifies the link source.</dd> 
<dt><b>type</b></dt> 
<dd>Specifies the link type: Either hard or symbolic.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>'present' or 'absent', defaults to 'present'</dd>
</dl><h2>MESSAGES</h2> <dl> 
<dt><b>created &lt;destination&gt;</b></dt> 
<dd>Link to destination was created.</dd> 
<dt><b>removed &lt;destination&gt;</b></dt> 
<dd>Link to destination was removed.</dd> 
<dt><b>removed &lt;destination&gt; (directory)</b></dt> 
<dd>Destination was removed because state is <b>present</b> and destination was directory.</dd> 
<dt><b>removed &lt;destination&gt; (wrongsource)</b></dt> 
<dd>Destination was removed because state is <b>present</b> and destination link source was wrong.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Create hard link of /etc/shadow
__link /root/shadow --source /etc/shadow --type hard
# Relative symbolic link
__link /etc/apache2/sites-enabled/www.test.ch   \
   --source ../sites-available/www.test.ch      \
   --type symbolic
# Absolute symbolic link
__link /opt/plone --source /home/services/plone --type symbolic
# Remove link
__link /opt/plone --state absent
</pre>
<h2>AUTHORS</h2>
<p>Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011-2012 Nico Schottelius. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
