---
title: "Class::MakeMethods::Template::Scalar(3)"
name: "class-makemethods-template-scalar"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-template-scalar/"
description: "Class::MakeMethods::Template::Scalar – Methods for blessed scalars"
---

<p>Class::MakeMethods::Template::Scalar – Methods for blessed scalars</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Class::MakeMethods::Template::ExternalData (
    new             =&gt; 'new',
    scalar          =&gt; 'foo',
  );
  
  package main;
  my $obj = MyObject-&gt;new( foo =&gt; "Foozle" );
  print $obj-&gt;foo();            # Prints Foozle
  $obj-&gt;foo("Bamboozle");       # Sets $$obj
  print $obj-&gt;foo();            # Prints Bamboozle</code></pre><h2>DESCRIPTION</h2>
<p>Supports the Generic object constructor and accessors meta-method types, but uses scalar refs as the underlying implementation type, so only one accessor method can be used effectively.</p> <h3>Standard Methods</h3>
<p>The following methods from Generic are all supported:</p>

<pre>  new 
  scalar
  string
  string_index 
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
<p>However, note that due to special nature of this package, all accessor methods reference the same scalar value, so setting a value with one method will overwrite the value retrieved by another.</p>
