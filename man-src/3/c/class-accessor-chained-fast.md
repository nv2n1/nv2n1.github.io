---
title: "Class::Accessor::Chained::Fast(3)"
name: "class-accessor-chained-fast"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-accessor-chained-fast/"
description: "Class::Accessor::Chained::Fast – Faster, but less expandable, chained accessors"
---

<p>Class::Accessor::Chained::Fast – Faster, but less expandable, chained accessors</p> <h2>SYNOPSIS</h2>
<pre><code> package Foo;
 use base qw(Class::Accessor::Chained::Fast);
  # The rest as Class::Accessor::Chained except no set() or get().</code></pre><h2>DESCRIPTION</h2>
<p>By analogue to Class::Accessor and Class::Accessor::Fast this module provides a faster less-flexible chained accessor maker.</p> <h2>AUTHOR</h2>
<p>Richard Clamp &lt;richardc@unixbeard.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003 Richard Clamp. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Class::Accessor::Fast, Class::Accessor::Chained</p>
