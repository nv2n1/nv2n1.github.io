---
title: "Class::MOP::Mixin(3)"
name: "class-mop-mixin"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-mop-mixin/"
description: "Class::MOP::Mixin – Base class for mixin classes"
---

<p>Class::MOP::Mixin – Base class for mixin classes</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>This class provides a few methods which are useful in all metaclasses.</p> <h2>METHODS</h2> <h3>Class::MOP::Mixin-&gt;meta</h3>
<p>This returns a Class::MOP::Class object for the mixin class.</p> <h3>Class::MOP::Mixin-&gt;_throw_exception</h3>
<p>Throws an exception in the Moose::Exception family. This should ONLY be used internally -- any callers outside Class::MOP::* should be using the version in Moose::Util instead.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
