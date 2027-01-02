---
title: "Apache::Session::Memcached(3)"
name: "apache-session-memcached"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-memcached/"
description: "Apache::Session::Memcached – Stores persistent data using memcached (memory cache daemon) for Apache::Session storage"
---

<p>Apache::Session::Memcached – Stores persistent data using memcached (memory cache daemon) for Apache::Session storage</p> <h2>SYNOPSIS</h2>
<pre><code>   use Apache::Session::Memcached;
   tie %session, 'Apache::Session::Memcached', $sid, {
      Servers =&gt; '10.0.0.1:20000 10.0.0.2:20000',
      NoRehash =&gt; 1,
      Readonly =&gt; 0,
      Debug =&gt; 1,
      CompressThreshold =&gt; 10_000
   };</code></pre><h2>DESCRIPTION</h2>
<p>Apache::Session::Memcached is a bridge between Apache::Session and memcached, a distributed memory cache daemon.</p>
<p>More information about memcached is available at &lt;http://www.danga.com/memcached&gt;.</p>
<p>This module provides a way to use Cache::Memcached (memcached Perl API) as Apache::Session storage implementation.</p> <h2>INSTALLATION</h2>
<p>In order to install and use this package you will need Perl version 5.005 or better.</p>
<p>Prerequisites:</p>
<ul> <li>Apache::Session &gt;= 1.54</li> <li>Cache::Memcached &gt;= 1.14</li>
</ul>
<p>Installation as usual:</p>

<pre>   %&gt; perl Makefile.PL
   %&gt; make
   %&gt; make test
   %&gt; make install
</pre>
<p>Note: for live tests, you must run at least a memcached daemon and you could need to edit t/CONFIG file, in order to set correct parameters used for testing.</p> <h2>SEE ALSO</h2>
<p>Apache::Session::Store::Memcached, Apache::Session, Apache::Session::Flex, Cache::Memcached, memcached.</p> <h2>AUTHOR</h2>
<p>Enrico Sorcinelli &lt;enrico at sorcinelli&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2004 by Enrico Sorcinelli</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.1 or, at your option, any later version of Perl 5 you may have available.</p>
