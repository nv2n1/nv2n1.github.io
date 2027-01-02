---
title: "Rose::DB::Object::Std::Cached(3)"
name: "rose-db-object-std-cached"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-std-cached/"
description: "Rose::DB::Object::Std::Cached – Memory cached standardized object representation of a single row in a database table."
---

<p>Rose::DB::Object::Std::Cached – Memory cached standardized object representation of a single row in a database table.</p> <h2>SYNOPSIS</h2>
<pre><code>  package Category;
  use base 'Rose::DB::Object::Std::Cached';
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
  ...</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Rose::DB::Object::Std::Cached&quot; is a subclass of both Rose::DB::Object::Std and Rose::DB::Object::Cached. It simply combines the features of both classes. See the Rose::DB::Object::Std and Rose::DB::Object::Cached documentation for more information.</p> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
