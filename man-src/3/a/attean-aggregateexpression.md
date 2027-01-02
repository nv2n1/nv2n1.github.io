---
title: "Attean::AggregateExpression(3)"
name: "attean-aggregateexpression"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-aggregateexpression/"
description: "Attean::AggregateExpression – Representation of aggregate expression trees"
---

<p>Attean::AggregateExpression – Representation of aggregate expression trees</p> <h2>VERSION</h2>
<p>This document describes Attean::AggregateExpression version 0.035</p> <h2>DESCRIPTION</h2>
<p>The Attean::AggregateExpression class represents an expression tree where the root node is an aggregate operation (e.g. SUM(?a) or COALESCE(?a/?b, ?c, 0)).</p> <h2>ROLES</h2>
<p>This role consumes the Attean::API::AggregateExpression role.</p> <h2>ATTRIBUTES</h2>
<p>The following attributes exist:</p>
<dl> 
<dt>&quot;operator&quot;</dt> 
<dd>The name of the aggregate operator, from the allowable set: COUNT, SUM, MIN, MAX, AVG, GROUP_CONCAT, SAMPLE.</dd> 
<dt>&quot;scalar_vars&quot;</dt> 
<dd>A HASH reference of scalar variables. The only scalar variable defined for SPARQL 1.1 is 'seperator', a string separator used with the GROUP_CONCAT aggregate.</dd> 
<dt>&quot;distinct&quot;</dt> 
<dd>A boolean indicating whether the aggregate should operate over distinct term sets, or full multisets.</dd> 
<dt>&quot;variable&quot;</dt> 
<dd>A Attean::API::Variable object which will be bound to the produced aggregate value in results.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
