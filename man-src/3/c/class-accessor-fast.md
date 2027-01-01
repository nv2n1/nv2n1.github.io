---
title: "Class::Accessor::Fast(3)"
name: "class-accessor-fast"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-accessor-fast/"
description: "Class::Accessor::Fast – Faster, but less expandable, accessors"
---

<p>Class::Accessor::Fast – Faster, but less expandable, accessors</p> <h2>SYNOPSIS</h2>
<pre><code>  package Foo;
  use base qw(Class::Accessor::Fast);
  # The rest is the same as Class::Accessor but without set() and get().</code></pre><h2>DESCRIPTION</h2>
<p>This is a faster but less expandable version of Class::Accessor. Class::Accessor's generated accessors require two method calls to accomplish their task (one for the accessor, another for <b>get()</b> or <b>set()</b>). Class::Accessor::Fast eliminates calling <b>set()</b>/<b>get()</b> and does the access itself, resulting in a somewhat faster accessor.</p>
<p>The downside is that you can't easily alter the behavior of your accessors, nor can your subclasses. Of course, should you need this later, you can always swap out Class::Accessor::Fast for Class::Accessor.</p>
<p>Read the documentation for Class::Accessor for more info.</p> <h2>EFFICIENCY</h2>
<p>&quot;EFFICIENCY&quot; in Class::Accessor for an efficiency comparison.</p> <h2>AUTHORS</h2>
<p>Copyright 2017 Marty Pauley &lt;marty+perl@martian.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. That means either (a) the GNU General Public License or (b) the Artistic License.</p> <h3>ORIGINAL AUTHOR</h3>
<p>Michael G Schwern &lt;schwern@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Class::Accessor</p>
