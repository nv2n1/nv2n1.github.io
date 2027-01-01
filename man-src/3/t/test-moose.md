---
title: "Test::Moose(3)"
name: "test-moose"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-moose/"
description: "Test::Moose – Test functions for Moose specific features"
---

<p>Test::Moose – Test functions for Moose specific features</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::More plan =&gt; 1;
  use Test::Moose;
  meta_ok($class_or_obj, "... Foo has a -&gt;meta");
  does_ok($class_or_obj, $role, "... Foo does the Baz role");
  has_attribute_ok($class_or_obj, $attr_name, "... Foo has the 'bar' attribute");</code></pre><h2>DESCRIPTION</h2>
<p>This module provides some useful test functions for Moose based classes. It is an experimental first release, so comments and suggestions are very welcome.</p> <h2>EXPORTED FUNCTIONS</h2> <h3>meta_ok ($class_or_object)</h3>
<p>Tests if a class or object has a metaclass.</p> <h3>does_ok ($class_or_object, $role, ?$message)</h3>
<p>Tests if a class or object does a certain role, similar to what &quot;isa_ok&quot; does for the &quot;isa&quot; method.</p> <h3>has_attribute_ok($class_or_object, $attr_name, ?$message)</h3>
<p>Tests if a class or object has a certain attribute, similar to what &quot;can_ok&quot; does for the methods.</p> <h3>with_immutable { CODE } @class_names</h3>
<p>Runs <b>CODE</b> (which should contain normal tests) twice, and make each class in @class_names immutable in between the two runs.</p>
<p>The <b>CODE</b> block is called with a single boolean argument indicating whether or not the classes have been made immutable yet.</p> <h2>TODO</h2>
<dl> 
<dt>Convert the Moose test suite to use this module.</dt> 
 
<dt>Here is a list of possible functions to write</dt> 

</dl> <dl> 
<dt>immutability predicates</dt> 
 
<dt>anon-class predicates</dt> 
 
<dt>discovering original method from modified method</dt> 
 
<dt>attribute metaclass predicates (attribute_isa?)</dt> 

</dl>  <h2>SEE ALSO</h2>
<dl> 
<dt>Test::More</dt> 

</dl> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
