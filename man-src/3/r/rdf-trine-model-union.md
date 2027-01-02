---
title: "RDF::Trine::Model::Union(3)"
name: "rdf-trine-model-union"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-model-union/"
description: "RDF::Trine::Model::Union – Union models for joining multiple stores together"
---

<p>RDF::Trine::Model::Union – Union models for joining multiple stores together</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Model::Union version 1.019</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Model class.</p>
<dl> 
<dt>&quot;new ( @stores )&quot;</dt> 
<dd>Returns a new union-model over the list of supplied rdf stores.</dd> 
<dt>&quot;add_statement ( $statement [, $context] )&quot;</dt> 
<dd>Adds the specified $statement to the first rdf store.</dd> 
<dt>&quot;remove_statement ( $statement [, $context])&quot;</dt> 
<dd>Removes the specified $statement from all of the rdf stores.</dd> 
<dt>&quot;remove_statements ( $subject, $predicate, $object [, $context])&quot;</dt> 
<dd>Removes all statements matching the supplied $statement pattern from all of the rdf stores.</dd> 
<dt>&quot;count_statements ($subject, $predicate, $object)&quot;</dt> 
<dd>Returns a count of all the statements matching the specified subject, predicate and objects. Any of the arguments may be undef to match any value.</dd> 
<dt>&quot;get_statements ($subject, $predicate, $object [, $context] )&quot;</dt> 
<dd>Returns a stream object of all statements matching the specified subject, predicate and objects from all of the rdf stores. Any of the arguments may be undef to match any value.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
