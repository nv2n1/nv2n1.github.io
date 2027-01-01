---
title: "Data::Perl::String::MooseLike(3)"
name: "data-perl-string-mooselike"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-perl-string-mooselike/"
description: "Data::Perl::String::MooseLike – data::Perl::String subclass that simulates Moose's native traits."
---

<p>Data::Perl::String::MooseLike – data::Perl::String subclass that simulates Moose's native traits.</p> <h2>VERSION</h2>
<p>version 0.001009</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Perl::Collection::String::MooseLike;
  my $string = Data::Perl::Collection::String::MooseLike-&gt;new("this is a string\n");
  $string-&gt;chomp;
  $string-&gt;substr(); # etc</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a wrapper and methods for interacting with a string. All methods are written to emulate/match existing behavior that exists with Moose's native traits. You should probably be looking at Data::Perl's documentation instead.</p> <h2>SEE ALSO</h2>
<ul> <li>Data::Perl</li> <li>Data::Perl::Role::Collection::String</li>
</ul> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Matthew Phillips &lt;mattp@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
