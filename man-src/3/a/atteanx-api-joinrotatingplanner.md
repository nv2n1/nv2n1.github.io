---
title: "AtteanX::API::JoinRotatingPlanner(3)"
name: "atteanx-api-joinrotatingplanner"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-api-joinrotatingplanner/"
description: "AtteanX::API::JoinRotatingPlanner – Query planning role to produce alternative join plans"
---

<p>AtteanX::API::JoinRotatingPlanner – Query planning role to produce alternative join plans</p> <h2>VERSION</h2>
<p>This document describes AtteanX::API::JoinRotatingPlanner version 0.035</p> <h2>DESCRIPTION</h2>
<p>The AtteanX::API::JoinRotatingPlanner role, when used with Attean::QueryPlanner, produces alternatives for join query plans. Specifically, joins of the form (A⋈B)⋈C are rotated to A⋈(B⋈C), with the ability to coalesce B⋈C (e.g. for adjacent BGPs).</p> <h2>REQUIRED METHODS</h2>
<dl> 
<dt>allow_join_rotation( $join_plan )</dt> 
<dd>Returns true if join rotation should be attempted on the given join plan.</dd> 
<dt>coalesce_rotated_join( $join_plan )</dt> 
<dd>Given a Attean::API::Plan::Join plan $join_plan, returns a list of equivalent plans. This is useful when the join can be reduced to a more fundamental plan type, such as merging two adjacent BGP plans into a single plan.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
