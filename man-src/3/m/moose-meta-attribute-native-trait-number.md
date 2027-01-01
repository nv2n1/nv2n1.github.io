---
title: "Moose::Meta::Attribute::Native::Trait::Number(3)"
name: "moose-meta-attribute-native-trait-number"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-meta-attribute-native-trait-number/"
description: "Moose::Meta::Attribute::Native::Trait::Number – Helper trait for Num attributes"
---

<p>Moose::Meta::Attribute::Native::Trait::Number – Helper trait for Num attributes</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package Real;
  use Moose;
  has 'integer' =&gt; (
      traits  =&gt; ['Number'],
      is      =&gt; 'ro',
      isa     =&gt; 'Num',
      default =&gt; 5,
      handles =&gt; {
          set =&gt; 'set',
          add =&gt; 'add',
          sub =&gt; 'sub',
          mul =&gt; 'mul',
          div =&gt; 'div',
          mod =&gt; 'mod',
          abs =&gt; 'abs',
      },
  );
  my $real = Real-&gt;new();
  $real-&gt;add(5);    # same as $real-&gt;integer($real-&gt;integer + 5);
  $real-&gt;sub(2);    # same as $real-&gt;integer($real-&gt;integer - 2);</code></pre><h2>DESCRIPTION</h2>
<p>This trait provides native delegation methods for numbers. All of the operations correspond to arithmetic operations like addition or multiplication.</p> <h2>DEFAULT TYPE</h2>
<p>If you don't provide an &quot;isa&quot; value for your attribute, it will default to &quot;Num&quot;.</p> <h2>PROVIDED METHODS</h2>
<p>All of these methods modify the attribute's value in place. All methods return the new value.</p>
<ul> <li><b>add($value)</b> <p>Adds the current value of the attribute to $value.</p> </li> <li><b>sub($value)</b> <p>Subtracts $value from the current value of the attribute.</p> </li> <li><b>mul($value)</b> <p>Multiplies the current value of the attribute by $value.</p> </li> <li><b>div($value)</b> <p>Divides the current value of the attribute by $value.</p> </li> <li><b>mod($value)</b> <p>Returns the current value of the attribute modulo $value.</p> </li> <li><b>abs</b> <p>Sets the current value of the attribute to its absolute value.</p> </li>
</ul> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
