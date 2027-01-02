---
title: "Apache::Session::Store::Memcached(3)"
name: "apache-session-store-memcached"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-store-memcached/"
description: "Apache::Session::Store::Memcached – Stores persistent data using memcached (memory cache daemon) for Apache::Session storage"
---

<p>Apache::Session::Store::Memcached – Stores persistent data using memcached (memory cache daemon) for Apache::Session storage</p> <h2>SYNOPSIS</h2>
<pre><code>   tie %session, 'Apache::Session::Memcached', $sid, {
      Servers =&gt; '10.0.0.1:20000 10.0.0.2:20000',
      NoRehash =&gt; 1,
      Readonly =&gt; 0,
      Debug =&gt; 1,
      CompressThreshold =&gt; 10_000
   };
   # use with another locking/generation/serializaion scheme
   use Apache::Session::Flex;
   tie %session, 'Apache::Session::Flex', $id, {
      Store     =&gt; 'Memcached',
      Lock      =&gt; 'Null',
      Generate  =&gt; 'MD5',
      Serialize =&gt; 'Storable',
      Servers =&gt; '10.0.0.1:20000 10.0.0.2:20000',
   };</code></pre><h2>DESCRIPTION</h2>
<p>Apache::Session::Store::Memcached implements the storage interface for Apache::Session using Cache::Memcached frontend to memcached.</p> <h2>CONFIGURATIONS</h2>
<p>This module wants to know standard options for Cache::Memcached. You can specify these options as Apache::Session's tie options like this:</p>

<pre>   tie %session, 'Apache::Session::Memcached', $sid, {
      Servers =&gt; '10.0.0.1:20000 10.0.0.2:20000',
      Debug =&gt; 1
   };
</pre>
<p>Note that spelling of options are slightly different from those for Cache::Memcached.</p>
<p>'Servers', 'NoRehash', 'Readonly', 'Debug' and 'CompressThreshold' are the corrispondant to 'servers', 'no_rehash', 'readonly', 'debug' and 'compress_threshold' Cache::Memcached parameters.</p>
<p>In addition 'Server' can be either a scalar of the form 'IP:port IP:port ...', either an arrayref of hosts (as required by Cache::Memcached).</p>
<p>See Cache::Memcached for details.</p> <h2>SEE ALSO</h2>
<p>Apache::Session, Apache::Session::Flex, Cache::Memcached, memcached.</p> <h2>AUTHOR</h2>
<p>Enrico Sorcinelli &lt;enrico at sorcinelli&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2004 by Enrico Sorcinelli</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.1 or, at your option, any later version of Perl 5 you may have available.</p>
