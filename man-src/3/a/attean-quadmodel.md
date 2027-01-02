---
title: "Attean::QuadModel(3)"
name: "attean-quadmodel"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-quadmodel/"
description: "Attean::QuadModel – RDF model backed by a quad-store"
---

<p>Attean::QuadModel – RDF model backed by a quad-store</p> <h2>VERSION</h2>
<p>This document describes Attean::QuadModel version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;
  my $model = Attean::QuadModel-&gt;new( store =&gt; $store );</code></pre><h2>DESCRIPTION</h2>
<p>The Attean::QuadModel class represents a model that is backed by a single Attean::API::QuadStore object. It conforms to the Attean::API::Model role.</p>
<p>The Attean::QuadModel constructor requires one named argument:</p>
<dl> 
<dt>store</dt> 
<dd>A Attean::API::QuadStore object representing the backing quad-store.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;get_quads ( $subject, $predicate, $object, $graph )&quot;</dt> 
<dd>Returns an Attean::API::Iterator for quads in the model that match the supplied $subject, $predicate, $object, and $graph. Any of these terms may be undefined or a Attean::API::Variable object, in which case that term will be considered as a wildcard for the purposes of matching. <p>The returned iterator conforms to both Attean::API::Iterator and Attean::API::QuadIterator.</p> </dd> 
<dt>&quot;plans_for_algebra( $algebra, $model, $active_graphs, $default_graphs )&quot;</dt> 
<dd>Delegates to the underlying store if the store consumes Attean::API::CostPlanner.</dd> 
<dt>cost_for_plan( $plan )</dt> 
<dd>Delegates to the underlying store if the store consumes Attean::API::CostPlanner.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
