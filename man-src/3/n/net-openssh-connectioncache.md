---
title: "Net::OpenSSH::ConnectionCache(3)"
name: "net-openssh-connectioncache"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-openssh-connectioncache/"
description: "Net::OpenSSH::ConnectionCache – cache and reuse SSH connections transparently"
---

<p>Net::OpenSSH::ConnectionCache – cache and reuse SSH connections transparently</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::OpenSSH;
  use Net::OpenSSH::ConnectionCache;
  for (1..10) {
    my $ssh = Net::OpenSSH-&gt;new($host);
    $ssh-&gt;system("$cmd $_");
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module installs a $Net::OpenSSH::FACTORY hook implementing a SSH connection caching scheme.</p>
<p>$Net::OpenSSH::ConnectionCache::MAX_SIZE controls the cache size. Once as many connections are allocated, the module will try to free any of them before allocating a new one.</p>
<p>The function &quot;clean_cache&quot; makes the module forget (and close) all the cached connections:</p>

<pre>  Net::OpenSSH::ConnectionCache::clean_cache();
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2011, 2014 by Salvador Fandiño (sfandino@yahoo.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p>
