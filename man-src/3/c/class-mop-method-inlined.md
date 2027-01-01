---
title: "Class::MOP::Method::Inlined(3)"
name: "class-mop-method-inlined"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-mop-method-inlined/"
description: "Class::MOP::Method::Inlined – Method base class for methods which have been inlined"
---

<p>Class::MOP::Method::Inlined – Method base class for methods which have been inlined</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>This is a Class::MOP::Method::Generated subclass for methods which can be inlined.</p> <h2>METHODS</h2> <h3>$metamethod-&gt;can_be_inlined</h3>
<p>This method returns true if the method in question can be inlined in the associated metaclass.</p>
<p>If it cannot be inlined, it spits out a warning and returns false.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
