---
title: "oose(3)"
name: "oose"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oose/"
description: "oose – syntactic sugar to make Moose one-liners easier"
---

<p>oose – syntactic sugar to make Moose one-liners easier</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  # create a Moose class on the fly ...
  perl -Moose=Foo -e 'has bar =&gt; ( is=&gt;q[ro], default =&gt; q[baz] ); print Foo-&gt;new-&gt;bar' # prints baz
  # loads an existing class (Moose or non-Moose)
  # and re-"opens" the package definition to make
  # debugging/introspection easier
  perl -Moose=+My::Class -e 'print join ", " =&gt; __PACKAGE__-&gt;meta-&gt;get_method_list'
  # also loads Moose::Util::TypeConstraints to allow subtypes etc
  perl -Moose=Person -e'subtype q[ValidAge] =&gt; as q[Int] =&gt; where { $_ &gt; 0 &amp;&amp; $_ &lt; 78 }; has =&gt; age ( isa =&gt; q[ValidAge], is =&gt; q[ro]); Person-&gt;new(age =&gt; 90)'</code></pre><h2>DESCRIPTION</h2>
<p>oose.pm is a simple source filter that adds &quot;package $name; use Moose; use Moose::Util::TypeConstraints;&quot; to the beginning of your script and was entirely created because typing &quot;perl -e'package Foo; use Moose; ...'&quot; was annoying me.</p> <h2>INTERFACE</h2>
<p>oose provides exactly one method and it's automatically called by perl:</p>
<dl> 
<dt><b>import($package)</b></dt> 
<dd>Pass a package name to import to be used by the source filter. The package defaults to &quot;Class&quot; if none is given.</dd>
</dl> <h2>DEPENDENCIES</h2>
<p>You will need Filter::Simple and eventually Moose</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported. But it is a source filter and might have issues there.</p> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
