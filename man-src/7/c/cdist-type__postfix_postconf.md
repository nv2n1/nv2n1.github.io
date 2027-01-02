---
title: "cdist-type__postfix_postconf(7)"
name: "cdist-type__postfix_postconf"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__postfix_postconf/"
description: "cdist-type__postfix_postconf – Configure postfix main.cf"
---

<p>cdist-type__postfix_postconf – Configure postfix main.cf</p> <h2>DESCRIPTION</h2>
<p>See <a href="/docs/linux/man/5-postconf/">postconf</a>(5) for possible keys and values.</p>
<p>Note that this type directly runs the postconf executable. It does not make changes to /etc/postfix/main.cf itself.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>value</b></dt> 
<dd>the value for the postfix parameter</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>key</b></dt> 
<dd>the name of the parameter. Defaults to __object_id</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__postfix_postconf mydomain --value somedomain.com
__postfix_postconf bind-to-special-ip --key smtp_bind_address --value 127.0.0.5
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5)</p> <h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2012 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
