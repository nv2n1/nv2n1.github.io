---
title: "Class::MakeMethods::Template::ClassInherit(3)"
name: "class-makemethods-template-classinherit"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-template-classinherit/"
description: "Class::MakeMethods::Template::ClassInherit – Overridable class data"
---

<p>Class::MakeMethods::Template::ClassInherit – Overridable class data</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyClass;
  use Class::MakeMethods( 'Template::ClassInherit:scalar' =&gt; 'foo' );
  # We now have an accessor method for an "inheritable" scalar value
  
  package main;
  
  MyClass-&gt;foo( 'Foozle' );   # Set a class-wide value
  print MyClass-&gt;foo();       # Retrieve class-wide value
  ...
  
  package MySubClass;
  @ISA = 'MyClass';
  
  print MySubClass-&gt;foo();    # Initially same as superclass,
  MySubClass-&gt;foo('Foobar');  # but overridable per subclass/</code></pre><h2>DESCRIPTION</h2>
<p>The MakeMethods subclass provides accessor methods that search an inheritance tree to find a value. This allows you to set a shared or default value for a given class, and optionally override it in a subclass.</p> <h3>Standard Methods</h3>
<p>The following methods from Generic should all be supported:</p>

<pre>  scalar
  string
  string_index (?)
  number 
  boolean
  bits (?)
  array (*)
  hash (*)
  tiedhash (?)
  hash_of_arrays (?)
  object (?)
  instance (?)
  array_of_objects (?)
  code (?)
  code_or_scalar (?)
</pre>
<p>See Class::MakeMethods::Template::Generic for the interfaces and behaviors of these method types.</p>
<p>The items marked with a * above are specifically defined in this package, whereas the others are formed automatically by the interaction of this package's generic settings with the code templates provided by the Generic superclass.</p>
<p>The items marked with a ? above have not been tested sufficiently; please inform the author if they do not function as you would expect.</p> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
<p>See Class::MakeMethods::Template for more about this family of subclasses.</p>
<p>See Class::MakeMethods::Template::Generic for information about the various accessor interfaces subclassed herein.</p>
<p>If you just need scalar accessors, see Class::Data::Inheritable for a very elegant and efficient implementation.</p>
