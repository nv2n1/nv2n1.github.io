---
title: "Class::MOP::Deprecated(3)"
name: "class-mop-deprecated"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-mop-deprecated/"
description: "Class::MOP::Deprecated – Manages deprecation warnings for Class::MOP"
---

<p>Class::MOP::Deprecated – Manages deprecation warnings for Class::MOP</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<pre>    use Class::MOP::Deprecated -api_version =&gt; $version;
</pre> <h2>FUNCTIONS</h2>
<p>This module manages deprecation warnings for features that have been deprecated in Class::MOP.</p>
<p>If you specify &quot;-api_version =&gt; $version&quot;, you can use deprecated features without warnings. Note that this special treatment is limited to the package that loads &quot;Class::MOP::Deprecated&quot;.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
