---
title: "Jifty::DBI::Record::Cachable(3)"
name: "jifty-dbi-record-cachable"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-record-cachable/"
description: "Jifty::DBI::Record::Cachable – records with caching behavior"
---

<p>Jifty::DBI::Record::Cachable – records with caching behavior</p> <h2>SYNOPSIS</h2>
<pre><code>  package Myrecord;
  use base qw/Jifty::DBI::Record::Cachable/;</code></pre><h2>DESCRIPTION</h2>
<p>This module subclasses the main Jifty::DBI::Record package to add a caching layer.</p>
<p>The public interface remains the same, except that records which have been loaded in the last few seconds may be reused by subsequent fetch or load methods without retrieving them from the database.</p> <h2>METHODS</h2> <h3>flush_cache</h3>
<p>This class method flushes the _global_ Jifty::DBI::Record::Cachable cache. All caches are immediately expired.</p> <h3>_flush_key_cache</h3>
<p>Blow away this record type's key cache</p> <h3>load_from_hash</h3>
<p>Overrides the implementation from Jifty::DBI::Record to add caching.</p> <h3>load_by_cols</h3>
<p>Overrides the implementation from Jifty::DBI::Record to add caching.</p> <h3>_cache_config</h3>
<p>You can override this method to change the duration of the caching from the default of 5 seconds.</p>
<p>For example, to cache records for up to 30 seconds, add the following method to your class:</p>

<pre>  sub _cache_config {
      { 'cache_for_sec' =&gt; 30 }
  }
</pre> <h2>AUTHOR</h2>
<p>Matt Knopp &lt;mhat@netlag.com&gt;</p> <h2>SEE ALSO</h2>
<p>Jifty::DBI, Jifty::DBI::Record</p>
