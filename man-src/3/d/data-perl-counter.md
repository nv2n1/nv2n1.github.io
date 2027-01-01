---
title: "Data::Perl::Counter(3)"
name: "data-perl-counter"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-perl-counter/"
description: "Data::Perl::Counter – Wrapping class for a simple numeric counter."
---

<p>Data::Perl::Counter – Wrapping class for a simple numeric counter.</p> <h2>VERSION</h2>
<p>version 0.002011</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Perl qw/counter/;
  my $c = counter(4);
  $c-&gt;inc;   # $c == 5
  $c-&gt;reset; # $c == 0</code></pre><h2>DESCRIPTION</h2>
<p>This class is a simple consumer of the Data::Perl::Role::Counter role, which provides all functionality. You probably want to look there instead.</p> <h2>AUTHOR</h2>
<p>Matthew Phillips &lt;mattp@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Matthew Phillips &lt;mattp@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
