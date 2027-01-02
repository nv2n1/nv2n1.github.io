---
title: "Attean::Literal(3)"
name: "attean-literal"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-literal/"
description: "Attean::Literal – RDF Literals"
---

<p>Attean::Literal – RDF Literals</p> <h2>VERSION</h2>
<p>This document describes Attean::Literal version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;
  my $langterm = Attean::Literal-&gt;new(value =&gt; 'foo', language =&gt; 'en-US');
  $langterm-&gt;ntriples_string; # "foo"@en-US
  my $typeterm = Attean::Literal-&gt;new(value =&gt; '123', datatype =&gt; 'http://www.w3.org/2001/XMLSchema#integer');
  $langterm-&gt;ntriples_string; # "123"^^&lt;http://www.w3.org/2001/XMLSchema#integer&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The Attean::Literal class represents RDF literals. It conforms to the Attean::API::Literal role.</p> <h2>ATTRIBUTES</h2>
<p>The following attributes exist:</p>
<dl> 
<dt>&quot;value&quot;</dt> 
 
<dt>&quot;language&quot;</dt> 
 
<dt>&quot;datatype&quot;</dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;has_language&quot;</dt> 
<dd>Returns true if the literal has a language tag, false otherwise.</dd> 
<dt>&quot;true&quot;</dt> 
<dd>The xsd:true term.</dd> 
<dt>&quot;false&quot;</dt> 
<dd>The xsd:false term.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
