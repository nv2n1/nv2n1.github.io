---
title: "Class::Accessor::Lvalue::Fast(3)"
name: "class-accessor-lvalue-fast"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-accessor-lvalue-fast/"
description: "Class::Accessor::Lvalue::Fast – create simplified Lvalue accessors"
---

<p>Class::Accessor::Lvalue::Fast – create simplified Lvalue accessors</p> <h2>SYNOPSIS</h2>
<pre><code> package Foo;
 use base qw( Class::Accessor::Lvalue::Fast );
 __PACKAGE__-&gt;mk_accessors(qw( bar ))
 my $foo = Foo-&gt;new;
 $foo-&gt;bar = 42;
 print $foo-&gt;bar; # prints 42</code></pre><h2>DESCRIPTION</h2>
<p>This module subclassess Class::Accessor::Fast in order to provide lvalue accessors.</p> <h2>AUTHOR</h2>
<p>Richard Clamp &lt;richardc@unixbeard.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003 Richard Clamp. All Rights Reserved. This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Class::Accessor::Fast, Want</p>
