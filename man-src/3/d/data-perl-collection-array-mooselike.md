---
title: "Data::Perl::Collection::Array::MooseLike(3)"
name: "data-perl-collection-array-mooselike"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-perl-collection-array-mooselike/"
description: "Data::Perl::Collection::Array::MooseLike – Collection::Array subclass that simulates Moose's native traits."
---

<p>Data::Perl::Collection::Array::MooseLike – Collection::Array subclass that simulates Moose's native traits.</p> <h2>VERSION</h2>
<p>version 0.001009</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Perl::Collection::Array::MooseLike;
  my $array = Data::Perl::Collection::Array::MooseLike-&gt;new(qw/a b c d/);
  my $scalar_context = $array-&gt;splice(0, 2); # removes and returns b
  my @list_context = $array-&gt;splice(0, 2); # returns and removes (b, c)</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a wrapper and methods for interacting with an array. All methods are written to emulate/match existing behavior that exists with Moose's native traits.</p> <h2>DIFFERENCES IN FUNCTIONALITY</h2>
<dl> 
<dt><b>splice($args, ...)</b></dt> 
<dd>Just like Perl's builtin splice. In scalar context, this returns the last element removed, or undef if no elements were removed. In list context, this returns all the elements removed from the array. <p>This method requires at least one argument.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>Data::Perl</li> <li>Data::Perl::Role::Collection::Array</li>
</ul> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Matthew Phillips &lt;mattp@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
