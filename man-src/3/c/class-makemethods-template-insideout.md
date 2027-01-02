---
title: "Class::MakeMethods::Template::InsideOut(3)"
name: "class-makemethods-template-insideout"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-template-insideout/"
description: "Class::MakeMethods::Template::InsideOut – External data"
---

<p>Class::MakeMethods::Template::InsideOut – External data</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Class::MakeMethods::Template::InsideOut (
    scalar          =&gt; [ 'foo', 'bar' ]
  );
  sub new { ... }
  
  package main;
  my $obj = MyObject-&gt;new( foo =&gt; "Foozle", bar =&gt; "Bozzle" );
  print $obj-&gt;foo();            # Prints Foozle
  $obj-&gt;bar("Bamboozle");       # Sets $obj's bar value</code></pre><h2>DESCRIPTION</h2>
<p>Supports the Generic object constructor and accessors meta-method types, but accepts any object as the underlying implementation type, with member data stored in external indices.</p>
<p>Each method stores the values associated with various objects in an hash keyed by the object's stringified identity. Since that hash is accessible only from the generated closures, it is impossible for foreign code to manipulate those values except through the method interface.</p>
<p>A DESTROY method is installed to remove data for expired objects from the various hashes. (If the DESTROY method is not called, your program will not release this data and memory will be wasted.)</p>
<p><b>Common Parameters</b>: The following parameters are defined for InsideOut meta-methods.</p>
<dl> 
<dt>data</dt> 
<dd>An auto-vivified reference to a hash to be used to store the values for each object.</dd>
</dl>
<p>Note that using InsideOut meta-methods causes the installation of a DESTROY method in the calling class, which deallocates data for each instance when it is discarded.</p>
<p>NOTE: This needs some more work to properly handle inheritance.</p> <h3>Standard Methods</h3>
<p>The following methods from Generic are all supported:</p>

<pre>  scalar
  string
  string_index *
  number 
  boolean
  bits 
  array
  hash
  tiedhash
  hash_of_arrays
  object
  instance
  array_of_objects
  code
  code_or_scalar
</pre>
<p>See Class::MakeMethods::Template::Generic for the interfaces and behaviors of these method types.</p>
<p>The items marked with a * above are specifically defined in this package, whereas the others are formed automatically by the interaction of this package's generic settings with the code templates provided by the Generic superclass.</p> <h3>boolean_index</h3>
<pre>  boolean_index =&gt; [ qw / foo bar baz / ]
</pre>
<p>Like InsideOut:boolean, boolean_index creates x, set_x, and clear_x methods. However, it also defines a class method find_x which returns a list of the objects which presently have the x-flag set to true.</p>
<p>Note that to free items from memory, you must clear these bits!</p>
