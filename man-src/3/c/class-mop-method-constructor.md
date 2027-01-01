---
title: "Class::MOP::Method::Constructor(3)"
name: "class-mop-method-constructor"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-mop-method-constructor/"
description: "Class::MOP::Method::Constructor – Method Meta Object for constructors"
---

<p>Class::MOP::Method::Constructor – Method Meta Object for constructors</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  use Class::MOP::Method::Constructor;
  my $constructor = Class::MOP::Method::Constructor-&gt;new(
      metaclass =&gt; $metaclass,
      options   =&gt; {
          debug =&gt; 1, # this is all for now
      },
  );
  # calling the constructor ...
  $constructor-&gt;body-&gt;execute($metaclass-&gt;name, %params);</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of Class::MOP::Method which generates constructor methods.</p> <h2>METHODS</h2>
<dl> 
<dt><b>Class::MOP::Method::Constructor-&gt;new(%options)</b></dt> 
<dd>This creates a new constructor object. It accepts a hash reference of options.</dd>
</dl> <ul> <li>metaclass <p>This should be a Class::MOP::Class object. It is required.</p> </li> <li>name <p>The method name (without a package name). This is required.</p> </li> <li>package_name <p>The package name for the method. This is required.</p> </li> <li>is_inline <p>This indicates whether or not the constructor should be inlined. This defaults to false.</p> </li>
</ul> 
<dl> 
<dt><b>$metamethod</b><b>-&gt;is_inline</b></dt> 
<dd>Returns a boolean indicating whether or not the constructor is inlined.</dd> 
<dt><b>$metamethod</b><b>-&gt;associated_metaclass</b></dt> 
<dd>This returns the Class::MOP::Class object for the method.</dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
