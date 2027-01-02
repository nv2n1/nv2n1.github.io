---
title: "Class::MakeMethods::Template::ClassName(3)"
name: "class-makemethods-template-classname"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-template-classname/"
description: "Class::MakeMethods::Template::ClassName – Access object's class"
---

<p>Class::MakeMethods::Template::ClassName – Access object's class</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Class::MakeMethods::Template::ClassName (
    subclass_name =&gt; [ 'type' ]
  );
  ...
  package main;
  my $object = MyObject-&gt;new;
  $object-&gt;type('Foo')
  # reblesses object to MyObject::Foo subclass
  print $object-&gt;type();
  # prints "Foo".</code></pre><h2>DESCRIPTION</h2>
<p>These method types access or change information about the class an object is associated with.</p> <h3>class_name</h3>
<p>Called without arguments, returns the class name.</p>
<p>If called with an argument, reblesses object into that class. If the class doesn't already exist, it will be created.</p> <h3>subclass_name</h3>
<p>Called without arguments, returns the subclass name.</p>
<p>If called with an argument, reblesses object into that subclass. If the subclass doesn't already exist, it will be created.</p>
<p>The subclass name is written as follows:</p>
<ul> <li>if it's the original, defining class: empty</li> <li>if its a a package within the namespace of the original: the distinguishing name within that namespace, without leading &quot;::&quot;</li> <li>if it's a package elsewhere: the full name with leading &quot;::&quot;</li>
</ul> <h3>static_hash_classname</h3>
<p>Provides a shared hash mapping keys to class names.</p>

<pre>  class_registry =&gt; [ qw/ foo / ]
</pre>
<p>Takes a single string or a reference to an array of strings as its argument. For each string, creates a new anonymous hash and associated accessor methods that will map scalar values to classes in the calling package's subclass hierarchy.</p>
<p>The accessor methods provide an interface to the hash as illustrated below. Note that several of these functions operate quite differently depending on the number of arguments passed, or the context in which they are called.</p>
<dl> 
<dt>@indexes = $class_or_ref-&gt;x;</dt> 
<dd>Returns the scalar values that are indexes associated with this class, or the class of this object.</dd> 
<dt>$class = $class_or_ref-&gt;x( $index );</dt> 
<dd>Returns the class name associated with the provided index value.</dd> 
<dt>@classes = $class_or_ref-&gt;x( @indexes );</dt> 
<dd>Returns the associated classes for each index in order.</dd> 
<dt>@all_indexes = $class_or_ref-&gt;x_keys;</dt> 
<dd>Returns a list of the indexes defined for this registry.</dd> 
<dt>@all_classes = $class_or_ref-&gt;x_values;</dt> 
<dd>Returns a list of the classes associated with this registry.</dd> 
<dt>@all_classes = $class_or_ref-&gt;unique_x_values;</dt> 
<dd>Returns a list of the classes associated with this registry, with no more than one occurrence of any value.</dd> 
<dt>%mapping = $class_or_ref-&gt;x_hash;</dt> 
<dd>Return the key-value pairs used to store this attribute</dd> 
<dt>$mapping_ref = $class_or_ref-&gt;x_hash;</dt> 
<dd>Returns a reference to the hash used for the mapping.</dd> 
<dt>$class_or_ref-&gt;add_x( @indexes );</dt> 
<dd>Adds an entry in the hash for each of the provided indexes, mapping it to this class, or the class of this object.</dd> 
<dt>$class_or_ref-&gt;clear_x;</dt> 
<dd>Removes those entries from the hash whose values are this class, or the class of this object.</dd> 
<dt>$class_or_ref-&gt;clear_xs( @indexes );</dt> 
<dd>Remove all entries from the hash.</dd>
</dl> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
<p>See Class::MakeMethods::Template for information about this family of subclasses.</p>
