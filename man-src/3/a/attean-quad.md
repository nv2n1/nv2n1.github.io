---
title: "Attean::Quad(3)"
name: "attean-quad"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-quad/"
description: "Attean::Quad – RDF Quads"
---

<p>Attean::Quad – RDF Quads</p> <h2>VERSION</h2>
<p>This document describes Attean::Quad version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;
  my $quad = Attean::Quad-&gt;new( $s, $p, $o, $g );</code></pre><h2>DESCRIPTION</h2>
<p>The Attean::Quad class represents an RDF quad. It conforms to the Attean::API::Quad role.</p> <h2>ROLES</h2>
<p>This class consumes Attean::API::Quad.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;subject&quot;</dt> 
 
<dt>&quot;predicate&quot;</dt> 
 
<dt>&quot;object&quot;</dt> 
 
<dt>&quot;graph&quot;</dt> 

</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
