---
title: "Data::Perl::Collection::Hash::MooseLike(3)"
name: "data-perl-collection-hash-mooselike"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-perl-collection-hash-mooselike/"
description: "Data::Perl::Collection::Hash::MooseLike – Collection::Hash subclass that simulates Moose's native traits."
---

<p>Data::Perl::Collection::Hash::MooseLike – Collection::Hash subclass that simulates Moose's native traits.</p> <h2>VERSION</h2>
<p>version 0.001009</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Perl::Collection::Hash::MooseLike;
  my $hash = Data::Perl::Collection::Hash::MooseLike-&gt;new(a =&gt; 1, b =&gt; 2);
  $hash-&gt;values; # (1, 2)
  $hash-&gt;set('foo', 'bar'); # (a =&gt; 1, b =&gt; 2, foo =&gt; 'bar')</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a wrapper and methods for interacting with a hash. All methods are written to emulate/match existing behavior that exists with Moose's native traits.</p> <h2>DIFFERENCES IN FUNCTIONALITY</h2>
<dl> 
<dt><b>get($key, </b><b>$key</b><b>, ...)</b></dt> 
<dd>Returns values from the hash. <p>In list context it returns a list of values in the hash for the given keys. In scalar context it returns the value for the last key specified.</p> </dd> 
<dt><b>set($key, </b><b>$value</b><b>, ...)</b></dt> 
<dd>Sets the elements in the hash to the given values. It returns the new values set for each key, in the same order as the keys passed to the method. <p>This method requires at least two arguments, and expects an even number of arguments.</p> </dd> 
<dt><b>delete($key, </b><b>$key</b><b>, ...)</b></dt> 
<dd>Removes the elements with the given keys. <p>In list context it returns a list of values in the hash for the deleted keys. In scalar context it returns the value for the last key specified.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>Data::Perl</li> <li>Data::Perl::Role::Collection::Hash</li>
</ul> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Matthew Phillips &lt;mattp@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
