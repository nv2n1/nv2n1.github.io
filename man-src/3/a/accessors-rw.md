---
title: "accessors::rw(3)"
name: "accessors-rw"
section: "3"
letter: "a"
url: "/docs/linux/man/3-accessors-rw/"
description: "accessors::rw – create 'classic' read/write accessor methods in caller's package."
---

<p>accessors::rw – create 'classic' read/write accessor methods in caller's package.</p> <h2>SYNOPSIS</h2>
<pre><code>  package Foo;
  use accessors::rw qw( foo bar baz );
  my $obj = bless {}, 'Foo';
  # always return the current value, even on set:
  $obj-&gt;foo( 'hello ' ) if $obj-&gt;bar( 'world' ) eq 'world';
  print $obj-&gt;foo, $obj-&gt;bar, $obj-&gt;baz( "!\n" );</code></pre><h2>DESCRIPTION</h2>
<p>The <b>accessors::rw</b> pragma lets you create simple <i>classic</i> read/write accessors at compile-time. It is an alias for accessors::classic.</p> <h2>AUTHOR</h2>
<p>Steve Purkis &lt;spurkis@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p>accessors, accessors::ro, accessors::classic, accessors::chained, base</p>
