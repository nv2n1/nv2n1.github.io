---
title: "VM::EC2::REST::zone(3)"
name: "vm-ec2-rest-zone"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-zone/"
description: "VM::EC2::REST::zone"
---

<h2>NAME VM::EC2::REST::zone - Fetch information on EC2 regions and availability zones</h2> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2 qw(:standard);</code></pre><h2>EC2 REGIONS AND AVAILABILITY ZONES</h2>
<p>This section describes methods that allow you to fetch information on EC2 regions and availability zones. These methods return objects of type VM::EC2::Region and VM::EC2::AvailabilityZone.</p>
<p>Implemented: <br/> DescribeAvailabilityZones <br/> DescribeRegions</p>
<p>Unimplemented: <br/> (none)</p> <h3>@regions = $ec2-&gt;describe_regions(@list)</h3> <h3>@regions = $ec2-&gt;describe_regions(-region_name=&gt;\@list)</h3>
<p>Describe regions and return a list of VM::EC2::Region objects. Call with no arguments to return all regions. You may provide a list of regions in either of the two forms shown above in order to restrict the list returned. Glob-style wildcards, such as &quot;*east&quot;) are allowed.</p> <h3>@zones = $ec2-&gt;describe_availability_zones(@names)</h3> <h3>@zones = $ec2-&gt;describe_availability_zones(-zone_name=&gt;\@names,-filter=&gt;\%filters)</h3>
<p>Describe availability zones and return a list of VM::EC2::AvailabilityZone objects. Call with no arguments to return all availability regions. You may provide a list of zones in either of the two forms shown above in order to restrict the list returned. Glob-style wildcards, such as &quot;*east&quot;) are allowed.</p>
<p>If you provide a single argument consisting of a hashref, it is treated as a -filter argument. In other words:</p>

<pre> $ec2-&gt;describe_availability_zones({state=&gt;'available'})
</pre>
<p>is equivalent to</p>

<pre> $ec2-&gt;describe_availability_zones(-filter=&gt;{state=&gt;'available'})
</pre>
<p>Availability zone filters are described at http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeAvailabilityZones.html</p> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
