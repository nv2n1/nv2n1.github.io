---
title: "cdist-type__key_value(7)"
name: "cdist-type__key_value"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__key_value/"
description: "cdist-type__key_value – Change property values in files"
---

<p>cdist-type__key_value – Change property values in files</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to change values in a key value based config file.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>file</b></dt> 
<dd>The file to operate on.</dd> 
<dt><b>delimiter</b></dt> 
<dd>The delimiter which separates the key from the value.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>present or absent, defaults to present. If present, sets the key to value, if absent, removes the key from the file.</dd> 
<dt><b>key</b></dt> 
<dd>The key to change. Defaults to object_id.</dd> 
<dt><b>value</b></dt> 
<dd>The value for the key. Optional if state=absent, required otherwise.</dd> 
<dt><b>comment</b></dt> 
<dd>If supplied, the value will be inserted before the line with the key, but only if the key or value must be changed. You need to ensure yourself that the line is prefixed with the correct comment sign. (for example # or ; or wathever ..)</dd> 
<dt><b>onchange</b></dt> 
<dd>The code to run if the key or value changes (i.e. is inserted, removed or replaced).</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>exact_delimiter</b></dt> 
<dd>If supplied, treat additional whitespaces between key, delimiter and value as wrong value.</dd>
</dl><h2>MESSAGES</h2> <dl> 
<dt><b>remove</b></dt> 
<dd>Removed existing key and value</dd> 
<dt><b>insert</b></dt> 
<dd>Added key and value</dd> 
<dt><b>change</b></dt> 
<dd>Changed value of existing key</dd> 
<dt><b>create</b></dt> 
<dd>A new line was inserted in a new file</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Set the maximum system user id
__key_value SYS_UID_MAX --file /etc/login.defs --value 666 --delimiter ' '
# Same with fancy id
__key_value my-fancy-id --file /etc/login.defs --key SYS_UID_MAX --value 666 \
   --delimiter ' '
# Enable packet forwarding
__key_value net.ipv4.ip_forward --file /etc/sysctl.conf --value 1 \
   --delimiter ' = ' --comment '# my linux kernel should act as a router'
# Remove existing key/value
__key_value LEGACY_KEY --file /etc/somefile --state absent --delimiter '='
</pre>
<h2>MORE INFORMATION</h2>
<p>This type try to handle as many values as possible, so it doesn't use regexes. So you need to exactly specify the key and delimiter. Delimiter can be of any length.</p> <h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
