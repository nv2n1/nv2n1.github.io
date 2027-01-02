---
title: "RDF::Trine::Iterator::JSONHandler(3)"
name: "rdf-trine-iterator-jsonhandler"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-iterator-jsonhandler/"
description: "RDF::Trine::Iterator::JSONHandler – JSON Handler for parsing SPARQL JSON Results format"
---

<p>RDF::Trine::Iterator::JSONHandler – JSON Handler for parsing SPARQL JSON Results format</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Iterator::JSONHandler version 1.019</p> <h2>STATUS</h2>
<p>This module's API and functionality should be considered unstable. In the future, this module may change in backwards-incompatible ways, or be removed entirely. If you need functionality that this module provides, please get in touch &lt;http://www.perlrdf.org/&gt;.</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Iterator::JSONHandler;
 my $handler = RDF::Trine::Iterator::JSONHandler-&gt;new();
 my $iter = $handler-&gt;parse( $json );</code></pre><h2>METHODS</h2>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Returns a new JSON SPARQL Results parser object.</dd> 
<dt>&quot;parse ( $json )&quot;</dt> 
<dd>Returns a RDF::Trine::Iterator object containing the data from the supplied JSON in JSON SPARQL Results format.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
