---
title: "Class::Accessor::Lvalue(3)"
name: "class-accessor-lvalue"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-accessor-lvalue/"
description: "Class::Accessor::Lvalue – create Lvalue accessors"
---

<p>Class::Accessor::Lvalue – create Lvalue accessors</p> <h2>SYNOPSIS</h2>
<pre><code> package Foo;
 use base qw( Class::Accessor::Lvalue );
 __PACKAGE__-&gt;mk_accessors(qw( bar ))
 my $foo = Foo-&gt;new;
 $foo-&gt;bar = 42;
 print $foo-&gt;bar; # prints 42</code></pre><h2>DESCRIPTION</h2>
<p>This module subclasses Class::Accessor in order to provide lvalue accessor makers.</p> <h2>CAVEATS</h2>
<ul> <li>Though Class::Accessor mutators allows for the setting of multiple values to an attribute, the mutators that this module creates handle single scalar values only. This should not be too much of a hinderance as you can still explicitly use an anonymous array.</li> <li>Due to the hoops we have to jump through to preserve the Class::Accessor -&gt;get and -&gt;set behaviour this module is potentially slow. Should you not need the flexibility granted by the -&gt;get and -&gt;set methods, it's highly reccomended that you use Class::Accessor::Lvalue::Fast which is simpler and much faster.</li>
</ul> <h2>AUTHOR</h2>
<p>Richard Clamp &lt;richardc@unixbeard.net&gt; with many thanks to Yuval Kogman for helping with the groovy lvalue tie magic used in the main class.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003 Richard Clamp. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Class::Accessor, Class::Accessor::Lvalue::Fast</p>
