---
title: "Class::MOP::Method::Meta(3)"
name: "class-mop-method-meta"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-mop-method-meta/"
description: "Class::MOP::Method::Meta – Method Meta Object for \"meta\" methods"
---

<p>Class::MOP::Method::Meta – Method Meta Object for &quot;meta&quot; methods</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>This is a Class::MOP::Method subclass which represents &quot;meta&quot; methods installed into classes by Class::MOP.</p> <h2>METHODS</h2>
<dl> 
<dt><b>Class::MOP::Method::Wrapped-&gt;wrap($metamethod, </b><b>%options</b><b>)</b></dt> 
<dd>This is the constructor. It accepts a Class::MOP::Method object and a hash of options. The options accepted are identical to the ones accepted by Class::MOP::Method, except that &quot;body&quot; cannot be passed (it will be generated automatically).</dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
