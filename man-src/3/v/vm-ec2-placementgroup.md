---
title: "VM::EC2::PlacementGroup(3)"
name: "vm-ec2-placementgroup"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-placementgroup/"
description: "VM::EC2::PlacementGroup – Object describing an Amazon EC2 cluster placement group"
---

<p>VM::EC2::PlacementGroup – Object describing an Amazon EC2 cluster placement group</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2      = VM::EC2-&gt;new(...);
  $group = $ec2-&gt;describe_placement_groups(-group_name=&gt;'clusterXYZ');
  $state = $group-&gt;state;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents a cluster placement group.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> groupName -- the group's name
 strategy  -- the placement strategy
              valid values:
               cluster
 state     -- the state of the placement group
              valid values:
               pending | available | deleting | deleted
</pre>
<p>In addition, this object supports the <b>delete()</b> method.</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the groupName.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Object VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2012 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
