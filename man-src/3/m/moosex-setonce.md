---
title: "MooseX::SetOnce(3)"
name: "moosex-setonce"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-setonce/"
description: "MooseX::SetOnce – write-once, read-many attributes for Moose"
---

<p>MooseX::SetOnce – write-once, read-many attributes for Moose</p> <h2>VERSION</h2>
<p>version 0.200002</p> <h2>SYNOPSIS</h2>
<p>Add the "SetOnce" trait to attributes:</p><pre><code>  package Class;
  use Moose;
  use MooseX::SetOnce;
  has some_attr =&gt; (
    is     =&gt; 'rw',
    traits =&gt; [ qw(SetOnce) ],
  );</code></pre><p>...and then you can only set them once:</p><pre><code>  my $object = Class-&gt;new;
  $object-&gt;some_attr(10);  # works fine
  $object-&gt;some_attr(20);  # throws an exception: it's already set!</code></pre><h2>DESCRIPTION</h2>
<p>The 'SetOnce' attribute lets your class have attributes that are not lazy and not set, but that cannot be altered once set.</p>
<p>The logic is very simple: if you try to alter the value of an attribute with the SetOnce trait, either by accessor or writer, and the attribute has a value, it will throw an exception.</p>
<p>If the attribute has a clearer, you may clear the attribute and set it again.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;rjbs@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
