---
title: "Attean::API::Expression(3)"
name: "attean-api-expression"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-api-expression/"
description: "Attean::API::Expression – SPARQL expressions"
---

<p>Attean::API::Expression – SPARQL expressions</p> <h2>VERSION</h2>
<p>This document describes Attean::API::Expression version 0.035</p> <h2>DESCRIPTION</h2>
<p>The Attean::API::Expression role defines a common API for SPARQL expressions consisting of logical, numeric, and function operators, constant terms, and variables. Expressions may be evaluated in the context of a Attean::API::Result object, and either return a Attean::API::Term object or throw a type error exception.</p> <h2>ROLES</h2>
<p>This role consumes the Attean::API::DirectedAcyclicGraph role which provide the following methods:</p>
<dl> 
<dt>&quot;is_leaf&quot;</dt> 
 
<dt>&quot;walk( prefix =&gt; \&amp;pre_cb, postfix =&gt; \&amp;pre_cb )&quot;</dt> 
 
<dt>&quot;cover( prefix =&gt; \&amp;pre_cb, postfix =&gt; \&amp;pre_cb )&quot;</dt> 

</dl>
<p>and the following attributes:</p>
<dl> 
<dt>&quot;children&quot;</dt> 

</dl> <h2>ATTRIBUTES</h2>
<p>The following attributes exist:</p>
<dl> 
<dt>&quot;operator&quot;</dt> 
<dd>A string indicating the expression operator (e.g. '+' or '||').</dd>
</dl> <h2>REQUIRED METHODS</h2>
<p>The following methods are required by the Attean::API::Expression role:</p>
<dl> 
<dt>&quot;as_string&quot;</dt> 
<dd>Returns a string serialization of the expression object.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
