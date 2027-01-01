---
title: "Moose::Object(3)"
name: "moose-object"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-object/"
description: "Moose::Object – The base object for Moose"
---

<p>Moose::Object – The base object for Moose</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>This class is the default base class for all Moose-using classes. When you &quot;use Moose&quot; in this class, your class will inherit from this class.</p>
<p>It provides a default constructor and destructor, which run all of the &quot;BUILD&quot; and &quot;DEMOLISH&quot; methods in the inheritance hierarchy, respectively.</p>
<p>You don't actually <i>need</i> to inherit from this in order to use Moose, but it makes it easier to take advantage of all of Moose's features.</p> <h2>METHODS</h2> <h3>Moose::Object-&gt;new(%params|$params)</h3>
<p>This method calls &quot;$class-&gt;BUILDARGS(@_)&quot;, and then creates a new instance of the appropriate class. Once the instance is created, it calls &quot;$instance-&gt;BUILD($params)&quot; for each &quot;BUILD&quot; method in the inheritance hierarchy.</p> <h3>Moose::Object-&gt;BUILDARGS(%params|$params)</h3>
<p>The default implementation of this method accepts a hash or hash reference of named parameters. If it receives a single argument that <i>isn't</i> a hash reference it throws an error.</p>
<p>You can override this method in your class to handle other types of options passed to the constructor.</p>
<p>This method should always return a hash reference of named options.</p> <h3>$object-&gt;does($role_name)</h3>
<p>This returns true if the object does the given role.</p> <h3>$object-&gt;DOES($class_or_role_name)</h3>
<p>This is a Moose role-aware implementation of &quot;DOES&quot; in UNIVERSAL.</p>
<p>This is effectively the same as writing:</p>

<pre>  $object-&gt;does($name) || $object-&gt;isa($name)
</pre>
<p>This method will work with Perl 5.8, which did not implement &quot;UNIVERSAL::DOES&quot;.</p> <h3>$object-&gt;dump($maxdepth)</h3>
<p>This is a handy utility for Data::Dumpering an object. By default, there is no maximum depth.</p> <h3>$object-&gt;DESTROY</h3>
<p>A default destructor is provided, which calls &quot;$instance-&gt;DEMOLISH($in_global_destruction)&quot; for each &quot;DEMOLISH&quot; method in the inheritance hierarchy.</p> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
