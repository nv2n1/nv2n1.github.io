---
title: "accessors::classic(3)"
name: "accessors-classic"
section: "3"
letter: "a"
url: "/docs/linux/man/3-accessors-classic/"
description: "accessors::classic – create 'classic' read/write accessor methods in caller's package."
---

<p>accessors::classic – create 'classic' read/write accessor methods in caller's package.</p> <h2>SYNOPSIS</h2>
<pre><code>  package Foo;
  use accessors::classic qw( foo bar baz );
  my $obj = bless {}, 'Foo';
  # always return the current value, even on set:
  $obj-&gt;foo( 'hello ' ) if $obj-&gt;bar( 'world' ) eq 'world';
  print $obj-&gt;foo, $obj-&gt;bar, $obj-&gt;baz( "!\n" );</code></pre><h2>DESCRIPTION</h2>
<p>The <b>accessors::classic</b> pragma lets you create simple <i>classic</i> Perl accessors at compile-time.</p>
<p>The generated methods look like this:</p>

<pre>  sub foo {
      my $self = shift;
      $self-&gt;{foo} = shift if (@_);
      return $self-&gt;{foo};
  }
</pre>
<p>They <i>always</i> return the current value.</p>
<p>Note that there is <i>no</i> dash (&quot;-&quot;) prepended to the property name as there are in accessors. This is for backwards compatibility.</p> <h2>PERFORMANCE</h2>
<p>There is <b>little-to-no performace hit</b> when using generated accessors; in fact there is <b>usually a performance gain</b>.</p>
<ul> <li>typically <i>5-15% faster</i> than hard-coded accessors (like the above example).</li> <li>typically <i>1-15% slower</i> than <i>optimized</i> accessors (less readable).</li> <li>typically a <i>small</i> performance hit at startup (accessors are created at compile-time).</li> <li>uses the same anonymous sub to reduce memory consumption (sometimes by 80%).</li>
</ul>
<p>See the benchmark tests included with this distribution for more details.</p> <h2>CAVEATS</h2>
<p>Classes using blessed scalarrefs, arrayrefs, etc. are not supported for sake of simplicity. Only hashrefs are supported.</p> <h2>AUTHOR</h2>
<p>Steve Purkis &lt;spurkis@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>accessors, accessors::rw, accessors::ro, accessors::chained, base</p>
