---
title: "Attean::API::Triple(3)"
name: "attean-api-triple"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-api-triple/"
description: "Attean::API::Triple – Role representing triples"
---

<p>Attean::API::Triple – Role representing triples</p> <h2>VERSION</h2>
<p>This document describes Attean::API::Triple version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;</code></pre><h2>DESCRIPTION</h2>
<p>This is a Moo role representing triples.</p> <h2>ROLES</h2>
<p>This role consumes Attean::API::TriplePattern, Attean::API::TripleOrQuad, Attean::API::TripleOrQuadPattern and Attean::API::Binding, which provide the following methods:</p>
<dl> 
<dt>&quot;mapping&quot;</dt> 
 
<dt>&quot;variables&quot;</dt> 
 
<dt>&quot;values&quot;</dt> 
 
<dt>&quot;value&quot;</dt> 
 
<dt>&quot;tuples_string&quot;</dt> 
 
<dt>&quot;as_string&quot;</dt> 
 
<dt>&quot;as_quad_pattern&quot;</dt> 
 
<dt>&quot;apply_map&quot;</dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt>as_quad( $graph )</dt> 
<dd>Returns an Attean::Quad object with the referent's subject, predicate, and object, and the supplied $graph.</dd> 
<dt>&quot;subject&quot;</dt> 
 
<dt>&quot;predicate&quot;</dt> 
 
<dt>&quot;object&quot;</dt> 

</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
