---
title: "Class::Accessor::Chained(3)"
name: "class-accessor-chained"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-accessor-chained/"
description: "Class::Accessor::Chained – make chained accessors"
---

<p>Class::Accessor::Chained – make chained accessors</p> <h2>SYNOPSIS</h2>
<pre><code> package Foo;
 use base qw( Class::Accessor::Chained );
 __PACKAGE__-&gt;mk_accessors(qw( foo bar baz ));
 my $foo = Foo-&gt;new-&gt;foo(1)-&gt;bar(2)-&gt;baz(4);
 print $foo-&gt;bar; # prints 2</code></pre><h2>DESCRIPTION</h2>
<p>A chained accessor is one that always returns the object when called with parameters (to set), and the value of the field when called with no arguments.</p>
<p>This module subclasses Class::Accessor in order to provide the same mk_accessors interface.</p> <h2>AUTHOR</h2>
<p>Richard Clamp &lt;richardc@unixbeard.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003 Richard Clamp. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Class::Accessor, Class::Accessor::Chained::Fast</p>
