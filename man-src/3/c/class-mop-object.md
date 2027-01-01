---
title: "Class::MOP::Object(3)"
name: "class-mop-object"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-mop-object/"
description: "Class::MOP::Object – Base class for metaclasses"
---

<p>Class::MOP::Object – Base class for metaclasses</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>This class is a very minimal base class for metaclasses.</p> <h2>METHODS</h2>
<p>This class provides a few methods which are useful in all metaclasses.</p> <h3>Class::MOP::???-&gt;meta</h3>
<p>This returns a Class::MOP::Class object.</p> <h3>$metaobject-&gt;dump($max_depth)</h3>
<p>This method uses Data::Dumper to dump the object. You can pass an optional maximum depth, which will set $Data::Dumper::Maxdepth. The default maximum depth is 1.</p> <h3>$metaclass-&gt;throw_error($message)</h3>
<p>This method calls &quot;_throw_exception&quot; in Class::MOP::Mixin internally, with an object of class Moose::Exception::Legacy.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
