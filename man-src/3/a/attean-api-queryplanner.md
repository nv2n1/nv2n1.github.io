---
title: "Attean::API::QueryPlanner(3)"
name: "attean-api-queryplanner"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-api-queryplanner/"
description: "Attean::API::IDPJoinPlanner – Iterative dynamic programming query planning role"
---

<p>Attean::API::IDPJoinPlanner – Iterative dynamic programming query planning role</p> <h2>VERSION</h2>
<p>This document describes Attean::API::IDPJoinPlanner version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  extends 'Attean::QueryPlanner';
  with 'Attean::API::IDPJoinPlanner';</code></pre><h2>DESCRIPTION</h2>
<p>The Attean::API::IDPJoinPlanner role provides a query planner the &quot;joins_for_plan_alternatives&quot; method, as well as the cost estimation methods that consume the Attean::API::CostPlanner role.</p>   <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p> <h2>REFERENCES</h2>
<p>The seminal reference for Iterative Dynamic Programming is &quot;Iterative dynamic programming: a new class of query optimization algorithms&quot; by D. Kossmann and K. Stocker, ACM Transactions on Database Systems (2000).</p>
<p>The heuristics to order triple patterns in this module is influenced by The ICS-FORTH Heuristics-based SPARQL Planner (HSP) &lt;http://www.ics.forth.gr/isl/index_main.php?l=e&amp;c=645&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
