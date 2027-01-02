---
title: "Attean::QueryPlanner(3)"
name: "attean-queryplanner"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-queryplanner/"
description: "Attean::QueryPlanner – Query planner"
---

<p>Attean::QueryPlanner – Query planner</p> <h2>VERSION</h2>
<p>This document describes Attean::QueryPlanner version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;
  my $planner = Attean::QueryPlanner-&gt;new();
  my $default_graphs = [ Attean::IRI-&gt;new('http://example.org/') ];
  my $plan = $planner-&gt;plan_for_algebra( $algebra, $model, $default_graphs );
  my $iter = $plan-&gt;evaluate($model);
  while (my $result = $iter-&gt;next()) {
    say $result-&gt;as_string;
  }</code></pre><h2>DESCRIPTION</h2>
<p>The Attean::QueryPlanner class is a base class implementing common behavior for query planners. Subclasses will need to consume or compose the Attean::API::JoinPlanner role.</p>
<p>Trivial sub-classes may consume Attean::API::NaiveJoinPlanner, while more complex planners may choose to implement complex join planning (e.g. Attean::IDPQueryPlanner).</p>  <h2>METHODS</h2>
<dl> 
<dt>new_temporary( $type )</dt> 
<dd>Returns a new unique (in the context of the query planner) ID string that may be used for things like fresh (temporary) variables. The $type string is used in the generated name to aid in identifying different uses for the names.</dd> 
<dt>&quot;plan_for_algebra( $algebra, $model, \@active_graphs, \@default_graphs )&quot;</dt> 
<dd>Returns the first plan returned from &quot;plans_for_algebra&quot;.</dd> 
<dt>&quot;plans_for_algebra( $algebra, $model, \@active_graphs, \@default_graphs )&quot;</dt> 
<dd>Returns Attean::API::Plan objects representing alternate query plans for evaluating the query $algebra against the $model, using the supplied $active_graph.</dd> 
<dt>&quot;simplify_path( $subject, $path, $object )&quot;</dt> 
<dd>Return a simplified Attean::API::Algebra object corresponding to the given property path.</dd> 
<dt>&quot;new_projection( $plan, $distinct, @variable_names )&quot;</dt> 
<dd>Return a new Attean::Plan::Project plan over $plan, projecting the named variables. $disctinct should be true if the caller can guarantee that the resulting plan will produce distinct results, false otherwise. <p>This method takes care of computing plan metadata such as the resulting ordering.</p> </dd> 
<dt>&quot;bgp_join_plans( $bgp, $model, \@active_graphs, \@default_graphs, \@interesting_order, \@plansA, \@plansB, ... )&quot;</dt> 
<dd>Returns a list of alternative plans for the join of a set of triples. The arguments @plansA, @plansB, etc. represent alternative plans for each triple participating in the join.</dd> 
<dt>&quot;group_join_plans( $model, \@active_graphs, \@default_graphs, \@interesting_order, \@plansA, \@plansB, ... )&quot;</dt> 
<dd>Returns a list of alternative plans for the join of a set of sub-plans. The arguments @plansA, @plansB, etc. represent alternative plans for each sub-plan participating in the join.</dd> 
<dt>&quot;joins_for_plan_alternatives( $model, \@active_graphs, \@default_graphs, $interesting, \@plan_A, \@plan_B, ... )&quot;</dt> 
<dd>Returns a list of alternative plans that may all be used to produce results matching the join of &quot;plan_A&quot;, &quot; plan_B &quot;&gt;, etc. Each plan array here (e.g. @plan_A) should contain equivalent plans.</dd> 
<dt>&quot;access_plans( $model, $active_graphs, $pattern )&quot;</dt> 
<dd>Returns a list of alternative Attean::API::Plan objects that may be used to produce results matching the Attean::API::TripleOrQuadPattern $pattern in the context of $active_graphs.</dd> 
<dt>&quot;join_plans( $model, \@active_graphs, \@default_graphs, \@plan_left, \@plan_right, $type [, $expr] )&quot;</dt> 
<dd>Returns a list of alternative plans for the join of one plan from @plan_left and one plan from @plan_right. The join $type must be one of 'inner', 'left', or 'minus', indicating the join algorithm to be used. If $type is 'left', then the optional $expr may be used to supply a filter expression that should be used by the SPARQL left-join algorithm.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
