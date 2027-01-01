---
title: "Moose::Meta::Attribute::Native::Trait::Bool(3)"
name: "moose-meta-attribute-native-trait-bool"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-meta-attribute-native-trait-bool/"
description: "Moose::Meta::Attribute::Native::Trait::Bool – Helper trait for Bool attributes"
---

<p>Moose::Meta::Attribute::Native::Trait::Bool – Helper trait for Bool attributes</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package Room;
  use Moose;
  has 'is_lit' =&gt; (
      traits  =&gt; ['Bool'],
      is      =&gt; 'rw',
      isa     =&gt; 'Bool',
      default =&gt; 0,
      handles =&gt; {
          illuminate  =&gt; 'set',
          darken      =&gt; 'unset',
          flip_switch =&gt; 'toggle',
          is_dark     =&gt; 'not',
      },
  );
  my $room = Room-&gt;new();
  $room-&gt;illuminate;        # same as $room-&gt;is_lit(1);
  $room-&gt;darken;            # same as $room-&gt;is_lit(0);
  $room-&gt;flip_switch;       # same as $room-&gt;is_lit(not $room-&gt;is_lit);
  return $room-&gt;is_dark;    # same as !$room-&gt;is_lit</code></pre><h2>DESCRIPTION</h2>
<p>This trait provides native delegation methods for boolean values. A boolean is a scalar which can be 1, 0, &quot;&quot;, or &quot;undef&quot;.</p> <h2>DEFAULT TYPE</h2>
<p>If you don't provide an &quot;isa&quot; value for your attribute, it will default to &quot;Bool&quot;.</p> <h2>PROVIDED METHODS</h2>
<p>None of these methods accept arguments.</p>
<ul> <li><b>set</b> <p>Sets the value to 1 and returns 1.</p> </li> <li><b>unset</b> <p>Set the value to 0 and returns 0.</p> </li> <li><b>toggle</b> <p>Toggles the value. If it's true, set to false, and vice versa.</p> <p>Returns the new value.</p> </li> <li><b>not</b> <p>Equivalent of 'not $value'.</p> </li>
</ul> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
