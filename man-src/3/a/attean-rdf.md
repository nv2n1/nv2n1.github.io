---
title: "Attean::RDF(3)"
name: "attean-rdf"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-rdf/"
description: "Attean::RDF – Utility package for exporting shorthand functions for constructing RDF objects"
---

<p>Attean::RDF – Utility package for exporting shorthand functions for constructing RDF objects</p> <h2>VERSION</h2>
<p>This document describes Attean::RDF version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean::RDF;
  
  my $s = blank('b');
  my $p = iri('http://xmlns.com/foaf/0.1/name');
  my $o = langliteral("Eve", "en");
  my $triple = triple($s, $p, $o);
  say $triple-&gt;as_string; # _:b &lt;http://xmlns.com/foaf/0.1/name&gt; "Eve"@en .</code></pre><h2>DESCRIPTION</h2>
<p>This is a utility package for exporting shorthand functions for constructing RDF objects such as IRIs, Literals, Blanks, Triples, etc.</p> <h2>FUNCTIONS</h2>
<p>All of the functions defined in this package may be exported (and are exported by default).</p>
<dl> 
<dt>variable( $value )</dt> 
<dd>&quot;Attean::Variable-&gt;new($value)&quot;</dd> 
<dt>iri( $value )</dt> 
<dd>&quot;Attean::IRI-&gt;new($value)&quot;</dd> 
<dt>blank( $value )</dt> 
<dd>&quot;Attean::Blank-&gt;new($value)&quot;</dd> 
<dt>literal( $value )</dt> 
<dd>&quot;Attean::Literal-&gt;new($value)&quot;</dd> 
<dt>&quot;dtliteral( $value, $dt )&quot;</dt> 
<dd>&quot;Attean::Literal-&gt;new( value =&gt; $value, datatype =&gt; $dt )&quot;</dd> 
<dt>&quot;langliteral( $value, $lang )&quot;</dt> 
<dd>&quot;Attean::Literal-&gt;new( value =&gt; $value, language =&gt; $lang )&quot;</dd> 
<dt>triple( @terms )</dt> 
<dd>&quot;Attean::Triple-&gt;new( @terms )&quot;</dd> 
<dt>triplepattern( @terms )</dt> 
<dd>&quot;Attean::TriplePattern-&gt;new( @terms )&quot;</dd> 
<dt>quad( @terms )</dt> 
<dd>&quot;Attean::Quad-&gt;new( @terms )&quot;</dd> 
<dt>quadpattern( @terms )</dt> 
<dd>&quot;Attean::QuadPattern-&gt;new( @terms )&quot;</dd> 
<dt>bgp( @triplepatterns )</dt> 
<dd>&quot;Attean::Algebra::BGP-&gt;new( triples =&gt; \@triplepatterns )&quot;</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>IRI</p>
<p>&lt;http://www.ietf.org/rfc/rfc3987.txt&gt;</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
