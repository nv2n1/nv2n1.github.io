---
title: "Moose::Meta::Attribute::Native::Trait::Code(3)"
name: "moose-meta-attribute-native-trait-code"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-meta-attribute-native-trait-code/"
description: "Moose::Meta::Attribute::Native::Trait::Code – Helper trait for CodeRef attributes"
---

<p>Moose::Meta::Attribute::Native::Trait::Code – Helper trait for CodeRef attributes</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package Foo;
  use Moose;
  has 'callback' =&gt; (
      traits  =&gt; ['Code'],
      is      =&gt; 'ro',
      isa     =&gt; 'CodeRef',
      default =&gt; sub {
          sub { print "called" }
      },
      handles =&gt; {
          call =&gt; 'execute',
      },
  );
  my $foo = Foo-&gt;new;
  $foo-&gt;call;    # prints "called"</code></pre><h2>DESCRIPTION</h2>
<p>This trait provides native delegation methods for code references.</p> <h2>DEFAULT TYPE</h2>
<p>If you don't provide an &quot;isa&quot; value for your attribute, it will default to &quot;CodeRef&quot;.</p> <h2>PROVIDED METHODS</h2>
<ul> <li><b>execute(@args)</b> <p>Calls the coderef with the given args.</p> </li> <li><b>execute_method(@args)</b> <p>Calls the coderef with the instance as invocant and given args.</p> </li>
</ul> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
