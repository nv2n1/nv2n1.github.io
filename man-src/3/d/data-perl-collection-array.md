---
title: "Data::Perl::Collection::Array(3)"
name: "data-perl-collection-array"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-perl-collection-array/"
description: "Data::Perl::Collection::Array – Wrapping class for Perl's built in array structure."
---

<p>Data::Perl::Collection::Array – Wrapping class for Perl's built in array structure.</p> <h2>VERSION</h2>
<p>version 0.002011</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Perl qw/array/;
  my $array = array(1, 2, 3);
  $array-&gt;push(5);
  $array-&gt;grep(sub { $_ &gt; 2 })-&gt;map(sub { $_ ** 2 })-&gt;elements; # (3, 5);</code></pre><h2>DESCRIPTION</h2>
<p>This class is a simple consumer of the Data::Perl::Role::Collection::Array role, which provides all functionality. You probably want to look there instead.</p> <h2>AUTHOR</h2>
<p>Matthew Phillips &lt;mattp@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Matthew Phillips &lt;mattp@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
