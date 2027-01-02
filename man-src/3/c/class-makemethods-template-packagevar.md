---
title: "Class::MakeMethods::Template::PackageVar(3)"
name: "class-makemethods-template-packagevar"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-template-packagevar/"
description: "Class::MakeMethods::Template::PackageVar – Static methods with global variables"
---

<p>Class::MakeMethods::Template::PackageVar – Static methods with global variables</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Class::MakeMethods::Template::PackageVar (
    scalar          =&gt; [ 'foo' ]
  );
  
  package main;
  MyObject-&gt;foo('bar')
  print MyObject-&gt;foo();
  $MyObject::foo = 'bazillion';
  print MyObject-&gt;foo();</code></pre><h2>DESCRIPTION</h2>
<p>These meta-methods provide access to package (class global) variables. These are essentially the same as the Static meta-methods, except that they use a global variable in the declaring package to store their values.</p>
<p><b>Common Parameters</b>: The following parameters are defined for PackageVar meta-methods.</p>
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
<p>The items marked with a ? above have not been tested sufficiently; please inform the author if they do not function as you would expect.</p> <h3>PackageVar:vars</h3>
<p>This rewrite rule converts package variable names into PackageVar methods of the equivalent data type.</p>
<p>Here's an example declaration:</p>

<pre>  package MyClass;
  
  use Class::MakeMethods::Template::PackageVar (
    vars =&gt; '$DEBUG %Index'
  );
</pre>
<p>MyClass now has methods that get and set the contents of its $MyClass::DEBUG and %MyClass::Index package variables:</p>

<pre>  MyClass-&gt;DEBUG( 1 );
  MyClass-&gt;Index( 'foo' =&gt; 'bar' );
</pre>
