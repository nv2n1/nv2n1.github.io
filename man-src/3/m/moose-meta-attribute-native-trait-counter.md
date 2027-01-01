---
title: "Moose::Meta::Attribute::Native::Trait::Counter(3)"
name: "moose-meta-attribute-native-trait-counter"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-meta-attribute-native-trait-counter/"
description: "Moose::Meta::Attribute::Native::Trait::Counter – Helper trait for Int attributes which represent counters"
---

<p>Moose::Meta::Attribute::Native::Trait::Counter – Helper trait for Int attributes which represent counters</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyHomePage;
  use Moose;
  has 'counter' =&gt; (
      traits  =&gt; ['Counter'],
      is      =&gt; 'ro',
      isa     =&gt; 'Num',
      default =&gt; 0,
      handles =&gt; {
          inc_counter   =&gt; 'inc',
          dec_counter   =&gt; 'dec',
          reset_counter =&gt; 'reset',
      },
  );
  my $page = MyHomePage-&gt;new();
  $page-&gt;inc_counter;    # same as $page-&gt;counter( $page-&gt;counter + 1 );
  $page-&gt;dec_counter;    # same as $page-&gt;counter( $page-&gt;counter - 1 );
  my $count_by_twos = 2;
  $page-&gt;inc_counter($count_by_twos);</code></pre><h2>DESCRIPTION</h2>
<p>This trait provides native delegation methods for counters. A counter can be any sort of number (integer or not). The delegation methods allow you to increment, decrement, or reset the value.</p> <h2>DEFAULT TYPE</h2>
<p>If you don't provide an &quot;isa&quot; value for your attribute, it will default to &quot;Num&quot;.</p> <h2>PROVIDED METHODS</h2>
<ul> <li><b>set($value)</b> <p>Sets the counter to the specified value and returns the new value.</p> <p>This method requires a single argument.</p> </li> <li><b>inc</b></li> <li><b>inc($arg)</b> <p>Increases the attribute value by the amount of the argument, or by 1 if no argument is given. This method returns the new value.</p> <p>This method accepts a single argument.</p> </li> <li><b>dec</b></li> <li><b>dec($arg)</b> <p>Decreases the attribute value by the amount of the argument, or by 1 if no argument is given. This method returns the new value.</p> <p>This method accepts a single argument.</p> </li> <li><b>reset</b> <p>Resets the value stored in this slot to its default value, and returns the new value.</p> </li>
</ul> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
