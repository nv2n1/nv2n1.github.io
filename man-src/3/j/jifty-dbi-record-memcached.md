---
title: "Jifty::DBI::Record::Memcached(3)"
name: "jifty-dbi-record-memcached"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-record-memcached/"
description: "Jifty::DBI::Record::Memcached – records with caching behavior"
---

<p>Jifty::DBI::Record::Memcached – records with caching behavior</p> <h2>SYNOPSIS</h2>
<pre><code>  package Myrecord;
  use base qw/Jifty::DBI::Record::Memcached/;</code></pre><h2>DESCRIPTION</h2>
<p>This module subclasses the main Jifty::DBI::Record package to add a caching layer.</p>
<p>The public interface remains the same, except that records which have been loaded in the last few seconds may be reused by subsequent get or load methods without retrieving them from the database.</p> <h2>METHODS</h2> <h3>load_from_hash</h3>
<p>Overrides the implementation from Jifty::DBI::Record to add support for caching.</p> <h3>load_by_cols</h3>
<p>Overrides the implementation from Jifty::DBI::Record to add support for caching.</p> <h3>_cache_config</h3>
<p>You can override this method to change the duration of the caching from the default of 5 seconds.</p>
<p>For example, to cache records for up to 30 seconds, add the following method to your class:</p>

<pre>  sub _cache_config {
      { 'cache_for_sec' =&gt; 30 }
  }
</pre> <h3>memcached_config</h3>
<p>Returns a hash containing arguments to pass to Cache::Memcached during construction. The defaults are like:</p>

<pre>  (
      services =&gt; [ '127.0.0.1:11211' ],
      debug    =&gt; 0,
  )
</pre>
<p>You may want to override this method if you want a customized cache configuration:</p>

<pre>  sub memcached_config {
      (
          servers =&gt; [ '10.0.0.15:11211', '10.0.0.15:11212',
                       '10.0.0.17:11211', [ '10.0.0.17:11211', 3 ] ],
          debug   =&gt; 0,
          compress_threshold =&gt; 10_000,
      );
  }
</pre> <h3>cache_key_prefix</h3>
<p>Returns the prefix we should prepend to all cache keys. If you're using one memcached for multiple applications, you want this to be different for each application or they might end up mingling data.</p> <h2>AUTHOR</h2>
<p>Matt Knopp &lt;mhat@netlag.com&gt;</p> <h2>SEE ALSO</h2>
<p>Jifty::DBI, Jifty::DBI::Record</p>
