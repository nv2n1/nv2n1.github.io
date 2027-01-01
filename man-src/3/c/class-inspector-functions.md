---
title: "Class::Inspector::Functions(3)"
name: "class-inspector-functions"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-inspector-functions/"
description: "Class::Inspector::Functions – Get information about a class and its structure"
---

<p>Class::Inspector::Functions – Get information about a class and its structure</p> <h2>VERSION</h2>
<p>version 1.36</p> <h2>SYNOPSIS</h2>
<pre><code>  use Class::Inspector::Functions;
  # Class::Inspector provides a non-polluting,
  # method based interface!
  
  # Is a class installed and/or loaded
  installed( 'Foo::Class' );
  loaded( 'Foo::Class' );
  
  # Filename related information
  filename( 'Foo::Class' );
  resolved_filename( 'Foo::Class' );
  
  # Get subroutine related information
  functions( 'Foo::Class' );
  function_refs( 'Foo::Class' );
  function_exists( 'Foo::Class', 'bar' );
  methods( 'Foo::Class', 'full', 'public' );
  
  # Find all loaded subclasses or something
  subclasses( 'Foo::Class' );</code></pre><h2>DESCRIPTION</h2>
<p>Class::Inspector::Functions is a function based interface of Class::Inspector. For a thorough documentation of the available functions, please check the manual for the main module.</p> <h3>Exports</h3>
<p>The following functions are exported by default.</p>

<pre>  installed
  loaded
  filename
  functions
  methods
  subclasses
</pre>
<p>The following functions are exported only by request.</p>

<pre>  resolved_filename
  loaded_filename
  function_refs
  function_exists
</pre>
<p>All the functions may be imported using the &quot;:ALL&quot; tag.</p> <h2>SEE ALSO</h2>
<p>&lt;http://ali.as/&gt;, Class::Handle, Class::Inspector</p> <h2>AUTHOR</h2>
<p>Original author: Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Current maintainer: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Tom Wyant</p>
<p>Steffen Müller</p>
<p>Kivanc Yazan (KYZN)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2002-2019 by Adam Kennedy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
