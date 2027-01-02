---
title: "Declare::Constraints::Simple::Library::OO(3)"
name: "declare-constraints-simple-library-oo"
section: "3"
letter: "d"
url: "/docs/linux/man/3-declare-constraints-simple-library-oo/"
description: "Declare::Constraints::Simple::Library::OO – OO Constraints"
---

<p>Declare::Constraints::Simple::Library::OO – OO Constraints</p> <h2>SYNOPSIS</h2>
<pre><code>  # accept objects or classes
  my $object_or_class = Or( IsObject, IsClass );
  # valid on objects with all methods
  my $proper_object = And( IsObject, 
                           HasMethods( qw(foo bar) ));
  # validate against date objects
  my $is_date_object = IsA('DateTime');</code></pre><h2>DESCRIPTION</h2>
<p>This library contains the constraints for validating parameters in an object oriented manner.</p> <h2>CONSTRAINTS</h2> <h3>HasMethods(@methods)</h3>
<p>Returns true if the value is an object or class that &quot;can&quot; all the specified @methods.</p>
<p>The stack or path part of &quot;HasMethods&quot; looks like &quot;HasMethods[$method]&quot; where $method is the first found missing method.</p> <h3>IsA(@classes)</h3>
<p>Is true if the passed object or class is a subclass of one of the classes mentioned in @classes.</p> <h3><b>IsClass()</b></h3>
<p>Valid if value is a loaded class.</p> <h3><b>IsObject()</b></h3>
<p>True if the value is blessed.</p> <h2>SEE ALSO</h2>
<p>Declare::Constraints::Simple, Declare::Constraints::Simple::Library</p> <h2>AUTHOR</h2>
<p>Robert 'phaylon' Sedlacek &quot;&lt;phaylon@dunkelheit.at&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module is free software, you can redistribute it and/or modify it under the same terms as perl itself.</p>
