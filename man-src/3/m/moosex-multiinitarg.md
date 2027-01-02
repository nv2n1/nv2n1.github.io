---
title: "MooseX::MultiInitArg(3)"
name: "moosex-multiinitarg"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-multiinitarg/"
description: "MooseX::MultiInitArg – Attributes with aliases for constructor arguments."
---

<p>MooseX::MultiInitArg – Attributes with aliases for constructor arguments.</p> <h2>SYNOPSIS</h2>
<pre><code>  package Thinger;
  use Moose;
        use MooseX::MultiInitArg;
  
  has 'data' =&gt; (
      metaclass =&gt; 'MultiInitArg',
      # For composability, you could use the following:
      # traits =&gt; ['MooseX::MultiInitArg::Trait'],
      is        =&gt; 'ro',
      isa       =&gt; 'Str',
      init_args =&gt; [qw(munge frobnicate)],
  );
  package main;
  # All these are equivalent
  my $foo = Thinger-&gt;new(data =&gt; 'foo');
  my $foo = Thinger-&gt;new(munge =&gt; 'foo');
  my $foo = Thinger-&gt;new(frobnicate =&gt; 'foo');</code></pre><h2>DESCRIPTION</h2>
<p>If you've ever wanted to be able to call an attribute any number of things while you're passing arguments to your object constructor, Now You Can.</p>
<p>The primary motivator is that I have some attributes that were named inconsistently, and I wanted to rename them without breaking backwards compatibility with my existing API.</p> <h2>AUTHOR</h2>
<p>Paul Driver, &quot;&lt;frodwith at cpan.org&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2013 by Paul Driver.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
