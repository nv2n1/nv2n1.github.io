---
title: "ouse(3)"
name: "ouse"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ouse/"
description: "ouse – syntactic sugar to make Mouse one-liners easier"
---

<p>ouse – syntactic sugar to make Mouse one-liners easier</p> <h2>SYNOPSIS</h2>
<pre><code>  # create a Mouse class on the fly ...
  perl -Mouse=Foo -e 'has bar =&gt; ( is=&gt;q[ro], default =&gt; q[baz] ); print Foo-&gt;new-&gt;bar' # prints baz
  # loads an existing class (Mouse or non-Mouse)
  # and re-"opens" the package definition to make
  # debugging/introspection easier
  perl -Mouse=+My::Class -e 'print join ", " =&gt; __PACKAGE__-&gt;meta-&gt;get_method_list'</code></pre><h2>DESCRIPTION</h2>
<p><i>ouse.pm</i> is a simple source filter that adds &quot;package $name; use Mouse;&quot; to the beginning of your script and was entirely created because typing perl &quot;-e'package Foo; use Mouse; ...'&quot; was annoying me... especially after getting used to having &quot;-Moose&quot; for Moose.</p> <h2>INTERFACE</h2>
<p>&quot;ouse&quot; provides exactly one method and it is automatically called by perl:</p>
<dl> 
<dt>&quot;oose-&gt;import()&quot;&gt;</dt> 
<dd>Pass a package name to import to be used by the source filter.</dd>
</dl> <h2>DEPENDENCIES</h2>
<p>You will need Filter::Simple and eventually Mouse</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported. But it is a source filter and might have issues there.</p> <h2>SEE ALSO</h2>
<p>oose for &quot;perl -Moose -e '...'&quot;</p> <h2>AUTHOR</h2>
<p>For all intents and purposes, blame:</p>
<p>Chris Prather &quot;&lt;perigrin@cpan.org&gt;&quot;</p>
<p>...who wrote oose.pm, which was adapted for use by Mouse by:</p>
<p>Ricardo SIGNES &quot;&lt;rjbs@cpan.org&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008 Shawn M Moore.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
