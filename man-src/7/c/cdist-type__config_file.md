---
title: "cdist-type__config_file(7)"
name: "cdist-type__config_file"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__config_file/"
description: "cdist-type__config_file – _Manages config files"
---

<p>cdist-type__config_file – _Manages config files</p> <h2>DESCRIPTION</h2>
<p>Deploy config files using the file type. Run the given code if the files changes.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>group</b></dt> 
<dd>see cdist-type__file</dd> 
<dt><b>mode</b></dt> 
<dd>see cdist-type__file</dd> 
<dt><b>onchange</b></dt> 
<dd>the code to run if the file changes</dd> 
<dt><b>owner</b></dt> 
<dd>see cdist-type__file</dd> 
<dt><b>source</b></dt> 
<dd>Path to the config file. If source is '-' (dash), take what was written to stdin as the config file content.</dd> 
<dt><b>state</b></dt> 
<dd>see cdist-type__file</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__config_file /etc/consul/conf.d/watch_foo.json \
   --owner root --group consul --mode 640 \
   --source &quot;$__type/files/watch_foo.json&quot; \
   --state present \
   --onchange 'service consul status &gt;/dev/null &amp;&amp; service consul reload || true'
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__file</b>(7)</p> <h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2015 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
