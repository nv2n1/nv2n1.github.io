---
title: "cdist-type__cdist(7)"
name: "cdist-type__cdist"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__cdist/"
description: "cdist-type__cdist – Manage cdist installations"
---

<p>cdist-type__cdist – Manage cdist installations</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to easily setup cdist on another box, to allow the other box to configure systems.</p>
<p>This type is <i>NOT</i> required by target hosts. It is only helpful to build FROM which you configure other hosts.</p>
<p>This type will use git to clone</p>  <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>username</b></dt> 
<dd>Select the user to create for the cdist installation. Defaults to &quot;cdist&quot;.</dd> 
<dt><b>source</b></dt> 
<dd>Select the source from which to clone cdist from. Defaults to &quot;&lt;git@code.ungleich.ch&gt;:ungleich-public/cdist.git&quot;.</dd> 
<dt><b>branch</b></dt> 
<dd>Select the branch to checkout from. Defaults to &quot;master&quot;.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Install cdist for user cdist in her home as subfolder cdist
__cdist /home/cdist/cdist
# Use alternative source
__cdist --source &quot;git@code.ungleich.ch:ungleich-public/cdist.git&quot; /home/cdist/cdist
</pre>
<h2>AUTHORS</h2>
<p>Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2013 Nico Schottelius. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
