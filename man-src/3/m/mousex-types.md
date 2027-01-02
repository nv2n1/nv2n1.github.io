---
title: "MouseX::Types(3)"
name: "mousex-types"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mousex-types/"
description: "MouseX::Types – Organize your Mouse types in libraries"
---

<p>MouseX::Types – Organize your Mouse types in libraries</p> <h2>SYNOPSIS</h2>
<h3>Library Definition</h3><pre><code>  package MyLibrary;
  # predeclare our own types
  use MouseX::Types 
    -declare =&gt; [qw(
        PositiveInt NegativeInt
    )];
  # import builtin types
  use MouseX::Types::Mouse 'Int';
  # type definition.
  subtype PositiveInt, 
      as Int, 
      where { $_ &gt; 0 },
      message { "Int is not larger than 0" };
  
  subtype NegativeInt,
      as Int,
      where { $_ &lt; 0 },
      message { "Int is not smaller than 0" };
  # type coercion
  coerce PositiveInt,
      from Int,
          via { 1 };
  1;</code></pre><h3>Usage</h3><pre><code>  package Foo;
  use Mouse;
  use MyLibrary qw( PositiveInt NegativeInt );
  # use the exported constants as type names
  has 'bar',
      isa    =&gt; PositiveInt,
      is     =&gt; 'rw';
  has 'baz',
      isa    =&gt; NegativeInt,
      is     =&gt; 'rw';
  sub quux {
      my ($self, $value);
      # test the value
      print "positive\n" if is_PositiveInt($value);
      print "negative\n" if is_NegativeInt($value);
      # coerce the value, NegativeInt doesn't have a coercion
      # helper, since it didn't define any coercions.
      $value = to_PositiveInt($value) or die "Cannot coerce";
  }
  1;</code></pre><h2>AUTHORS</h2>
<p>Kazuhiro Osawa &lt;yappo &lt;at&gt; shibuya &lt;döt&gt; pl&gt;</p>
<p>Shawn M Moore</p>
<p>tokuhirom</p>
<p>Goro Fuji</p>
<p>with plenty of code borrowed from MooseX::Types</p> <h2>REPOSITORY</h2>
<pre>  git clone git://github.com/yappo/p5-mousex-types.git MouseX-Types
</pre> <h2>SEE ALSO</h2>
<p>Mouse</p>
<p>MooseX::Types</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2008-2010, Kazuhiro Osawa and partly based on MooseX::Types, which is (c) Robert Sedlacek.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
