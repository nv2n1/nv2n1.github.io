---
title: "Attean::Blank(3)"
name: "attean-blank"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-blank/"
description: "Attean::Blank – RDF blank nodes"
---

<p>Attean::Blank – RDF blank nodes</p> <h2>VERSION</h2>
<p>This document describes Attean::Blank version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;
  my $term = Attean::Blank-&gt;new('b1');
  $term-&gt;ntriples_string; # _:b1</code></pre><h2>DESCRIPTION</h2>
<p>The Attean::Blank class represents RDF blank nodes. It conforms to the Attean::API::Blank role.</p> <h2>ROLES</h2>
<p>This role consumes Attean::API::Blank, which provides the following methods:</p>
<dl> 
<dt>&quot;value&quot;</dt> 

</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
