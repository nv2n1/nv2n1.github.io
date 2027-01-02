---
title: "Class::MakeMethods::Template::Inheritable(3)"
name: "class-makemethods-template-inheritable"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-template-inheritable/"
description: "Class::MakeMethods::Template::Inheritable – Overridable data"
---

<p>Class::MakeMethods::Template::Inheritable – Overridable data</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyClass;
  use Class::MakeMethods( 'Template::Inheritable:scalar' =&gt; 'foo' );
  # We now have an accessor method for an "inheritable" scalar value
  
  MyClass-&gt;foo( 'Foozle' );   # Set a class-wide value
  print MyClass-&gt;foo();       # Retrieve class-wide value
  
  my $obj = MyClass-&gt;new(...);
  print $obj-&gt;foo();          # All instances "inherit" that value...
  
  $obj-&gt;foo( 'Foible' );      # until you set a value for an instance.
  print $obj-&gt;foo();          # This now finds object-specific value.
  ...
  
  package MySubClass;
  @ISA = 'MyClass';
  
  print MySubClass-&gt;foo();    # Initially same as superclass,
  MySubClass-&gt;foo('Foobar');  # but overridable per subclass,
  print $subclass_obj-&gt;foo(); # and shared by its instances
  $subclass_obj-&gt;foo('Fosil');# until you override them... 
  ...</code></pre><h2>DESCRIPTION</h2>
<p>The MakeMethods subclass provides accessor methods that search an inheritance tree to find a value. This allows you to set a shared or default value for a given class, and optionally override it in a subclass.</p> <h3>Standard Methods</h3>
<p>The following methods from Generic should be supported:</p>

<pre>  scalar
  string
  string_index (?)
  number
  boolean (?)
  bits (?)
  array (?)
  hash (?)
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
