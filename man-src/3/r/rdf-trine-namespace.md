---
title: "RDF::Trine::Namespace(3)"
name: "rdf-trine-namespace"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-namespace/"
description: "RDF::Trine::Namespace – Abbreviated syntax for constructing RDF node objects"
---

<p>RDF::Trine::Namespace – Abbreviated syntax for constructing RDF node objects</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Namespace version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code>    use RDF::Trine::Namespace qw(rdf);
    my $foaf = RDF::Trine::Namespace-&gt;new( 'http://xmlns.com/foaf/0.1/' );
    my $pred = $foaf-&gt;name;
    my $type = $rdf-&gt;type;
    print $pred-&gt;as_string; # '[http://xmlns.com/foaf/0.1/name]'</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an abbreviated syntax for creating RDF::Trine::Node objects for URIs sharing common namespaces. The module provides a constructor for creating namespace objects which may be used for constructing Node objects. Calling any method (other than 'import', 'new', 'uri' or 'AUTOLOAD') on the namespace object will return a RDF::Trine::Node object representing the URI of the method name appended to the namespace.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;uri&quot;</dt> 
<dd>Returns the URI node object for the namespace, with an optional path argument added to the end of it.</dd> 
<dt>&quot;uri_value&quot;</dt> 
<dd>Returns the URI/IRI value of this namespace.</dd>
</dl> <h2>DEPENDENCIES</h2>
<p>XML::Namespace</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
