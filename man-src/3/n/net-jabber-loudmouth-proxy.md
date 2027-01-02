---
title: "Net::Jabber::Loudmouth::Proxy(3)"
name: "net-jabber-loudmouth-proxy"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-jabber-loudmouth-proxy/"
description: "Net::Jabber::Loudmouth::Proxy – Jabber proxy"
---

<p>Net::Jabber::Loudmouth::Proxy – Jabber proxy</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Net::Jabber::Loudmouth::Proxy
</pre> <h2>METHODS</h2> <h3>proxy = Net::Jabber::Loudmouth::Proxy-&gt;<b>new</b> ($type)</h3>
<dl> 
<dt>•</dt> 
<dd>$type (Net::Jabber::Loudmouth::ProxyType)</dd>
</dl> <h3>proxy = Net::Jabber::Loudmouth::Proxy-&gt;<b>new_with_server</b> ($type, $server, $port)</h3>
<ul> <li>$type (Net::Jabber::Loudmouth::ProxyType)</li> <li>$server (string)</li> <li>$port (integer)</li>
</ul> <h3>string = $proxy-&gt;<b>get_password</b></h3> <h3>$proxy-&gt;<b>set_password</b> ($password)</h3>
<dl> 
<dt>•</dt> 
<dd>$password (string)</dd>
</dl> <h3>integer = $proxy-&gt;<b>get_port</b></h3> <h3>$proxy-&gt;<b>set_port</b> ($port)</h3>
<dl> 
<dt>•</dt> 
<dd>$port (integer)</dd>
</dl> <h3>string = $proxy-&gt;<b>get_server</b></h3> <h3>$proxy-&gt;<b>set_server</b> ($server)</h3>
<dl> 
<dt>•</dt> 
<dd>$server (string)</dd>
</dl> <h3>proxytype = $proxy-&gt;<b>get_type</b></h3> <h3>$proxy-&gt;<b>set_type</b> ($type)</h3>
<dl> 
<dt>•</dt> 
<dd>$type (Net::Jabber::Loudmouth::ProxyType)</dd>
</dl> <h3>string = $proxy-&gt;<b>get_username</b></h3> <h3>$proxy-&gt;<b>set_username</b> ($username)</h3>
<dl> 
<dt>•</dt> 
<dd>$username (string)</dd>
</dl> <h2>ENUMS AND FLAGS</h2> <h3>enum Net::Jabber::Loudmouth::ProxyType</h3>
<ul> <li>'none' / 'LM_PROXY_TYPE_NONE'</li> <li>'http' / 'LM_PROXY_TYPE_HTTP'</li>
</ul> <h2>SEE ALSO</h2>
<p>Net::Jabber::Loudmouth, Glib::Boxed</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005 by Florian Ragwitz</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.7 or, at your option, any later version of Perl 5 you may have available.</p>
