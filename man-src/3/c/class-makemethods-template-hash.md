---
title: "Class::MakeMethods::Template::Hash(3)"
name: "class-makemethods-template-hash"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-template-hash/"
description: "Class::MakeMethods::Template::Hash – Method interfaces for hash-based objects"
---

<p>Class::MakeMethods::Template::Hash – Method interfaces for hash-based objects</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Class::MakeMethods::Template::Hash (
    new             =&gt; [ 'new' ],
    scalar          =&gt; [ 'foo', 'bar' ]
  );
  
  package main;
  my $obj = MyObject-&gt;new( foo =&gt; "Foozle", bar =&gt; "Bozzle" );
  print $obj-&gt;foo();
  $obj-&gt;bar("Bamboozle");</code></pre><h2>DESCRIPTION</h2>
<p>These meta-methods create and access values within blessed hash objects.</p>
<p><b>Common Parameters</b>: The following parameters are defined for Hash meta-methods.</p>
<dl> 
<dt>hash_key</dt> 
<dd>The hash key to use when retrieving values from each hash instance. Defaults to '*', the name of the meta-method. <p>Changing this allows you to change an accessor method name to something other than the name of the hash key used to retrieve its value.</p> <p>Note that this parameter is not portable to the other implementations, such as Global or InsideOut.</p> <p>You can take advantage of parameter expansion to define methods whose hash key is composed of the defining package's name and the individual method name, such as &quot;$self-&gt;{<i>MyObject</i>-<i>foo</i>}&quot;:</p>  <pre>      'hash_key' =&gt; '*{target_class}-*{name}'
    </pre> </dd>
</dl>
<p><b>Common Behaviors</b></p>
<dl> 
<dt>Behavior: delete</dt> 
<dd>Deletes the named key and associated value from the current hash instance.</dd>
</dl> <h3>Standard Methods</h3>
<p>The following methods from Generic are all supported:</p>

<pre>  new
  scalar
  string
  string_index
  number 
  boolean
  bits (*)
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
<p>The items marked with a * above are specifically defined in this package, whereas the others are formed automatically by the interaction of this package's generic settings with the code templates provided by the Generic superclass.</p> <h3>struct</h3>
<pre>  struct =&gt; [ qw / foo bar baz / ];
</pre>
<p>Creates methods for setting, checking and clearing values which are stored by position in an array. All the slots created with this meta-method are stored in a single array.</p>
<p>The argument to struct should be a string or a reference to an array of strings. For each string meta-method x, it defines two methods: <i>x</i> and <i>clear_x</i>. x returns the value of the x-slot. If called with an argument, it first sets the x-slot to the argument. clear_x sets the slot to undef.</p>
<p>Additionally, struct defines three class method: <i>struct</i>, which returns a list of all of the struct values, <i>struct_fields</i>, which returns a list of all the slots by name, and <i>struct_dump</i>, which returns a hash of the slot-name/slot-value pairs.</p> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
<p>See Class::MakeMethods::Template for more about this family of subclasses.</p>
<p>See Class::MakeMethods::Template::Generic for information about the various accessor interfaces subclassed herein.</p>
