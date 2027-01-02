---
title: "Class::MakeMethods::Template::Class(3)"
name: "class-makemethods-template-class"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-template-class/"
description: "Class::MakeMethods::Template::Class – Associate information with a package"
---

<p>Class::MakeMethods::Template::Class – Associate information with a package</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Class::MakeMethods::Template::Class (
    scalar          =&gt; [ 'foo' ]
  );
  
  package main;
  
  MyObject-&gt;foo('bar')
  print MyObject-&gt;foo();</code></pre><h2>DESCRIPTION</h2>
<p>These meta-methods provide access to class-specific values. They are similar to Static, except that each subclass has separate values.</p> <h3>Class:scalar</h3>
<p>Creates methods to handle a scalar variable in the declaring package.</p>
<p>See the documentation on &quot;Generic:scalar&quot; for interfaces and behaviors.</p> <h3>Class:array</h3>
<p>Creates methods to handle a array variable in the declaring package.</p>
<p>See the documentation on &quot;Generic:array&quot; for interfaces and behaviors.</p> <h3>Class:hash</h3>
<p>Creates methods to handle a hash variable in the declaring package.</p>
<p>See the documentation on &quot;Generic:hash&quot; for interfaces and behaviors.</p>
