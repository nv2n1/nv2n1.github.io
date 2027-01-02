---
title: "Class::MakeMethods::Template::Struct(3)"
name: "class-makemethods-template-struct"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-template-struct/"
description: "Class::MakeMethods::Template::Struct – Deprecated name for Array"
---

<p>Class::MakeMethods::Template::Struct – Deprecated name for Array</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Class::MakeMethods::Template::Array (
    new             =&gt; [ 'new' ]
    scalar          =&gt; [ 'foo', 'bar' ]
  );
  
  package main;
  my $obj = MyObject-&gt;new( foo =&gt; "Foozle", bar =&gt; "Bozzle" );
  print $obj-&gt;foo();            # Prints Foozle
  $obj-&gt;bar("Bamboozle");       # Sets $obj-&gt;[1]</code></pre><h2>DESCRIPTION</h2>
<p>Earlier versions of this package included a package named Class::MakeMethods::Template::Struct.</p>
<p>However, in hindsight, this name was poorly chosen, as it suggests some connection to C-style structs, where the behavior implemented more simply parallels the functionality of Template::Hash and the other Generic subclasses.</p>
<p>This functionality is now provided by Class::MakeMethods::Template::Array, of which this is an empty subclass retained to provide backwards compatibility.</p> <h2>SEE ALSO</h2>
<p>Class::MakeMethods::Template::Array.</p>
