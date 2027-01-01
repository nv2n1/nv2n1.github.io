---
title: "MooseX::POE::SweetArgs(3)"
name: "moosex-poe-sweetargs"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-poe-sweetargs/"
description: "MooseX::POE::SweetArgs – sugar around MooseX::POE event arguments"
---

<p>MooseX::POE::SweetArgs – sugar around MooseX::POE event arguments</p> <h2>VERSION</h2>
<p>version 0.215</p> <h2>SYNOPSIS</h2>
<pre><code>  package Thing;
  use MooseX::POE::SweetArgs;
  # declare events like usual
  event on_success =&gt; sub {
    # unpack args like a Perl sub, not a POE event
    my ($self, $foo, $bar) = @_;
    ...
    POE::Kernel-&gt;yield('foo');
    ...
  };</code></pre><h2>DESCRIPTION</h2>
<p>Normally, when using MooseX::POE, subs declared as events need to use POE macros for unpacking @_, e.g.:</p>

<pre>  my ($self, $foo, $bar) = @_[OBJECT, ARG0..$#_];
</pre>
<p>Using MooseX::POE::SweetArgs as a metaclass lets you avoid this, and just use @_ as normal:</p>

<pre>  my ($self, $foo, $bar) = @_;
</pre>
<p>Since the POE kernel is a singleton, you can access it using class methods, as shown in the synopsis.</p>
<p>In all other respects, this behaves exactly like MooseX::POE</p> <h2>AUTHORS</h2>
<ul> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Ash Berlin &lt;ash@cpan.org&gt;</li> <li>Chris Williams &lt;chris@bingosnet.co.uk&gt;</li> <li>Yuval (nothingmuch) Kogman</li> <li>Torsten Raudssus &lt;torsten@raudssus.de&gt; &lt;http://www.raudssus.de/&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Chris Prather, Ash Berlin, Chris Williams, Yuval Kogman, Torsten Raudssus.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
