---
title: "Data::Perl::String(3)"
name: "data-perl-string"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-perl-string/"
description: "Data::Perl::String – Wrapping class for Perl scalar strings."
---

<p>Data::Perl::String – Wrapping class for Perl scalar strings.</p> <h2>VERSION</h2>
<p>version 0.002011</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Perl qw/string/;
  my $string = string("foo\n");
  $string-&gt;chomp; # returns 1, $string == "foo"</code></pre><h2>DESCRIPTION</h2>
<p>This class is a simple consumer of the Data::Perl::Role::String role, which provides all functionality. You probably want to look there instead.</p> <h2>AUTHOR</h2>
<p>Matthew Phillips &lt;mattp@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Matthew Phillips &lt;mattp@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
