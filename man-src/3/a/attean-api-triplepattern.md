---
title: "Attean::API::TriplePattern(3)"
name: "attean-api-triplepattern"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-api-triplepattern/"
description: "Attean::API::TriplePattern – Role representing triple patterns"
---

<p>Attean::API::TriplePattern – Role representing triple patterns</p> <h2>VERSION</h2>
<p>This document describes Attean::API::TriplePattern version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;</code></pre><h2>DESCRIPTION</h2>
<p>This is a Moo role representing triple patterns.</p> <h2>ROLES</h2>
<p>This role consumes Attean::API::TripleOrQuadPattern and Attean::API::Binding, which provide the following methods:</p>
<dl> 
<dt>&quot;mapping&quot;</dt> 
 
<dt>&quot;values&quot;</dt> 
 
<dt>&quot;tuples_string&quot;</dt> 
 
<dt>&quot;as_string&quot;</dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;variables&quot;</dt> 
<dd>Returns the list of variable names: &quot;qw(subject predicate object)&quot;.</dd> 
<dt>value( $key )</dt> 
<dd>Returns the Attean::API::Term value bound to the variable named $key (which must be present in the &quot;variables&quot; list), undef otherwise.</dd> 
<dt>as_quad_pattern( $graph )</dt> 
<dd>Returns a new Attean::QuadPattern object with the referent's subject, predicate, and object, and the supplied $graph.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
