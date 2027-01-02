---
title: "Attean::IDPQueryPlanner(3)"
name: "attean-idpqueryplanner"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-idpqueryplanner/"
description: "Attean::IDPQueryPlanner – Iterative dynamic programming query planner"
---

<p>Attean::IDPQueryPlanner – Iterative dynamic programming query planner</p> <h2>VERSION</h2>
<p>This document describes Attean::IDPQueryPlanner version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;
  my $planner = Attean::IDPQueryPlanner-&gt;new();
  my $default_graphs = [ Attean::IRI-&gt;new('http://example.org/') ];
  my $plan = $planner-&gt;plan_for_algebra( $algebra, $model, $default_graphs );
  my $iter = $plan-&gt;evaluate($model);
  my $iter = $e-&gt;evaluate( $model );</code></pre><h2>DESCRIPTION</h2>
<p>The Attean::IDPQueryPlanner class implements a query planner using the iterative dynamic programming approach.</p>   <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
