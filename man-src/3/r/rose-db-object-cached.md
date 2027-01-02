---
title: "Rose::DB::Object::Cached(3)"
name: "rose-db-object-cached"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-cached/"
description: "Rose::DB::Object::Cached – Memory cached object representation of a single row in a database table."
---

<p>Rose::DB::Object::Cached – Memory cached object representation of a single row in a database table.</p> <h2>SYNOPSIS</h2>
<pre><code>  package Category;
  use base 'Rose::DB::Object::Cached';
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table =&gt; 'categories',
    columns =&gt;
    [
      id          =&gt; { type =&gt; 'int', primary_key =&gt; 1 },
      name        =&gt; { type =&gt; 'varchar', length =&gt; 255 },
      description =&gt; { type =&gt; 'text' },
    ],
    unique_key =&gt; 'name',
  );
  ...
  $cat1 = Category-&gt;new(id   =&gt; 123,
                        name =&gt; 'Art');
  $cat1-&gt;save or die $category-&gt;error;
  $cat2 = Category-&gt;new(id =&gt; 123);
  # This will load from the memory cache, not the database
  $cat2-&gt;load or die $cat2-&gt;error; 
  # $cat2 is the same object as $cat1
  print "Yep, cached"  if($cat1 eq $cat2);
  # No, really, it's the same object
  $cat1-&gt;name('Blah');
  print $cat2-&gt;name; # prints "Blah"
  # The object cache supports time-based expiration
  Category-&gt;cached_objects_expire_in('15 minutes');
  $cat1 = Category-&gt;new(id =&gt; 123);
  $cat1-&gt;save or $cat1-&gt;die;
  $cat1-&gt;load; # loaded from cache
  $cat2 = Category-&gt;new(id =&gt; 123);
  $cat2-&gt;load; # loaded from cache
  &lt;15 minutes pass&gt;
  $cat3 = Category-&gt;new(id =&gt; 123);
  $cat3-&gt;load; # NOT loaded from cache
  ...</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Rose::DB::Object::Cached&quot; is a subclass of Rose::DB::Object that is backed by a write-through memory cache. Whenever an object is loaded from or saved to the database, it is cached in memory. Any subsequent attempt to load an object of the same class with the same primary key or unique key value(s) will give you the cached object instead of loading from the database.</p>
<p>This means that <i>modifications to an object will also modify all other objects in memory that have the same primary key.</i> The synopsis above highlights this fact.</p>
<p>This class is most useful for encapsulating &quot;read-only&quot; rows, or other data that is updated very infrequently. In the &quot;Category&quot; example above, it would be inefficient to repeatedly load category information in a long-running process (such as a mod_perl Apache web server) if that information changes infrequently.</p>
<p>The memory cache can be cleared for an individual object or all objects of the same class. There is also support for simple time-based cache expiration. See the clear_object_cache and cached_objects_expire_in methods for more information.</p>
<p>Only the methods that are overridden or otherwise behaviorally modified are documented here. See the Rose::DB::Object documentation for the rest.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>cached_objects_expire_in [DURATION]</b></dt> 
<dd>This method controls the expiration of cached objects. <p>If called with no arguments, the cache expiration limit in seconds is returned. If passed a DURATION, the cache expiration is set. Valid formats for DURATION are in the form &quot;NUMBER UNIT&quot; where NUMBER is a positive number and UNIT is one of the following:</p>  <pre>    s sec secs second seconds
    m min mins minute minutes
    h hr hrs hour hours
    d day days
    w wk wks week weeks
    y yr yrs year years
    </pre> <p>All formats of the DURATION argument are converted to seconds. Days are exactly 24 hours, weeks are 7 days, and years are 365 days.</p> <p>If an object was read from the database the specified number of seconds ago or earlier, it is purged from the cache and reloaded from the database the next time it is loaded.</p> <p>A cached_objects_expire_in value of undef or zero means that nothing will ever expire from the object cache. This is the default.</p> </dd> 
<dt><b>clear_object_cache</b></dt> 
<dd>Clear the memory cache for all objects of this class.</dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>delete [PARAMS]</b></dt> 
<dd>This method works like the delete method from Rose::DB::Object except that it also calls the forget method if the object was deleted successfully or did not exist in the first place.</dd> 
<dt><b>forget</b></dt> 
<dd>Delete the current object from the memory cache.</dd> 
<dt><b>load [PARAMS]</b></dt> 
<dd>Load an object based on either a primary key or a unique key. <p>If the object exists in the memory cache, the current object &quot;becomes&quot; the cached object. See the synopsis or description above for more information.</p> <p>If the object is not in the memory cache, it is loaded from the database. If the load succeeds, it is also written to the memory cache.</p> <p>PARAMS are name/value pairs, and are optional. Valid parameters are:</p> </dd>
</dl> <dl> 
<dt><b>refresh</b></dt> 
<dd>If set to a true value, then the data is always loaded from the database rather than from the memory cache. If the load succeeds, the object replaces whatever was in the cache. If it fails, the cache is not modified.</dd>
</dl> <p>Returns true if the object was loaded successfully, false if the row could not be loaded or did not exist in the database. The true value returned on success will be the object itself. If the object overloads its boolean value such that it is not true, then a true value will be returned instead of the object itself.</p> <dl> 
<dt><b>insert [PARAMS]</b></dt> 
<dd>This method does the same thing as the Rose::DB::Object method of the same name, except that it also saves the object to the memory cache if the insert succeeds. If it fails, the memory cache is not modified.</dd> 
<dt><b>remember</b></dt> 
<dd>Save the current object to the memory cache <i>without</i> saving it to the database as well. Objects are cached based on their primary key values and all their unique key values.</dd> 
<dt><b>remember_all [PARAMS]</b></dt> 
<dd>Load and remember all objects from this table, optionally filtered by PARAMS which can be any valid Rose::DB::Object::Manager-&gt;<b>get_objects()</b> parameters. Remembered objects will replace any previously cached objects with the same keys.</dd> 
<dt><b>remember_by_primary_key [PARAMS]</b></dt> 
<dd>Save the current object to the memory cache <i>without</i> saving it to the database as well. The object will be cached based on its primary key value <i>only</i>. This is unlike the remeber method which caches objects based on their primary key values and all their unique key values.</dd> 
<dt><b>save [PARAMS]</b></dt> 
<dd>This method does the same thing as the Rose::DB::Object method of the same name, except that it also saves the object to the memory cache if the save succeeds. If it fails, the memory cache is not modified.</dd> 
<dt><b>update [PARAMS]</b></dt> 
<dd>This method does the same thing as the Rose::DB::Object method of the same name, except that it also saves the object to the memory cache if the update succeeds. If it fails, the memory cache is not modified.</dd>
</dl> <h2>RESERVED METHODS</h2>
<p>In addition to the reserved methods listed in the Rose::DB::Object documentation, the following method names are also reserved for objects that inherit from this class:</p>

<pre>    cached_objects_expire_in
    clear_object_cache
    forget
    remember
    remember_all
    remember_by_primary_key
</pre>
<p>If you have a column with one of these names, you must alias it. See the Rose::DB::Object documentation for more information on column aliasing and reserved methods.</p> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
