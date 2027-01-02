---
title: "Attean::API::Term(3)"
name: "attean-api-term"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-api-term/"
description: "Attean::API::Term – RDF Terms"
---

<p>Attean::API::Term – RDF Terms</p> <h2>VERSION</h2>
<p>This document describes Attean::API::Term version 0.035</p> <h2>DESCRIPTION</h2>
<p>The Attean::API::Term role defines a common API for all RDF terms.</p> <h2>REQUIRED METHODS</h2>
<p>The following methods are required by the Attean::API::Term role:</p>
<dl> 
<dt>&quot;value&quot;</dt> 
<dd>Returns the term's value string.</dd> 
<dt>&quot;ntriples_string&quot;</dt> 
<dd>Returns an N-Triples-compatible string serialization.</dd>
</dl> <h2>METHODS</h2>
<p>This role provides default implementations of the following methods:</p>
<dl> 
<dt>&quot;as_string&quot;</dt> 
<dd>Returns a string serialization of the term.</dd> 
<dt>&quot;ebv&quot;</dt> 
<dd>Returns true if the term has a true SPARQL &quot;effective boolean value&quot;, false otherwise.</dd> 
<dt>&quot;order ( $other )&quot;</dt> 
<dd>Similar to &quot;compare&quot;, but provides the ordering semantics of ORDER BY.</dd> 
<dt>sameTerms( $other )</dt> 
 
<dt>sameTerms( $other )</dt> 
 
<dt>sameTerms( $other )</dt> 

</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
