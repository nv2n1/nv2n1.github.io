---
title: "Class::MakeMethods::Template::Ref(3)"
name: "class-makemethods-template-ref"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-template-ref/"
description: "Class::MakeMethods::Template::Ref – Universal copy and compare methods"
---

<p>Class::MakeMethods::Template::Ref – Universal copy and compare methods</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Class::MakeMethods::Template::Ref (
    'Hash:new'      =&gt; [ 'new' ],
    clone           =&gt; [ 'clone' ]
  );
  
  package main;
  my $obj = MyObject-&gt;new( foo =&gt; ["Foozle", "Bozzle"] );
  my $clone = $obj-&gt;clone();
  print $obj-&gt;{'foo'}[1];</code></pre><h2>DESCRIPTION</h2>
<p>The following types of methods are provided via the Class::MakeMethods interface:</p> <h3>clone</h3>
<p>Produce a deep copy of an instance of almost any underlying datatype.</p>
<p>Parameters:</p>
<p>init_method</p>
<p>If defined, this method is called on the new object with any arguments passed in.</p> <h3>prototype</h3>
<p>Create new instances by making a deep copy of a static prototypical instance.</p>
<p>Parameters:</p>
<p>init_method</p>
<p>If defined, this method is called on the new object with any arguments passed in.</p> <h3>compare</h3>
<p>Compare one object to another.</p>
<p><b>Templates</b></p>
<ul> <li>default <p>Three-way (sorting-style) comparison.</p> </li> <li>equals <p>Are these two objects equivalent?</p> </li> <li>identity <p>Are these two references to the exact same object?</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
<p>See Class::MakeMethods::Template for more about this family of subclasses.</p>
<p>See Class::MakeMethods::Utility::Ref for the clone and compare functions used above.</p>
