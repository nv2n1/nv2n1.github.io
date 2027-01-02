---
title: "Class::MakeMethods::Template::ClassVar(3)"
name: "class-makemethods-template-classvar"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-template-classvar/"
description: "Class::MakeMethods::Template::ClassVar – Static methods with subclass variation"
---

<p>Class::MakeMethods::Template::ClassVar – Static methods with subclass variation</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Class::MakeMethods::Template::ClassVar (
    scalar          =&gt; [ 'foo' ]
  );
  
  package main;
  MyObject-&gt;foo('bar')
  print MyObject-&gt;foo();
  $MyObject::foo = 'bazillion';
  print MyObject-&gt;foo();</code></pre><h2>DESCRIPTION</h2>
<p>These meta-methods provide access to package (class global) variables, with the package determined at run-time.</p>
<p>This is basically the same as the PackageVar meta-methods, except that PackageVar methods find the named variable in the package that defines the method, while ClassVar methods use the package the object is blessed into. As a result, subclasses will each store a distinct value for a ClassVar method, but will share the same value for a PackageVar or Static method.</p>
<p><b>Common Parameters</b>: The following parameters are defined for ClassVar meta-methods.</p>
<dl> 
<dt>variable</dt> 
<dd>The name of the variable to store the value in. Defaults to the same name as the method.</dd>
</dl> <h3>Standard Methods</h3>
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
<p>The items marked with a ? above have not been tested sufficiently; please inform the author if they do not function as you would expect.</p> <h3>vars</h3>
<p>This rewrite rule converts package variable names into ClassVar methods of the equivalent data type.</p>
<p>Here's an example declaration:</p>

<pre>  package MyClass;
  
  use Class::MakeMethods::Template::ClassVar (
    vars =&gt; '$VERSION @ISA'
  );
</pre>
<p>MyClass now has methods that get and set the contents of its $MyClass::VERSION and @MyClass::ISA package variables:</p>

<pre>  MyClass-&gt;VERSION( 2.4 );
  MyClass-&gt;push_ISA( 'Exporter' );
</pre>
<p>Subclasses can use these methods to adjust their own variables:</p>

<pre>  package MySubclass;
  MySubclass-&gt;MyClass::push_ISA( 'MyClass' );
  MySubclass-&gt;VERSION( 1.0 );
</pre>
