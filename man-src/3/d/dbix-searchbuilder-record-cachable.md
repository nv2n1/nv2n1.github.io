---
title: "DBIx::SearchBuilder::Record::Cachable(3)"
name: "dbix-searchbuilder-record-cachable"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-searchbuilder-record-cachable/"
description: "DBIx::SearchBuilder::Record::Cachable – Records with caching behavior"
---

<p>DBIx::SearchBuilder::Record::Cachable – Records with caching behavior</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyRecord;
  use base qw/DBIx::SearchBuilder::Record::Cachable/;</code></pre><h2>DESCRIPTION</h2>
<p>This module subclasses the main DBIx::SearchBuilder::Record package to add a caching layer.</p>
<p>The public interface remains the same, except that records which have been loaded in the last few seconds may be reused by subsequent fetch or load methods without retrieving them from the database.</p> <h2>METHODS</h2> <h3>FlushCache</h3>
<p>This class method flushes the _global_ DBIx::SearchBuilder::Record::Cachable cache. All caches are immediately expired.</p> <h3>_FlushKeyCache</h3>
<p>Blow away this record type's key cache</p> <h3>_CacheConfig</h3>
<p>You can override this method to change the duration of the caching from the default of 5 seconds.</p>
<p>For example, to cache records for up to 30 seconds, add the following method to your class:</p>

<pre>  sub _CacheConfig {
      { 'cache_for_sec' =&gt; 30 }
  }
</pre>
