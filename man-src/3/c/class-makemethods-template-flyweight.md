---
title: "Class::MakeMethods::Template::Flyweight(3)"
name: "class-makemethods-template-flyweight"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-template-flyweight/"
description: "Class::MakeMethods::Template::Flyweight – Deprecated name for InsideOut"
---

<p>Class::MakeMethods::Template::Flyweight – Deprecated name for InsideOut</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Class::MakeMethods::Template::InsideOut (
    new             =&gt; [ 'new' ]
    scalar          =&gt; [ 'foo', 'bar' ]
  );
  
  package main;
  my $obj = MyObject-&gt;new( foo =&gt; "Foozle", bar =&gt; "Bozzle" );
  print $obj-&gt;foo();            # Prints Foozle
  $obj-&gt;bar("Bamboozle");       # Sets $obj-&gt;{bar}</code></pre><h2>DESCRIPTION</h2>
<p>Earlier versions of this package included a package named Class::MakeMethods::Template::Flyweight.</p>
<p>However, in hindsight, this name was poorly chosen, as it suggests that the Flyweight object design pattern is being used, when the functionality is more akin to what's sometimes known as &quot;inside-out objects.&quot;</p>
<p>This functionality is now provided by Class::MakeMethods::Template::InsideOut, of which this is an almost-empty subclass retained to provide backwards compatibility.</p> <h2>SEE ALSO</h2>
<p>Class::MakeMethods::Template::InsideOut.</p>
