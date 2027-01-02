---
title: "Attean::API::AggregateExpression(3)"
name: "attean-api-aggregateexpression"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-api-aggregateexpression/"
description: "Attean::API::AggregateExpression – Role representing an aggregate expression tree"
---

<p>Attean::API::AggregateExpression – Role representing an aggregate expression tree</p> <h2>VERSION</h2>
<p>This document describes Attean::API::AggregateExpression version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;</code></pre><h2>DESCRIPTION</h2>
<p>This is a Moo role representing aggregate expressions.</p> <h2>ROLES</h2>
<p>This role consumes Attean::API::DirectedAcyclicGraph.</p> <h2>REQUIRED METHODS</h2>
<p>Classes consuming this role must provide the following methods:</p>
<dl> 
<dt>operator()</dt> 
<dd>The name of the aggregate operator.</dd> 
<dt>scalar_vars()</dt> 
<dd>A HASH reference of scalar variables. The only scalar variable defined for SPARQL 1.1 is 'seperator', a string separator used with the GROUP_CONCAT aggregate.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
