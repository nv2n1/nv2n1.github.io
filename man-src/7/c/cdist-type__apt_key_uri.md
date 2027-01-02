---
title: "cdist-type__apt_key_uri(7)"
name: "cdist-type__apt_key_uri"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__apt_key_uri/"
description: "cdist-type__apt_key_uri – Add apt key from uri"
---

<p>cdist-type__apt_key_uri – Add apt key from uri</p> <h2>DESCRIPTION</h2>
<p>Download a key from an uri and add it to the apt keyring.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>uri</b></dt> 
<dd>the uri from which to download the key</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>'present' or 'absent', defaults to 'present'</dd> 
<dt><b>name</b></dt> 
<dd>a name for this key, used when testing if it is already installed. Defaults to __object_id</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__apt_key_uri rabbitmq \
   --name 'RabbitMQ Release Signing Key &lt;info@rabbitmq.com&gt;' \
   --uri http://www.rabbitmq.com/rabbitmq-signing-key-public.asc \
   --state present
</pre>
<h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011-2014 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
