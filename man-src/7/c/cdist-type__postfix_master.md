---
title: "cdist-type__postfix_master(7)"
name: "cdist-type__postfix_master"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__postfix_master/"
description: "cdist-type__postfix_master – Configure postfix master.cf"
---

<p>cdist-type__postfix_master – Configure postfix master.cf</p> <h2>DESCRIPTION</h2>
<p>See <a href="/docs/linux/man/5-master/">master</a>(5) for more information.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>type</b></dt> 
<dd>See <a href="/docs/linux/man/5-master/">master</a>(5)</dd> 
<dt><b>command</b></dt> 
<dd>See <a href="/docs/linux/man/5-master/">master</a>(5)</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>noreload</b></dt> 
<dd>don't reload postfix after changes</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>present or absent, defaults to present</dd>
</dl><p>service</p>
<p>private</p>
<p>unpriv</p>
<p>chroot</p>
<p>wakeup</p>
<p>maxproc</p> <dl> 
<dt><b>option</b></dt> 
<dd>Pass an option to a service. Same as using -o in master.cf. Can be specified multiple times.</dd> 
<dt><b>comment</b></dt> 
<dd>a textual comment to add with the master.cf entry</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__postfix_master smtp --type inet --command smtpd
__postfix_master smtp --type inet --chroot y --command smtpd \
   --option smtpd_enforce_tls=yes \
   --option smtpd_sasl_auth_enable=yes \
   --option smtpd_client_restrictions=permit_sasl_authenticated,reject
__postfix_master submission --type inet --command smtpd \
   --comment &quot;Run alternative smtp on submission port&quot;
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-master/">master</a></b>(5)</p> <h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2012 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
