---
title: "MouseX::Types::Moose(3)"
name: "mousex-types-moose"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mousex-types-moose/"
description: "MouseX::Types::Moose – MouseX::Types::Mouse plus drop-in compatibility with Any::Moose"
---

<p>MouseX::Types::Moose – MouseX::Types::Mouse plus drop-in compatibility with Any::Moose</p> <h2>SYNOPSIS</h2>
<pre><code>  package Foo;
  use Any::Moose;
  use Any::Moose '::Types::Moose' =&gt; [qw( Int ArrayRef )];
  has name =&gt; (
    is  =&gt; 'rw',
    isa =&gt; Str;
  );
  has ids =&gt; (
    is  =&gt; 'rw',
    isa =&gt; ArrayRef[Int],
  );
  1;</code></pre><h2>SEE ALSO</h2>
<p>MouseX::Types::Mouse</p>
