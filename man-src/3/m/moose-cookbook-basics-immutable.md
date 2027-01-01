---
title: "Moose::Cookbook::Basics::Immutable(3)"
name: "moose-cookbook-basics-immutable"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook-basics-immutable/"
description: "Moose::Cookbook::Basics::Immutable – Making Moose fast by making your class immutable"
---

<p>Moose::Cookbook::Basics::Immutable – Making Moose fast by making your class immutable</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package Point;
  use Moose;
  has 'x' =&gt; ( isa =&gt; 'Int', is =&gt; 'ro' );
  has 'y' =&gt; ( isa =&gt; 'Int', is =&gt; 'rw' );
  __PACKAGE__-&gt;meta-&gt;make_immutable;</code></pre><h2>DESCRIPTION</h2>
<p>The Moose metaclass API provides a make_immutable() method. Calling this method does two things to your class. First, it makes it faster. In particular, object construction and destruction are effectively &quot;inlined&quot; in your class, and no longer invoke the meta API.</p>
<p>Second, you can no longer make changes via the metaclass API, such as adding attributes. In practice, this won't be a problem, as you rarely need to do this after first loading the class.</p> <h2>CONCLUSION</h2>
<p>We strongly recommend you make your classes immutable. It makes your code much faster, with a small compile-time cost. This will be especially noticeable when creating many objects.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
