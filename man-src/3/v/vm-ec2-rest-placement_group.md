---
title: "VM::EC2::REST::placement_group(3)"
name: "vm-ec2-rest-placement_group"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-placement_group/"
description: "VM::EC2::REST::placement_group"
---

<pre><code> use VM::EC2 ':hpc'</code></pre><h2>METHODS</h2>
<p>Placement groups provide low latency and high-bandwidth connectivity between cluster instances within a single Availability Zone. Create a placement group and then launch cluster instances into it. Instances launched within a placement group participate in a full-bisection bandwidth cluster appropriate for HPC applications.</p>
<p>Implemented: <br/> CreatePlacementGroup <br/> DeletePlacementGroup <br/> DescribePlacementGroups</p> <h3>@groups = $ec2-&gt;describe_placement_groups(@group_names)</h3> <h3>@groups = $ec2-&gt;describe_placement_groups(\%filters)</h3> <h3>@groups = $ec2-&gt;describe_placement_groups(-group_name=&gt;\@ids,-filter=&gt;\%filters)</h3>
<p>This method will return information about cluster placement groups as a list of VM::EC2::PlacementGroup objects.</p>
<p>Optional arguments:</p>

<pre> -group_name         -- Scalar or arrayref of placement group names.
 -filter             -- Tags and other filters to apply.
</pre>
<p>The filters available are described fully at: http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/ApiReference-query-DescribePlacementGroups.html</p>

<pre>    group-name
    state
    strategy
</pre> <h3>$success = $ec2-&gt;create_placement_group($group_name)</h3> <h3>$success = $ec2-&gt;create_placement_group(-group_name=&gt;$name,-strategy=&gt;$strategy)</h3>
<p>Creates a placement group that cluster instances are launched into.</p>
<p>Required arguments: <br/> -group_name -- The name of the placement group to create</p>
<p>Optional: <br/> -strategy -- As of 2012-12-23, the only available option is 'cluster' <br/> so the parameter defaults to that.</p>
<p>Returns true on success.</p> <h3>$success = $ec2-&gt;delete_placement_group($group_name)</h3> <h3>$success = $ec2-&gt;delete_placement_group(-group_name=&gt;$group_name)</h3>
<p>Deletes a placement group from the account.</p>
<p>Required arguments: <br/> -group_name -- The name of the placement group to delete</p>
<p>Returns true on success.</p> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
