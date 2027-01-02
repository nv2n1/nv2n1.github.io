---
title: "accessors::ro(3)"
name: "accessors-ro"
section: "3"
letter: "a"
url: "/docs/linux/man/3-accessors-ro/"
description: "accessors::ro – create 'classic' read-only accessor methods in caller's package."
---

<p>accessors::ro – create 'classic' read-only accessor methods in caller's package.</p> <h2>SYNOPSIS</h2>
<pre><code>  package Foo;
  use accessors::ro qw( foo bar baz );
  my $obj = bless { foo =&gt; 'read only? ' }, 'Foo';
  # values are read-only, so set is disabled:
  print "oh my!\n" if $obj-&gt;foo( "set?" ) eq 'read only? ';
  # if you really need to change the vars,
  # you must use direct-variable-access:
  $obj-&gt;{bar} = 'i need a drink ';
  $obj-&gt;{baz} = 'now';
  # always returns the current value:
  print $obj-&gt;foo, $obj-&gt;bar, $obj-&gt;baz, "!\n";</code></pre><h2>DESCRIPTION</h2>
<p>The <b>accessors::ro</b> pragma lets you create simple <i>classic</i> read-only accessors at compile-time.</p>
<p>The generated methods look like this:</p>

<pre>  sub foo {
      my $self = shift;
      return $self-&gt;{foo};
  }
</pre>
<p>They <i>always</i> return the current value, just like accessors::ro.</p> <h2>PERFORMANCE</h2>
<p>There is <b>little-to-no performace hit</b> when using generated accessors; in fact there is <b>usually a performance gain</b>.</p>
<ul> <li>typically <i>5-15% faster</i> than hard-coded accessors (like the above example).</li> <li>typically <i>0-15% slower</i> than <i>optimized</i> accessors (less readable).</li> <li>typically a <i>small</i> performance hit at startup (accessors are created at compile-time).</li> <li>uses the same anonymous sub to reduce memory consumption (sometimes by 80%).</li>
</ul>
<p>See the benchmark tests included with this distribution for more details.</p> <h2>CAVEATS</h2>
<p>Classes using blessed scalarrefs, arrayrefs, etc. are not supported for sake of simplicity. Only hashrefs are supported.</p> <h2>AUTHOR</h2>
<p>Steve Purkis &lt;spurkis@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>accessors, accessors::rw, accessors::classic, accessors::chained, base</p>
