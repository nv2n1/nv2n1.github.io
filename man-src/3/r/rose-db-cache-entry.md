---
title: "Rose::DB::Cache::Entry(3)"
name: "rose-db-cache-entry"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-cache-entry/"
description: "Rose::DB::Cache::Entry – A cache entry for use with Rose::DB::Cache objects."
---

<p>Rose::DB::Cache::Entry – A cache entry for use with Rose::DB::Cache objects.</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::DB::Cache::Entry;
  use base 'Rose::DB::Cache::Entry';
  ...
  package My::DB::Cache;
  use base 'Rose::DB::Cache';
  use My::DB::Cache::Entry;
  __PACKAGE__-&gt;entry_class('My::DB::Cache::Entry');
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Rose::DB::Cache::Entry provides both an API and a default implementation of a cache entry for use with Rose::DB::Cache objects. A Rose::DB::Cache-derived class uses Rose::DB::Cache::Entry-derived objects to store cache entries.</p>
<p>The default implementation includes attributes for storing the cache key, the cached Rose::DB-derived object itself, and some boolean flags. Subclasses can add new attributes as desired.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt><b>new PARAMS</b></dt> 
<dd>Constructs a new Rose::DB::Cache::Entry object based on PARAMS, where PARAMS are name/value pairs. Any object method is a valid parameter name.</dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>created_during_apache_startup [BOOL]</b></dt> 
<dd>Get or set a boolean value indicating whether or not the db object this cache entry contains was created while the apache server was starting up.</dd> 
<dt><b>db [DB]</b></dt> 
<dd>Get or set the Rose::DB-derived object stored in this cache entry.</dd> 
<dt><b>key [KEY]</b></dt> 
<dd>Get or set the cache key for this entry.</dd> 
<dt><b>prepared [BOOL]</b></dt> 
<dd>Get or set a boolean value indicating whether or not a cache entry is &quot;prepared.&quot; The interpretation of this flag is up to the Rose::DB::Cache-derived class that uses this entry class.</dd> 
<dt><b>is_prepared</b></dt> 
<dd>Returns true if prepared is true, false otherwise.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
