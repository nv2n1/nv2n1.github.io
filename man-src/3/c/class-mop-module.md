---
title: "Class::MOP::Module(3)"
name: "class-mop-module"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-mop-module/"
description: "Class::MOP::Module – Module Meta Object"
---

<p>Class::MOP::Module – Module Meta Object</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>A module is essentially a Class::MOP::Package with metadata, in our case the version and authority.</p> <h2>INHERITANCE</h2>
<p><b>Class::MOP::Module</b> is a subclass of Class::MOP::Package.</p> <h2>METHODS</h2> <h3>Class::MOP::Module-&gt;create($package, %options)</h3>
<p>Overrides &quot;create&quot; from Class::MOP::Package to provide these additional options:</p>
<dl> 
<dt>&quot;version&quot;</dt> 
<dd>A version number, to be installed in the $VERSION package global variable.</dd> 
<dt>&quot;authority&quot;</dt> 
<dd>An authority, to be installed in the $AUTHORITY package global variable. <p>This is a legacy field and its use is not recommended.</p> </dd>
</dl> <h3>$metamodule-&gt;version</h3>
<p>This is a read-only attribute which returns the $VERSION of the package, if one exists.</p> <h3>$metamodule-&gt;authority</h3>
<p>This is a read-only attribute which returns the $AUTHORITY of the package, if one exists.</p> <h3>$metamodule-&gt;identifier</h3>
<p>This constructs a string which combines the name, version and authority.</p> <h3>Class::MOP::Module-&gt;meta</h3>
<p>This will return a Class::MOP::Class instance for this class.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
