---
title: "AtteanX::Store::Memory(3)"
name: "atteanx-store-memory"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-store-memory/"
description: "AtteanX::Store::Memory – Simple in-memory RDF store"
---

<p>AtteanX::Store::Memory – Simple in-memory RDF store</p> <h2>VERSION</h2>
<p>This document describes AtteanX::Store::Memory version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code> use AtteanX::Store::Memory;</code></pre><h2>DESCRIPTION</h2>
<p>AtteanX::Store::Memory provides an in-memory quad-store.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>&quot;subject&quot;</dt> 
 
<dt>&quot;predicate&quot;</dt> 
 
<dt>&quot;object&quot;</dt> 
 
<dt>&quot;graph&quot;</dt> 

</dl> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the Attean::API::QuadStore class.</p>
<dl> 
<dt>&quot;new ()&quot;</dt> 
<dd>Returns a new memory-backed storage object.</dd> 
<dt>&quot;size&quot;</dt> 
<dd>Returns the number of quads in the store.</dd> 
<dt>&quot;get_quads ( $subject, $predicate, $object, $graph )&quot;</dt> 
<dd>Returns a stream object of all statements matching the specified subject, predicate and objects. Any of the arguments may be undef to match any value.</dd> 
<dt>&quot;get_graphs&quot;</dt> 
<dd>Returns an iterator over the Attean::API::Term objects comprising the set of graphs of the stored quads.</dd> 
<dt>&quot;add_quad ( $quad )&quot;</dt> 
<dd>Adds the specified $quad to the underlying model.</dd> 
<dt>&quot;remove_quad ( $statement )&quot;</dt> 
<dd>Removes the specified $statement from the underlying model.</dd> 
<dt>&quot;remove_quads ( $subject, $predicate, $object, $graph )&quot;</dt> 
<dd>Removes the specified $statement from the underlying model.</dd> 
<dt>create_graph( $graph )</dt> 
<dd>This is a no-op function for the memory quad-store.</dd> 
<dt>drop_graph( $graph )</dt> 
<dd>Removes all quads with the given $graph.</dd> 
<dt>clear_graph( $graph )</dt> 
<dd>Removes all quads with the given $graph.</dd> 
<dt>&quot;count_quads ( $subject, $predicate, $object, $graph )&quot;</dt> 
<dd>Returns a count of all the statements matching the specified subject, predicate, object, and graph. Any of the arguments may be undef to match any value.</dd> 
<dt>&quot;etag_value_for_quads&quot;</dt> 
<dd>If the store has the capability and knowledge to support caching, returns a persistent token that will remain consistent as long as the store's data doesn't change. This token is acceptable for use as an HTTP ETag.</dd> 
<dt>&quot;mtime_for_quads&quot;</dt> 
 
<dt>&quot;plans_for_algebra&quot;</dt> 
<dd>The store implements a cost-based query planner, but this method is reimplemented to hand the overall control of the planning process to an external planner by returning &quot;undef&quot;.</dd> 
<dt>&quot;cost_for_plan&quot;</dt> 
<dd>This store provides a cost estimate only for retrieving individual quad patterns in this method. It will allow other planners to estimate the cost for any other parts of the plan by returning &quot;undef&quot; for those parts.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf2/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
