---
title: "Mail::MtPolicyd::Connection::Ldap(3)"
name: "mail-mtpolicyd-connection-ldap"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-connection-ldap/"
description: "Mail::MtPolicyd::Connection::Ldap – a LDAP connection plugin for mtpolicyd"
---

<p>Mail::MtPolicyd::Connection::Ldap – a LDAP connection plugin for mtpolicyd</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>SYNOPSIS</h2>
<pre><code>  &lt;Connection ldap&gt;
    module = "Ldap"
    host = "localhost"
  &lt;/Connection&gt;</code></pre><h2>PARAMETERS</h2>
<dl> 
<dt>host (default: 'localhost')</dt> 
<dd>LDAP server to connect to.</dd> 
<dt>port (default: 389)</dt> 
<dd>LDAP servers port number to connect to.</dd> 
<dt>keepalive (default: 1)</dt> 
<dd>Enable connection keepalive for this connection.</dd> 
<dt>timeout (default: 120)</dt> 
<dd>Timeout in seconds for operations on this connection.</dd> 
<dt>binddn (default: undef)</dt> 
<dd>If set a bind with this binddn is done when connecting.</dd> 
<dt>password (default: undef)</dt> 
 
<dt>starttls (default: 1)</dt> 
<dd>Enable or disabled the use of starttls. (TLS/SSL encryption)</dd>
</dl> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
