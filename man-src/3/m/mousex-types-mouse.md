---
title: "MouseX::Types::Mouse(3)"
name: "mousex-types-mouse"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mousex-types-mouse/"
description: "MouseX::Types::Mouse – Types shipped with Mouse"
---

<p>MouseX::Types::Mouse – Types shipped with Mouse</p> <h2>SYNOPSIS</h2>
<pre><code>  package Foo;
  use Mouse;
  use MouseX::Types::Mouse qw( Int ArrayRef );
  has name =&gt; (
    is  =&gt; 'rw',
    isa =&gt; Str;
  );
  has ids =&gt; (
    is  =&gt; 'rw',
    isa =&gt; ArrayRef[Int],
  );
  1;</code></pre><h2>SEE ALSO</h2>
<p>MouseX::Types</p>
<p>Mouse::Util::TypeConstraints</p>
