---
title: "RDF::Trine::Statement::Quad(3)"
name: "rdf-trine-statement-quad"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-statement-quad/"
description: "RDF::Trine::Statement::Quad – Class for quads and quad patterns"
---

<p>RDF::Trine::Statement::Quad – Class for quads and quad patterns</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Statement::Quad version 1.019</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Statement class.</p>
<dl> 
<dt>&quot;new ( $s, $p, $o, $c )&quot;</dt> 
<dd>Returns a new Quad structure.</dd> 
<dt>&quot;nodes&quot;</dt> 
<dd>Returns the subject, predicate and object of the triple pattern.</dd> 
<dt>&quot;node_names&quot;</dt> 
<dd>Returns the method names for accessing the nodes of this statement.</dd> 
<dt>&quot;graph&quot;</dt> 
 
<dt>&quot;context&quot;</dt> 
<dd>Returns the graph node of the quad pattern.</dd> 
<dt>&quot;sse&quot;</dt> 
<dd>Returns the SSE string for this algebra expression.</dd> 
<dt>&quot;type&quot;</dt> 
<dd>Returns the type of this algebra expression.</dd> 
<dt>&quot;clone&quot;</dt> 
 
<dt>&quot;from_redland ( $statement, $name )&quot;</dt> 
<dd>Given a RDF::Redland::Statement object and a graph name, returns a perl-native RDF::Trine::Statement::Quad object.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
