---
title: "Rose::DB::Object::MakeMethods::Std(3)"
name: "rose-db-object-makemethods-std"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-makemethods-std/"
description: "Rose::DB::Object::MakeMethods::Std – Create object methods related to Rose::DB::Object::Std-derived objects."
---

<p>Rose::DB::Object::MakeMethods::Std – Create object methods related to Rose::DB::Object::Std-derived objects.</p> <h2>SYNOPSIS</h2>
<pre><code>  package Category;
  our @ISA = qw(Rose::DB::Object::Std);
  ...
  package Color;
  our @ISA = qw(Rose::DB::Object::Std);
  ...
  package Product;
  our @ISA = qw(Rose::DB::Object);
  ...
  use Rose::DB::Object::MakeMethods::Std
  (
    object_by_id =&gt; 
    [
      color =&gt; { class =&gt; 'Color' },
      category =&gt; 
      {
        class     =&gt; 'Category',
        id_method =&gt; 'cat_id',
        share_db  =&gt; 0,
      },
    ],
  );
  ...
  $prod = Product-&gt;new(...);
  $color = $prod-&gt;color;
  # $prod-&gt;color call is roughly equivalent to:
  #
  # $color = Color-&gt;new(id =&gt; $prod-&gt;color_id, 
  #                     db =&gt; $prod-&gt;db);
  # $ret = $color-&gt;load;
  # return $ret  unless($ret);
  # return $color;
  $cat = $prod-&gt;category;
  # $prod-&gt;category call is roughly equivalent to:
  #
  # $cat = Category-&gt;new(id =&gt; $prod-&gt;cat_id);
  # $ret = $cat-&gt;load;
  # return $ret  unless($ret);
  # return $cat;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Rose::DB::Object::MakeMethods::Std&quot; creates methods related to Rose::DB::Object::Std-derived objects. It inherits from Rose::Object::MakeMethods. See the Rose::Object::MakeMethods documentation to learn about the interface. The method types provided by this module are described below.</p>
<p>All method types defined by this module are designed to work with objects that are subclasses of (or otherwise conform to the interface of) Rose::DB::Object. In particular, the object is expected to have a &quot;db&quot; method that returns a Rose::DB-derived object. See the Rose::DB::Object::Std documentation for more details.</p> <h2>METHODS TYPES</h2>
<dl> 
<dt><b>object_by_id</b></dt> 
<dd>Create a get/set methods for a single Rose::DB::Object::Std-derived object loaded based on a primary key stored in an attribute of the current object.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt>&quot;class&quot;</dt> 
<dd>The name of the Rose::DB::Object::Std-derived class of the object to be loaded. This option is required.</dd> 
<dt>&quot;hash_key&quot;</dt> 
<dd>The key inside the hash-based object to use for the storage of the object. Defaults to the name of the method.</dd> 
<dt>&quot;id_method&quot;</dt> 
<dd>The name of the method that contains the primary key of the object to be loaded. Defaults to the method name concatenated with &quot;_id&quot;.</dd> 
<dt>&quot;interface&quot;</dt> 
<dd>Choose the interface. The only current interface is &quot;get_set&quot;, which is the default.</dd> 
<dt>&quot;share_db&quot;</dt> 
<dd>If true, the &quot;db&quot; attribute of the current object is shared with the object loaded. Defaults to true.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Creates a method that will attempt to create and load a Rose::DB::Object::Std-derived object based on a primary key stored in an attribute of the current object. <p>If passed a single argument of undef, the &quot;hash_key&quot; used to store the object is set to undef. Otherwise, the argument is assumed to be an object of type &quot;class&quot; and is assigned to &quot;hash_key&quot; after having its primary key set to the corresponding value in the current object.</p> <p>If called with no arguments and the &quot;hash_key&quot; used to store the object is defined, the object is returned. Otherwise, the object is created and loaded.</p> <p>The load may fail for several reasons. The load will not even be attempted if the primary key attribute in the current object is undefined. Instead, undef will be returned. If the call to the newly created object's &quot;load&quot; method returns false, that false value is returned.</p> <p>If the load succeeds, the object is returned.</p> </dd>
</dl>  <p>Example:</p>

<pre>    package Category;
    our @ISA = qw(Rose::DB::Object::Std);
    ...
    package Color;
    our @ISA = qw(Rose::DB::Object::Std);
    ...
    package Product;
    our @ISA = qw(Rose::DB::Object);
    ...
    use Rose::DB::Object::MakeMethods::Std
    (
      object_by_id =&gt; 
      [
        color =&gt; { class =&gt; 'Color' },
        category =&gt; 
        {
          class     =&gt; 'Category',
          id_method =&gt; 'cat_id',
          share_db  =&gt; 0,
        },
      ],
    );
    ...
    $prod = Product-&gt;new(...);
    $color = $prod-&gt;color;
    # $prod-&gt;color call is roughly equivalent to:
    #
    # $color = Color-&gt;new(id =&gt; $prod-&gt;color_id, 
    #                     db =&gt; $prod-&gt;db);
    # $ret = $color-&gt;load;
    # return $ret  unless($ret);
    # return $color;
    $cat = $prod-&gt;category;
    # $prod-&gt;category call is roughly equivalent to:
    #
    # $cat = Category-&gt;new(id =&gt; $prod-&gt;cat_id);
    # $ret = $cat-&gt;load;
    # return $ret  unless($ret);
    # return $cat;
</pre> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
