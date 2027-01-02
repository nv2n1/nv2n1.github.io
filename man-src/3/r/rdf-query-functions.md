---
title: "RDF::Query::Functions(3)"
name: "rdf-query-functions"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-functions/"
description: "RDF::Query::Functions – Standard Extension Functions"
---

<p>RDF::Query::Functions – Standard Extension Functions</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Functions version 2.919.</p> <h2>DESCRIPTION</h2>
<p>This stub module simply loads all other modules named &quot;RDF::Query::Functions::*&quot;. Each of those modules has an &quot;install&quot; method that simply adds coderefs to %RDF::Query::functions.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;install_function ( $uri, \&amp;func )&quot;</dt> 
 
<dt>&quot;install_function ( \@uris, \&amp;func )&quot;</dt> 
<dd>Install the supplied CODE reference as the implementation for the given function URI(s).</dd>
</dl> <h2>SEE ALSO</h2>
<p>RDF::Query::Functions::SPARQL, RDF::Query::Functions::Xpath, RDF::Query::Functions::Jena, RDF::Query::Functions::Geo, RDF::Query::Functions::Kasei.</p> <h2>AUTHOR</h2>
<pre> Gregory Williams &lt;gwilliams@cpan.org&gt;,
 Toby Inkster &lt;tobyink@cpan.org&gt;.
</pre>
