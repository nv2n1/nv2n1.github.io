---
title: "cdist-type__update_alternatives(7)"
name: "cdist-type__update_alternatives"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__update_alternatives/"
description: "cdist-type__update_alternatives – Configure alternatives"
---

<p>cdist-type__update_alternatives – Configure alternatives</p> <h2>DESCRIPTION</h2>
<p>On Debian and alike systems <a href="/docs/linux/man/1-update-alternatives/">update-alternatives</a>(1) can be used to setup alternatives for various programs. One of the most common used targets is the &quot;editor&quot;.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>path</b></dt> 
<dd>Use this path for the given alternative</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>install</b></dt> 
<dd>Add (<b>update-alternatives --install</b>) missing path to alternatives.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Setup vim as the default editor
__update_alternatives editor --path /usr/bin/vim.basic
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__debconf_set_selections</b>(7), <b>update-alternatives</b>(8)</p> <h2>AUTHORS</h2>
<p>Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt; Ander Punnar &lt;&lt;ander@kvlt.ee&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2013 Nico Schottelius and 2020 Ander Punnar. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
