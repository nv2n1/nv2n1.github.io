---
title: "Class::MakeMethods::Template::Global(3)"
name: "class-makemethods-template-global"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-template-global/"
description: "Class::MakeMethods::Template::Global – Method that are not instance-dependent"
---

<p>Class::MakeMethods::Template::Global – Method that are not instance-dependent</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Class::MakeMethods::Template::Global (
    scalar          =&gt; [ 'foo' ]
  );
  
  package main;
  MyObject-&gt;foo('bar')
  print MyObject-&gt;foo();
  ...
  print $my_instance-&gt;foo(); # same thing</code></pre><h2>DESCRIPTION</h2>
<p>These meta-methods access values that are shared across all instances of your object in your process. For example, a hash_scalar meta-method will be able to store a different value for each hash instance you call it on, but a static_scalar meta-method will return the same value for any instance it's called on, and setting it from any instance will change the value that all other instances see.</p>
<p><b>Common Parameters</b>: The following parameters are defined for Static meta-methods.</p>
<dl> 
<dt>data</dt> 
<dd>The shared value.</dd>
</dl> <h3>Standard Methods</h3>
<p>The following methods from Generic should be supported:</p>

<pre>  scalar
  string
  number 
  boolean
  bits (?)
  array
  hash
  tiedhash (?)
  hash_of_arrays (?)
  object
  instance
  array_of_objects (?)
  code
  code_or_scalar (?)
</pre>
<p>See Class::MakeMethods::Template::Generic for the interfaces and behaviors of these method types.</p>
<p>The items marked with a ? above have not been tested sufficiently; please inform the author if they do not function as you would expect.</p> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
<p>See Class::MakeMethods::Template for more about this family of subclasses.</p>
<p>See Class::MakeMethods::Template::Generic for information about the various accessor interfaces subclassed herein.</p>
