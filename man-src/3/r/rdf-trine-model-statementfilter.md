---
title: "RDF::Trine::Model::StatementFilter(3)"
name: "rdf-trine-model-statementfilter"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-model-statementfilter/"
description: "RDF::Trine::Model::StatementFilter – Model for filtering statements based on a user-specified criteria"
---

<p>RDF::Trine::Model::StatementFilter – Model for filtering statements based on a user-specified criteria</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Model::StatementFilter version 1.019</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Model class.</p>
<dl> 
<dt>&quot;new ( $store )&quot;</dt> 
<dd>Returns a new statement-filter model.</dd> 
<dt>&quot;count_statements ($subject, $predicate, $object)&quot;</dt> 
<dd>Returns a count of all the statements matching the specified subject, predicate and objects. Any of the arguments may be undef to match any value.</dd> 
<dt>&quot;get_statements ($subject, $predicate, $object [, $context] )&quot;</dt> 
<dd>Returns a stream object of all statements matching the specified subject, predicate and objects from all of the rdf stores. Any of the arguments may be undef to match any value.</dd> 
<dt>&quot;get_pattern ( $bgp [, $context] )&quot;</dt> 
<dd>Returns a stream object of all bindings matching the specified graph pattern.</dd> 
<dt>&quot;apply_rules ( $statement )&quot;</dt> 
 
<dt>&quot;rules&quot;</dt> 
<dd>Returns a list of all rules in the inferencing model.</dd> 
<dt>&quot;add_rule ( \&amp;rule )&quot;</dt> 
<dd>Adds a rule to the inferencing model. The rule should be a CODE reference that, when passed a statement object, will return true if the statement should be allowed in the model, false if it should be filtered out.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
