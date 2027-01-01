---
title: "Class::Accessor::Faster(3)"
name: "class-accessor-faster"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-accessor-faster/"
description: "Class::Accessor::Faster – Even faster, but less expandable, accessors"
---

<p>Class::Accessor::Faster – Even faster, but less expandable, accessors</p> <h2>SYNOPSIS</h2>
<pre><code>  package Foo;
  use base qw(Class::Accessor::Faster);</code></pre><h2>DESCRIPTION</h2>
<p>This is a faster but less expandable version of Class::Accessor::Fast.</p>
<p>Class::Accessor's generated accessors require two method calls to accomplish their task (one for the accessor, another for <b>get()</b> or <b>set()</b>).</p>
<p>Class::Accessor::Fast eliminates calling <b>set()</b>/<b>get()</b> and does the access itself, resulting in a somewhat faster accessor.</p>
<p>Class::Accessor::Faster uses an array reference underneath to be faster.</p>
<p>Read the documentation for Class::Accessor for more info.</p> <h2>AUTHORS</h2>
<p>Copyright 2017 Marty Pauley &lt;marty+perl@martian.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. That means either (a) the GNU General Public License or (b) the Artistic License.</p> <h2>SEE ALSO</h2>
<p>Class::Accessor</p>
