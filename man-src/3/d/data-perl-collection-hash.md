---
title: "Data::Perl::Collection::Hash(3)"
name: "data-perl-collection-hash"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-perl-collection-hash/"
description: "Data::Perl::Collection::Hash – Wrapping class for Perl's built in hash structure."
---

<p>Data::Perl::Collection::Hash – Wrapping class for Perl's built in hash structure.</p> <h2>VERSION</h2>
<p>version 0.002011</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Perl qw/hash/;
  my $hash = hash(a =&gt; 1, b =&gt; 2);
  $array-&gt;push(5);
  $hash-&gt;values; # (1, 2)
  $hash-&gt;set('foo', 'bar'); # (a =&gt; 1, b =&gt; 2, foo =&gt; 'bar')</code></pre><h2>DESCRIPTION</h2>
<p>This class is a simple consumer of the Data::Perl::Role::Collection::Hash role, which provides all functionality. You probably want to look there instead.</p> <h2>AUTHOR</h2>
<p>Matthew Phillips &lt;mattp@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Matthew Phillips &lt;mattp@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
