---
title: "Attean::Plan(3)"
name: "attean-plan"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-plan/"
description: "Attean::Plan – Representation of SPARQL query plan operators"
---

<p>Attean::Plan – Representation of SPARQL query plan operators</p> <h2>VERSION</h2>
<p>This document describes Attean::Plan version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;</code></pre><h2>DESCRIPTION</h2>
<p>This is a utility package that defines all the Attean query plan classes in the Attean::Plan namespace:</p>
<ul> <li>Attean::Plan::Quad <p>Evaluates a quad pattern against the model.</p> </li> <li>Attean::Plan::NestedLoopJoin <p>Evaluates a join (natural-, anti-, or left-) using a nested loop.</p> </li> <li>Attean::Plan::HashJoin <p>Evaluates a join (natural-, anti-, or left-) using a hash join.</p> </li> <li>Attean::Plan::Construct</li> <li>Attean::Plan::Describe</li> <li>Attean::Plan::EBVFilter <p>Filters results from a sub-plan based on the effective boolean value of a named variable binding.</p> </li> <li>Attean::Plan::Merge <p>Evaluates a set of sub-plans, returning the merged union of results, preserving ordering.</p> </li> <li>Attean::Plan::Union <p>Evaluates a set of sub-plans, returning the union of results.</p> </li> <li>Attean::Plan::Extend <p>Evaluates a sub-plan, and extends each result by evaluating a set of expressions, binding the produced values to new variables.</p> </li> <li>Attean::Plan::HashDistinct <p>Evaluates a sub-plan, and returns distinct results by checking a persistent hash of already-seen results.</p> </li> <li>Attean::Plan::Unique <p>Evaluates an already-ordered sub-plan, and returns distinct results by filtering out sequential duplicates.</p> </li> <li>Attean::Plan::Slice <p>Evaluates a sub-plan, and returns the results after optionally skipping some number of results (&quot;offset&quot;) and limiting the total number of returned results (&quot;limit&quot;).</p> </li> <li>Attean::Plan::Project <p>Evaluates a sub-plan and returns projected results by only keeping a fixed-set of variable bindings in each result.</p> </li> <li>Attean::Plan::OrderBy <p>Evaluates a sub-plan and returns the results after fully materializing and sorting is applied.</p> </li> <li>Attean::Plan::Service <p>Evaluates a SPARQL query against a remote endpoint.</p> </li> <li>Attean::Plan::Table <p>Returns a constant set of results.</p> </li> <li>Attean::Plan::Iterator <p>Returns a constant set of results.</p> <p>Be aware that if the iterator being wrapped is not repeatable (consuming the Attean::API::RepeatableIterator role), then this plan may only be evaluated once.</p> <p>A size estimate may be given if it is available. If the iterator is an Attean::ListIterator, the size of that iterator will be used.</p> </li> <li>Attean::Plan::ALPPath</li> <li>Attean::Plan::Exists <p>Returns an iterator containing a single boolean term indicating whether any results were produced by evaluating the sub-plan.</p> </li> <li>Attean::Plan::Aggregate</li> <li>Attean::Plan::Unfold</li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
