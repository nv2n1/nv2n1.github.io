---
title: "accessors::chained(3)"
name: "accessors-chained"
section: "3"
letter: "a"
url: "/docs/linux/man/3-accessors-chained/"
description: "accessors::chained – create method chaining accessors in caller's package."
---

<p>accessors::chained – create method chaining accessors in caller's package.</p> <h2>SYNOPSIS</h2>
<pre><code>  package Foo;
  use accessors::chained qw( foo bar baz );
  my $obj = bless {}, 'Foo';
  # generates chaining accessors:
  $obj-&gt;foo( 'hello ' )
      -&gt;bar( 'world' )
      -&gt;baz( "!\n" );
  print $obj-&gt;foo, $obj-&gt;bar, $obj-&gt;baz;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>accessors::chained</b> pragma lets you create simple method-chaining accessors at compile-time.</p>
<p>This module exists for future backwards-compatability - if the default style of accessor ever changes, method-chaining accessors will still be available through this pragma.</p>
<p>See accessors for documentation.</p> <h2>AUTHOR</h2>
<p>Steve Purkis &lt;spurkis@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>accessors, accessors::classic, base</p>
