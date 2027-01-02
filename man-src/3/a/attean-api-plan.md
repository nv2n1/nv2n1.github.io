---
title: "Attean::API::Plan(3)"
name: "attean-api-plan"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-api-plan/"
description: "Attean::API::Plan – Query plan"
---

<p>Attean::API::Plan – Query plan</p> <h2>VERSION</h2>
<p>This document describes Attean::API::Plan version 0.035</p> <h2>DESCRIPTION</h2>
<p>The Attean::API::Plan role defines a common API for all query plans.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>&quot;cost&quot;</dt> 
 
<dt>&quot;distinct&quot;</dt> 
 
<dt>&quot;item_type&quot;</dt> 
 
<dt>&quot;in_scope_variables&quot;</dt> 
 
<dt>&quot;ordered&quot;</dt> 

</dl> <h2>REQUIRED METHODS</h2>
<p>The following methods are required by the Attean::API::Plan role:</p>
<dl> 
<dt>impl( $model )</dt> 
<dd>Returns a code reference that when called (without arguments), returns an Attean::API::Iterator object.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;has_cost&quot;</dt> 
 
<dt>&quot;as_string&quot;</dt> 
<dd>Returns a tree-structured string representation of this plan, including children.</dd> 
<dt>evaluate( $model )</dt> 
<dd>Evaluates this plan and returns the resulting iterator.</dd> 
<dt>in_scope_variables_union( @plans )</dt> 
<dd>Returns the set union of &quot;in_scope_variables&quot; of the given plan objects.</dd> 
<dt>subplans_of_type_are_variable_connected( $type )</dt> 
<dd>Returns true if the subpatterns of the given $type are all connected through their &quot;in_scope_variables&quot;, false otherwise (implying a cartesian product if the connecting plans perform some form of join.</dd> 
<dt>children_are_variable_connected( $type )</dt> 
<dd>Returns true if the children of this plan are all connected through their &quot;in_scope_variables&quot;, false otherwise (implying a cartesian product if this plan performs some form of join.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
