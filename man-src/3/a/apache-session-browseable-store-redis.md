---
title: "Apache::Session::Browseable::Store::Redis(3)"
name: "apache-session-browseable-store-redis"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-browseable-store-redis/"
description: "Apache::Session::Browseable::Store::Redis – An implementation of Apache::Session::Store"
---

<p>Apache::Session::Browseable::Store::Redis – An implementation of Apache::Session::Store</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::Browseable::Redis;
 
 tie %hash, 'Apache::Session::Browseable::Redis', $id, {
    # optional: default to localhost
    server =&gt; '127.0.0.1:6379',
    # optional: set a Redis TTL (in seconds) on session keys
    TTL =&gt; 86400,
 };</code></pre><h2>DESCRIPTION</h2>
<p>This module is an implementation of Apache::Session::Browseable. It uses the Redis storage system.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>TTL</b></dt> 
<dd>Optional. If set, session keys will be stored with a Redis TTL (in seconds) using &quot;SET key value EX ttl&quot;. The TTL is refreshed on every update. This acts as a safety net: sessions are automatically removed by Redis if the application fails to delete them. Index sets are not expired by Redis, but orphan index entries will be cleaned up by &quot;searchOn&quot; or manual maintenance. <p>Without this option, session keys have no expiration and must be explicitly deleted or purged.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Apache::Session::Browseable, Apache::Session::NoSQL, Apache::Session</p> <h2>COPYRIGHT AND LICENSE</h2>
<dl> 
<dt>2009-2025 by Xavier Guimard</dt> 
 
<dt>2013-2025 by Clément Oudot</dt> 
 
<dt>2019-2025 by Maxime Besson</dt> 
 
<dt>2013-2025 by Worteks</dt> 
 
<dt>2023-2025 by Linagora</dt> 

</dl>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.1 or, at your option, any later version of Perl 5 you may have available.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 217:</dt> 
<dd>Non-ASCII character seen before =encoding in 'Clément'. Assuming UTF-8</dd>
</dl>
